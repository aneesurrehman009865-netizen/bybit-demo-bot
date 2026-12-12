import os
from pybit.unified_trading import HTTP
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("BYBIT_API_KEY")
api_secret = os.getenv("BYBIT_API_SECRET")

if not api_key or not api_secret:
    print("API keys are not configured yet.")
    raise SystemExit(1)

session = HTTP(
    testnet=True,
    api_key=api_key,
    api_secret=api_secret
)

try:
    result = session.get_wallet_balance(
        accountType="UNIFIED"
    )
    print("Bybit Demo connection successful!")
    print(result)
except Exception as error:
    print("Connection error:", error)
