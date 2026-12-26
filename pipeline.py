import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile
from app import VERSION

ROOT = Path(__file__).resolve().parent
FICHIERS = ("app.py", "config.json")


def executer(*arguments):
    subprocess.run(
        [sys.executable, *map(str, arguments)],
        cwd=ROOT,
        check=True
    )


def installer(archive, destination):
    destination.mkdir(exist_ok=True)
    with ZipFile(archive) as paquet:
        for nom in FICHIERS:
            (destination / nom).write_bytes(
                paquet.read(nom)
            )


def pipeline():
    print("1. Tests", flush=True)
    executer("-m", "unittest", "-v")

    print("2. Packaging", flush=True)
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    archive = dist / f"shop-{VERSION}.zip"

    with ZipFile(archive, "w") as paquet:
        for nom in FICHIERS:
            paquet.write(ROOT / nom, arcname=nom)

    print("3. Staging", flush=True)
    staging = ROOT / "staging"
    installer(archive, staging)
    executer(staging / "app.py")

    print("4. Production", flush=True)
    production = ROOT / "production"
    installer(archive, production)
    executer(production / "app.py")

    print("Livraison terminee", flush=True)


if __name__ == "__main__":
    try:
        pipeline()
    except (subprocess.CalledProcessError,
            OSError, KeyError) as erreur:
        print("Pipeline bloque :", erreur)
        sys.exit(1)
