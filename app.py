# Fintech Payment Service
VERSION = "0.2.0"

def connect_bank():
	return "Bank connection ready"

def validate_currency(currency):
	supported = ["TRY", "USD", "EUR"]
	return currency in supported

def process_payment(amount):
	return f"Paid: {amount} TRY"

def refund_payment(amount):
	return f"Refunded: {amount}"