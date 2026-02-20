import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_futures_client():
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    # Must use testnet=True for the Demo environment
    return Client(api_key, api_secret, testnet=True)