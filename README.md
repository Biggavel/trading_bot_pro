# Trading Bot Pro - Streamlit Edition

Modern trading interface built with Streamlit. Real-time charts, technical indicators, pattern recognition quiz, and more.

## Features

- 📊 **Dashboard** - Market overview, watchlist, portfolio summary
- 📈 **Technical Charts** - Candlestick/OHLC with SMA, EMA, RSI, MACD indicators
- 🔍 **Pattern Quiz** - Test your chart pattern recognition skills
- ⚙️ **Settings** - Configure indicators, alerts, and API keys

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
streamlit run app.py
```

3. Open browser at `http://localhost:8501`

## Architecture

```
trading_bot/
├── app.py              # Main entry point
├── requirements.txt    # Dependencies
├── pages/              # View modules
│   ├── dashboard.py
│   ├── charts.py
│   ├── pattern_quiz.py
│   └── settings.py
└── README.md
```

## Roadmap

- [ ] Live data feeds (WebSocket)
- [ ] Backtesting engine
- [ ] Automated trading strategies
- [ ] Portfolio analytics
- [ ] News sentiment analysis

## License

MIT
