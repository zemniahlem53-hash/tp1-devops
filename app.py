import json
import logging
from pathlib import Path

VERSION = "1.2"

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(message)s"
)


def calculer_total(montant, remise):
    if montant < 0 or not 0 <= remise <= 100:
        raise ValueError("Montant ou remise invalide")
    return round(montant * (1 - remise / 100), 2)


def addition(a, b):
    return a + b


def main():
    try:
        fichier = Path(__file__).with_name("config.json")
        config = json.loads(fichier.read_text(encoding="utf-8"))
        total = calculer_total(config["montant"], config["remise"])
        logging.info("Version %s - Total : %.2f TND",
                     VERSION, total)
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        logging.error("Service indisponible : %s", e)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
