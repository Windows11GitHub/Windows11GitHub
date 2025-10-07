import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import base64

# Configure Streamlit page
st.set_page_config(
    page_title="Crypto Price Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for crypto background and styling
def load_css():
    st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        background-attachment: fixed;
    }
    
    .stApp > header {
        background-color: transparent;
    }
    
    .stApp {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #667eea 100%);
        background-attachment: fixed;
    }
    
    .crypto-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    .price-display {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        margin: 20px 0;
        color: #ffffff;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .crypto-header {
        text-align: center;
        color: #ffffff;
        font-size: 3rem;
        font-weight: bold;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.5);
        margin-bottom: 30px;
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(15px);
        border-radius: 10px;
        padding: 15px;
        margin: 10px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        text-align: center;
        color: white;
    }
    
    .sidebar .sidebar-content {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    </style>
    """, unsafe_allow_html=True)

# CoinGecko API functions
class CryptoAPI:
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"
        
    def get_coin_list(self):
        """Get list of available cryptocurrencies"""
        try:
            url = f"{self.base_url}/coins/list"
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Error fetching coin list: {response.status_code}")
                return []
        except Exception as e:
            st.error(f"Error connecting to CoinGecko API: {str(e)}")
            return []
    
    def get_coin_data(self, coin_id):
        """Get current coin data"""
        try:
            url = f"{self.base_url}/coins/{coin_id}"
            params = {
                'localization': 'false',
                'tickers': 'false',
                'market_data': 'true',
                'community_data': 'false',
                'developer_data': 'false',
                'sparkline': 'false'
            }
            response = requests.get(url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                st.error(f"Error fetching coin data: {response.status_code}")
                return None
        except Exception as e:
            st.error(f"Error connecting to CoinGecko API: {str(e)}")
            return None
    
    def get_price_history(self, coin_id, days=365):
        """Get historical price data for the specified number of days"""
        try:
            url = f"{self.base_url}/coins/{coin_id}/market_chart"
            params = {
                'vs_currency': 'usd',
                'days': days,
                'interval': 'daily'
            }
            response = requests.get(url, params=params)
            if response.status_code == 200:
                data = response.json()
                prices = data['prices']
                df = pd.DataFrame(prices, columns=['timestamp', 'price'])
                df['date'] = pd.to_datetime(df['timestamp'], unit='ms')
                return df
            else:
                st.error(f"Error fetching price history: {response.status_code}")
                return None
        except Exception as e:
            st.error(f"Error connecting to CoinGecko API: {str(e)}")
            return None

def format_price(price):
    """Format price with appropriate decimal places"""
    if price >= 1:
        return f"${price:,.2f}"
    elif price >= 0.01:
        return f"${price:.4f}"
    else:
        return f"${price:.8f}"

def format_percentage(percentage):
    """Format percentage change with color"""
    if percentage > 0:
        return f"<span style='color: #00ff88;'>+{percentage:.2f}%</span>"
    else:
        return f"<span style='color: #ff4444;'>{percentage:.2f}%</span>"

def create_price_chart(df, coin_name):
    """Create interactive price chart using Plotly"""
    fig = go.Figure()
    
    # Add price line
    fig.add_trace(go.Scatter(
        x=df['date'],
        y=df['price'],
        mode='lines',
        name='Price',
        line=dict(color='#00ff88', width=2),
        hovertemplate='<b>Date</b>: %{x}<br><b>Price</b>: $%{y:,.2f}<extra></extra>'
    ))
    
    # Customize layout
    fig.update_layout(
        title=f"{coin_name} - 52 Week Price Chart",
        title_font_size=20,
        title_font_color='white',
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        xaxis=dict(
            gridcolor='rgba(255,255,255,0.2)',
            showgrid=True,
            color='white'
        ),
        yaxis=dict(
            gridcolor='rgba(255,255,255,0.2)',
            showgrid=True,
            color='white'
        ),
        height=500
    )
    
    return fig

def main():
    # Load custom CSS
    load_css()
    
    # Initialize API
    api = CryptoAPI()
    
    # App header
    st.markdown('<h1 class="crypto-header">💰 Crypto Price Tracker</h1>', unsafe_allow_html=True)
    
    # Sidebar for coin selection
    st.sidebar.markdown("## 🔍 Select Cryptocurrency")
    
    # Load coin list (cache it to avoid repeated API calls)
    @st.cache_data(ttl=3600)  # Cache for 1 hour
    def load_coin_list():
        return api.get_coin_list()
    
    with st.spinner("Loading cryptocurrency list..."):
        coin_list = load_coin_list()
    
    if not coin_list:
        st.error("Unable to load cryptocurrency list. Please check your internet connection.")
        return
    
    # Create a mapping of coin names to IDs for the selectbox
    popular_coins = [
        'bitcoin', 'ethereum', 'binancecoin', 'cardano', 'solana',
        'polkadot', 'dogecoin', 'avalanche-2', 'chainlink', 'polygon'
    ]
    
    # Filter popular coins for easier selection
    popular_coin_options = {}
    other_coin_options = {}
    
    for coin in coin_list:
        display_name = f"{coin['name']} ({coin['symbol'].upper()})"
        if coin['id'] in popular_coins:
            popular_coin_options[display_name] = coin['id']
        else:
            other_coin_options[display_name] = coin['id']
    
    # Combine options with popular coins first
    all_options = {**popular_coin_options, **other_coin_options}
    
    # Coin selection
    selected_coin_display = st.sidebar.selectbox(
        "Choose a cryptocurrency:",
        options=list(all_options.keys()),
        index=0
    )
    
    selected_coin_id = all_options[selected_coin_display]
    
    # Refresh button
    if st.sidebar.button("🔄 Refresh Data"):
        st.cache_data.clear()
        st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.spinner(f"Loading data for {selected_coin_display}..."):
            # Get coin data
            coin_data = api.get_coin_data(selected_coin_id)
            price_history = api.get_price_history(selected_coin_id, days=365)
        
        if coin_data and price_history is not None:
            # Display current price
            current_price = coin_data['market_data']['current_price']['usd']
            price_change_24h = coin_data['market_data']['price_change_percentage_24h']
            
            st.markdown('<div class="crypto-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="price-display">{format_price(current_price)}</div>', unsafe_allow_html=True)
            st.markdown(f'<div style="text-align: center; color: white; font-size: 1.2rem;">24h Change: {format_percentage(price_change_24h)}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Create and display chart
            fig = create_price_chart(price_history, coin_data['name'])
            st.plotly_chart(fig, use_container_width=True)
            
        else:
            st.error("Unable to load cryptocurrency data. Please try again.")
    
    with col2:
        if coin_data:
            st.markdown("### 📊 Market Statistics")
            
            market_data = coin_data['market_data']
            
            # Market cap
            market_cap = market_data.get('market_cap', {}).get('usd', 0)
            if market_cap:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>Market Cap</h4>
                    <p>${market_cap:,.0f}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # 24h volume
            volume_24h = market_data.get('total_volume', {}).get('usd', 0)
            if volume_24h:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>24h Volume</h4>
                    <p>${volume_24h:,.0f}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Market cap rank
            market_rank = coin_data.get('market_cap_rank')
            if market_rank:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>Market Rank</h4>
                    <p>#{market_rank}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # 52-week high/low
            high_52w = market_data.get('high_52w', {}).get('usd')
            low_52w = market_data.get('low_52w', {}).get('usd')
            
            if high_52w:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>52W High</h4>
                    <p>{format_price(high_52w)}</p>
                </div>
                """, unsafe_allow_html=True)
            
            if low_52w:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>52W Low</h4>
                    <p>{format_price(low_52w)}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Circulating supply
            circulating_supply = market_data.get('circulating_supply')
            if circulating_supply:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>Circulating Supply</h4>
                    <p>{circulating_supply:,.0f} {coin_data['symbol'].upper()}</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: rgba(255,255,255,0.7); padding: 20px;'>
        <p>Data provided by CoinGecko API | Built with Streamlit</p>
        <p><em>⚠️ This is for educational purposes only. Not financial advice.</em></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()