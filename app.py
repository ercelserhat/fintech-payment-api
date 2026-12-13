from config import ENABLE_INSTANT_REFUND
# Fintech Payment Service
VERSION = "0.2.0"

def connect_bank():
	return "Bank connection ready"

def validate_currency(currency):
	supported = ["TRY", "USD", "EUR"]
	return currency in supported

def process_payment(amount):
	return f"Paid: {amount * 1.20} TRY (incl. VAT)"

def refund_payment(amount):
	if amount <= 0:
		raise ValueError("Iade tutari pozitif olmalidir.")
	if ENABLE_INSTANT_REFUND:
		return f"Instant Refunded: {amount}"
	return f"Refunded: {amount}"

def health_check():
	return "OK"

def convert_to_usd(amount_try):
	return round(amount_try / 35.0, 2)