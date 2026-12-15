import unittest
from app import validate_currency, refund_payment, health_check

class TestFintechPayment(unittest.TestCase):
    def test_supported_currency(self):
        self.assertTrue(validate_currency("TRY"))
        self.assertFalse(validate_currency("JPY"))

    def test_negative_refund_raises_error(self):
        with self.assertRaises(ValueError):
            refund_payment(-50)

    def test_health_check(self):
        # CI Pipeline testini gormek icin kasitli hatali beklenti:
        self.assertEqual(health_check(), "HATALI_BEKLENTI")

if __name__ == "__main__":
    unittest.main()