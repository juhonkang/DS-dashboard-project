# Employee Events Dashboard

A comprehensive web-based dashboard for monitoring and analyzing employee events with predictive analytics capabilities. This application provides real-time insights into employee and team performance metrics with machine learning-powered risk predictions.

**Author:** Quincy
**Version:** 1.0.0
**License:** MIT

## Features

### Core Functionality
- **Interactive Dashboard**: Real-time visualization of employee and team event data
- **Predictive Analytics**: Machine learning model for recruitment risk prediction
- **Dynamic Filtering**: Switch between employee and team views seamlessly
- **Event Tracking**: Monitor positive and negative events with cumulative trends
- **Notes Management**: View and manage notes associated with employees and teams

### Enhanced Features
- **Error Handling**: Comprehensive error handling and logging system
- **Data Validation**: Robust input validation for all data operations
- **Performance Optimization**: Built-in caching mechanism for improved response times
- **Configuration Management**: Environment-based configuration with `.env` support
- **API Documentation**: OpenAPI/Swagger specification for all endpoints
- **Health Monitoring**: Health check endpoints for system diagnostics
- **Connection Pooling**: Database connection pooling for better concurrency
- **Testing Suite**: Comprehensive unit tests for all components

## Project Structure

```
├── README.md
├── LICENSE.txt
├── CODEOWNERS
├── .env.example                    # Environment configuration
├── requirements.txt
├── assets/
│   ├── model.pkl                   # Pre-trained ML model
│   └── report.css
├── python-package/
│   └── employee_events/
│       ├── __init__.py
│       ├── employee.py             # Employee queries
│       ├── team.py                 # Team queries
│       ├── query_base.py
│       ├── sql_execution.py
│       ├── connection_pool.py      # NEW: Connection pooling
│       ├── employee_events.db
│       └── requirements.txt
├── report/
│   ├── dashboard.py
│   ├── utils.py
│   ├── config.py                   # NEW: Configuration management
│   ├── logging_config.py           # NEW: Logging setup
│   ├── error_handlers.py           # NEW: Error handling
│   ├── validators.py               # NEW: Data validation
│   ├── cache.py                    # NEW: Caching system
│   ├── health.py                   # NEW: Health checks
│   ├── api_docs.py                 # NEW: API documentation
│   ├── enhanced_dashboard.py       # NEW: Enhanced components
│   ├── base_components/
│   │   ├── __init__.py
│   │   ├── base_component.py
│   │   ├── data_table.py
│   │   ├── dropdown.py
│   │   ├── matplotlib_viz.py
│   │   └── radio.py
│   └── combined_components/
│       ├── __init__.py
│       ├── combined_component.py
│       └── form_group.py
├── tests/
│   ├── test_employee_events.py
│   ├── test_validators.py          # NEW: Validator tests
│   ├── test_cache.py               # NEW: Cache tests
│   └── test_config.py              # NEW: Config tests
└── src/
    ├── build_project_assets.py
    └── generated_data/
```

## Database Schema

```mermaid
erDiagram
  employee {
    INTEGER employee_id PK
    TEXT first_name
    TEXT last_name
    INTEGER team_id
  }

  employee_events {
    TEXT event_date
    INTEGER employee_id FK
    INTEGER team_id FK
    INTEGER positive_events
    INTEGER negative_events
  }

  notes {
    INTEGER employee_id PK
    INTEGER team_id PK
    TEXT note
    TEXT note_date PK
  }

  team {
    INTEGER team_id PK
    TEXT team_name
    TEXT shift
    TEXT manager_name
  }

  team ||--o{ employee_events : "team_id"
  employee ||--o{ employee_events : "employee_id"
  notes }o--o{ employee_events : ""
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd dsnd-dashboard-project
   ```

2. **Create virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Install employee_events package**
   ```bash
   pip install -e ./python-package/employee_events
   ```

## Usage

### Starting the Dashboard

```bash
python report/dashboard.py
```

The dashboard will be available at: `http://127.0.0.1:5001`

### API Endpoints

- **`GET /`** - Default dashboard view (Employee ID 1)
- **`GET /employee/{employee_id}`** - Employee-specific dashboard
- **`GET /team/{team_id}`** - Team-specific dashboard
- **`GET /update_dropdown`** - Update dropdown component
- **`POST /update_data`** - Submit form data
- **`GET /api/health`** - Health check endpoint (if implemented)
- **`GET /api/docs`** - API documentation (if implemented)

### Configuration

Edit `.env` file to customize:

```env
# Application Settings
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=5001
DEBUG=true

# Cache Settings
CACHE_ENABLED=true
CACHE_TTL_MINUTES=60

# Logging
LOG_LEVEL=INFO
```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_validators.py

# Run with coverage
pytest --cov=report --cov-report=html
```

### Code Quality

```bash
# Format code
black .

# Lint code
flake8 .
```

## Enhancements Summary

This project has been enhanced with the following new features:

1. **Error Handling & Logging** (`report/logging_config.py`, `report/error_handlers.py`)
   - Centralized logging configuration
   - Custom error handlers and decorators
   - File and console logging

2. **Data Validation** (`report/validators.py`)
   - Input validation for entity IDs
   - DataFrame validation
   - Profile type validation

3. **Caching System** (`report/cache.py`)
   - Memory and file-based caching
   - Configurable TTL
   - Cache decorator for functions

4. **Configuration Management** (`report/config.py`, `.env.example`)
   - Environment-based configuration
   - Centralized settings
   - Configuration validation

5. **Database Connection Pooling** (`python-package/employee_events/connection_pool.py`)
   - Thread-safe connection pool
   - Improved concurrency handling
   - Context manager for cursors

6. **Health Monitoring** (`report/health.py`)
   - Database health checks
   - Model availability checks
   - System status monitoring

7. **API Documentation** (`report/api_docs.py`)
   - OpenAPI specification
   - Swagger UI integration
   - Comprehensive endpoint documentation

8. **Enhanced UI Components** (`report/enhanced_dashboard.py`)
   - Export functionality
   - Refresh buttons
   - Date range filters
   - Statistics cards
   - Loading indicators
   - Alert messages

9. **Comprehensive Testing** (`tests/test_*.py`)
   - Unit tests for validators
   - Cache functionality tests
   - Configuration tests

## Architecture

### Component Hierarchy

```
BaseComponent
├── Dropdown → ReportDropdown
├── Radio
├── MatplotlibViz
│   ├── LineChart
│   └── BarChart
├── DataTable → NotesTable
└── Header

CombinedComponent
├── FormGroup → DashboardFilters
├── Visualizations
└── Report
```

## Performance Optimization

- **Caching**: Automatic caching of database queries and model predictions
- **Connection Pooling**: Efficient database connection management
- **Lazy Loading**: Components loaded on demand
- **Query Optimization**: Indexed database queries

## Security Considerations

- Input validation on all user inputs
- SQL injection prevention via parameterized queries
- Environment-based configuration for sensitive data
- Configurable allowed hosts

## Troubleshooting

### Common Issues

**Issue**: Database not found
**Solution**: Ensure `employee_events.db` exists in `python-package/employee_events/`

**Issue**: Model predictions failing
**Solution**: Verify `model.pkl` exists in `assets/` directory

**Issue**: Port already in use
**Solution**: Change `APP_PORT` in `.env` file

**Issue**: Cache errors
**Solution**: Set `CACHE_ENABLED=false` in `.env` to disable caching

## License

This project is licensed under the MIT License - see the [LICENSE.txt](LICENSE.txt) file for details.

## Acknowledgments

Built with:
- [FastHTML](https://github.com/AnswerDotAI/fasthtml) - Web framework
- [FastAPI](https://fastapi.tiangolo.com/) - API framework
- [scikit-learn](https://scikit-learn.org/) - Machine learning
- [Matplotlib](https://matplotlib.org/) - Data visualization
- [pandas](https://pandas.pydata.org/) - Data manipulation

---

**Developed by Quincy**
