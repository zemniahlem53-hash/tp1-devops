import unittest
from app import addition, calculer_total


class TestTotal(unittest.TestCase):
    def test_remise(self):
        self.assertEqual(calculer_total(100, 10), 90.0)

    def test_sans_remise(self):
        self.assertEqual(calculer_total(100, 0), 100.0)

    def test_remise_totale(self):
        self.assertEqual(calculer_total(100, 100), 0.0)

    def test_remise_invalide(self):
        with self.assertRaises(ValueError):
            calculer_total(100, 120)

    def test_montant_250(self):
        self.assertEqual(calculer_total(250, 10), 225.0)

    def test_montant_negatif(self):
        with self.assertRaises(ValueError):
            calculer_total(-50, 10)


class TestAddition(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(addition(2, 3), 5)


if __name__ == "__main__":
    unittest.main()
