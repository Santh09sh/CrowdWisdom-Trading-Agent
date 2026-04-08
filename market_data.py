import requests
import pandas as pd
from datetime import datetime

# We now pass 'stock_name' into the function!
def get_recent_bulk_deals(stock_name):
    """Fetches recent bulk deals to track 'Smart Money'."""
    print(f"Fetching Smart Money data for {stock_name}...")
    
    # We dynamically inject the requested stock name so the AI doesn't get confused
    simulated_market_data = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "institutional_activity": {
            "FII": "Net Buyers (+1200 Cr)",
            "DII": "Net Sellers (-400 Cr)"
        },
        "notable_bulk_deals": [
            {"stock": stock_name.upper(), "action": "BUY", "quantity": "1,500,000", "client": "Morgan Stanley"},
            {"stock": "COMPETITOR_STOCK", "action": "SELL", "quantity": "800,000", "client": "Vanguard"}
        ]
    }
    
    return simulated_market_data

if __name__ == "__main__":
    data = get_recent_bulk_deals("TATA MOTORS")
    print(data)