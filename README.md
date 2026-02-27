# PropertyStellar | AI Dubai Property Valuation

PropertyStellar is an AI-powered property valuation tool for Dubai real estate. It provides real-time estimates, ROI forecasts, rental yield analysis, and risk assessment by analyzing property links from major platforms like PropertyFinder and Bayut.

## ✨ Features

- **AI Valuation**: Get instant property worth estimates using market benchmarks and transactional data.
- **ROI & Yield Analysis**: Insightful forecasts for 1-year ROI and current rental yields.
- **Risk Assessment**: AI-driven risk scoring for local property listings.
- **Noir (B&W) Theme**: A premium, high-contrast user interface with geometric line textures and strictly monochromatic aesthetics.
- **Copy Result Link**: Quickly copy the valuation result URL to your clipboard with a single click and instant visual feedback.

## 🛠️ Technological Stack

- **Backend**: Python with [FastAPI](https://fastapi.tiangolo.com/)
- **Frontend**: HTML5, Vanilla CSS (Noir aesthetics), and [Lucide Icons](https://lucide.dev/)
- **Scraping**: [Playwright](https://playwright.dev/) for dynamic content extraction
- **Database**: [SQLAlchemy](https://www.sqlalchemy.org/) with PostgreSQL support
- **Caching**: [Redis](https://redis.io/) for high-performance data retrieval
- **Development Server**: [Uvicorn](https://www.uvicorn.org/)

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Redis (optional but recommended for caching)
- PostgreSQL (or alternative SQLAlchemy-supported DB)

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd know_your_properties_worth
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. **Environment Setup**:
   Copy `.env` and fill in your details:
   ```bash
   DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
   REDIS_URL=redis://localhost:6379/0
   SECRET_KEY=your_secret_key
   ```

### Running the App

Start the development server:
```bash
python main.py
```
The app will be available at `http://localhost:8000`.

## 📁 Project Structure

```text
├── app/
│   ├── api/          # API endpoints
│   ├── core/         # Config and DB setup
│   ├── models/       # DB Models
│   ├── schemas/      # Pydantic Schemas
│   ├── services/     # Business logic & Scraping
│   └── templates/    # HTML pages (Index & Summary)
├── main.py           # App entry point
├── requirements.txt  # Dependencies
└── .env              # Environment variables
```

## ⚖️ License

The license for this project has not yet been specified.
