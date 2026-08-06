# Crypto Collector 🚀

A Python-based cryptocurrency data collector that retrieves market data from the CoinMarketCap API, processes the received information, and stores historical records in a SQLite database.

The main goal of this project is to build a modular data collection pipeline capable of automatically obtaining, transforming, and persisting cryptocurrency market information.

## ✨ Features

- 📡 Fetch cryptocurrency market data using the CoinMarketCap API
- 🔄 Process and normalize API responses
- 💾 Store historical cryptocurrency records using SQLite
- 📝 Register execution logs and API responses
- 🔐 Secure API key management with environment variables
- 🧩 Modular architecture with separated responsibilities
- ⚠️ HTTP error handling and request timeout management

## 🏗️ Project Structure

```
Crypto_Collector/
│
├── api/
│   ├── client.py          # API request handling
│   ├── config.py          # API configuration
│   └── constants.py       # API constants
│
├── database/
│   ├── config.py          # Database connection
│   ├── schema.sql         # Database structure
│   ├── insert_records.sql # Cryptocurrency insert query
│   └── insert_logs.sql    # Logs insert query
│
├── services/
│   ├── crypto_collector_manager.py # Main collector workflow
│   ├── data_manager.py             # Data processing
│   ├── database_manager.py         # Database operations
│   └── log_manager.py              # Logging operations
│
├── utils/
│   └── query_loader.py              # SQL query loader
│
├── main.py
└── requirements.txt
```

## 🔄 Workflow

The collector follows this execution flow:

```
CoinMarketCap API
        |
        v
API Client
        |
        v
Data Processing
        |
        v
SQLite Database
        |
        v
Execution Logs
```

## 🛠️ Technologies

- Python 3.14
- Requests
- SQLite
- python-dotenv
- SQL

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/itscovart/Crypto_Collector.git

cd Crypto_Collector
```

Create and activate a virtual environment:

```bash
python -m venv venv

source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
CMC_API_KEY=your_coinmarketcap_api_key
TIMEOUT_REQUEST=10
```

The API key can be obtained from CoinMarketCap's developer platform.

## 🗄️ Database Setup

The project uses SQLite as its database engine.

To create the database schema, execute:

```bash
sqlite3 database/crypto_collector.db < database/schema.sql
```

The database stores:

- Cryptocurrency information
- Market values
- Supply data
- Percentage changes
- API execution logs

## ▶️ Running the Project

Execute the collector outside the project root with:

```bash
python -m Crypto_Collector.main
```

The application will:

1. Request the latest cryptocurrency information.
2. Validate and process the API response.
3. Store records in SQLite.
4. Save execution status and errors.

## 📊 Collected Data

The collector stores information such as:

- Cryptocurrency ID
- Name
- Price in USD
- 24h volume
- Market capitalization
- Market dominance
- Circulating supply
- Total supply
- Maximum supply
- Rank
- Percentage changes (1h, 24h, 7d, 30d)

## 🔮 Future Improvements

Possible improvements:

- Create a REST API using FastAPI
- Add visualization dashboard
- Implement scheduled executions
- Add automated testing with Pytest
- Containerize the application using Docker
- Add data analysis features

## 👨‍💻 Author

**itscovart**

GitHub:
https://github.com/itscovart
