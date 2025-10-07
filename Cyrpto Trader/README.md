# 💰 Crypto Price Tracker

A beautiful and interactive cryptocurrency price tracking application built with Streamlit and powered by the CoinGecko API.

## Features

- 🎨 **Beautiful Crypto-themed UI** with gradient backgrounds and glass-morphism effects
- 📈 **52-week Price Charts** with interactive Plotly graphs
- 💹 **Real-time Price Data** from CoinGecko API
- 📊 **Comprehensive Market Statistics** including market cap, volume, and rankings
- 🔍 **Easy Cryptocurrency Selection** with popular coins prioritized
- 📱 **Responsive Design** that works on desktop and mobile

## Screenshots

The app features a stunning crypto-themed interface with:
- Gradient blue background reminiscent of digital finance
- Glass-morphism cards for displaying information
- Interactive charts showing 52-week price history
- Real-time price updates and market statistics

## Installation

### Prerequisites
- Python 3.7 or higher
- Internet connection for API access

### Setup Instructions

1. **Clone or download this repository**
   ```bash
   cd "C:\Suba AI Learn\Cyrpto Trader"
   ```

2. **Install Python** (if not already installed)
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

3. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   - The app will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

## Usage

1. **Select a Cryptocurrency**
   - Use the sidebar dropdown to choose from popular cryptocurrencies
   - Popular coins like Bitcoin, Ethereum, etc. are listed first
   - You can search for any available cryptocurrency

2. **View Price Information**
   - Current price is displayed prominently
   - 24-hour percentage change is shown with color coding
   - Green for positive, red for negative changes

3. **Analyze Price Charts**
   - Interactive 52-week price chart shows historical trends
   - Hover over the chart to see specific price points
   - Chart updates automatically when you select different coins

4. **Review Market Statistics**
   - Market cap and trading volume
   - 52-week high and low prices
   - Market ranking and circulating supply
   - All data updates in real-time

5. **Refresh Data**
   - Click the "🔄 Refresh Data" button in the sidebar
   - Data is automatically cached for better performance

## Technical Details

### API Integration
- Uses CoinGecko's free public API
- No API key required
- Rate-limited to prevent abuse
- Caches data for improved performance

### Libraries Used
- **Streamlit**: Web app framework
- **Requests**: HTTP requests to CoinGecko API
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive charting

### Data Sources
- Real-time cryptocurrency prices from CoinGecko
- Historical price data for 52-week charts
- Market statistics and rankings
- Over 10,000+ cryptocurrencies supported

## Customization

### Adding More Coins to Popular List
Edit the `popular_coins` list in `app.py`:
```python
popular_coins = [
    'bitcoin', 'ethereum', 'binancecoin', 'cardano', 'solana',
    'polkadot', 'dogecoin', 'avalanche-2', 'chainlink', 'polygon',
    'your-coin-id-here'  # Add your preferred coins
]
```

### Changing Chart Timeframe
Modify the `get_price_history` call in `app.py`:
```python
price_history = api.get_price_history(selected_coin_id, days=365)  # Change days value
```

### Styling Customization
The CSS styles are defined in the `load_css()` function. You can modify:
- Background gradients
- Card styles and colors
- Font sizes and effects
- Layout spacing

## Troubleshooting

### Common Issues

1. **"Python was not found"**
   - Install Python from python.org
   - Make sure Python is added to your system PATH

2. **"ModuleNotFoundError"**
   - Run `pip install -r requirements.txt`
   - Make sure you're in the correct directory

3. **API Connection Errors**
   - Check your internet connection
   - CoinGecko API might be temporarily unavailable
   - Try refreshing the page or restarting the app

4. **Slow Loading**
   - Data is cached for performance
   - First load might be slower
   - Use the refresh button if data seems stale

### Performance Tips
- Data is cached for 1 hour to improve performance
- Avoid selecting different coins too rapidly
- Close and restart the app if it becomes slow

## Disclaimer

⚠️ **Important**: This application is for educational and informational purposes only. It is not financial advice. Always do your own research before making investment decisions.

## Credits

- Data provided by [CoinGecko API](https://www.coingecko.com/en/api)
- Built with [Streamlit](https://streamlit.io/)
- Charts powered by [Plotly](https://plotly.com/)

## License

This project is open source and available under the MIT License.