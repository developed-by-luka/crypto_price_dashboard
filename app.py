from flask import Flask, render_template
import requests

app = Flask(__name__)

#          CoinGecko Public API
BASE_URL = "https://api.coingecko.com/api/v3/coins/markets"

def get_crypto_data():
    params = {
        'vs_currency': 'usd',
        'order': 'market_cap_desc',
        'per_page': 20,
        'page': 1,
        'sparkline': 'false',
        'price_change_percentage': '24h'
    }
    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        return response.json()
    except:
        return []

@app.route('/')
def index():
    coins = get_crypto_data()
    winner = max(coins, key=lambda x: x['price_change_percentage_24h'], default=None)
    loser = min(coins, key=lambda x: x['price_change_percentage_24h'], default=None)
    
    return render_template('index.html', coins=coins, winner=winner, loser=loser)

if __name__ == '__main__':
    app.run(debug=True)