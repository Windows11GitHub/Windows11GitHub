# Configuration file for Crypto Price Tracker

# Popular cryptocurrencies to show first in the selection dropdown
POPULAR_COINS = [
    'bitcoin',
    'ethereum', 
    'binancecoin',
    'cardano',
    'solana',
    'polkadot',
    'dogecoin',
    'avalanche-2',
    'chainlink',
    'polygon',
    'litecoin',
    'chainlink',
    'uniswap',
    'stellar'
]

# Chart settings
CHART_DAYS = 365  # Number of days for price history (52 weeks = 365 days)
CHART_HEIGHT = 500  # Height of the price chart in pixels

# API settings
API_CACHE_TIME = 3600  # Cache API data for 1 hour (in seconds)
API_BASE_URL = "https://api.coingecko.com/api/v3"

# App settings
APP_TITLE = "💰 Crypto Price Tracker"
PAGE_ICON = "💰"
LAYOUT = "wide"  # "centered" or "wide"

# Color scheme (CSS colors)
COLORS = {
    'primary_gradient': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    'secondary_gradient': 'linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #667eea 100%)',
    'positive_color': '#00ff88',  # Green for positive price changes
    'negative_color': '#ff4444',  # Red for negative price changes
    'text_color': '#ffffff',
    'card_bg': 'rgba(255, 255, 255, 0.1)',
    'card_border': 'rgba(255, 255, 255, 0.2)'
}