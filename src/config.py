import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project root
PROJECT_ROOT = Path(__file__).parent.parent

# API Configuration
MARKETDATA_API_KEY = os.getenv('MARKETDATA_API_KEY')
MARKETDATA_BASE_URL = 'https://api.marketdata.app/v1'

# API Server Configuration
API_HOST = os.getenv('API_HOST', '0.0.0.0')
API_PORT = int(os.getenv('API_PORT', 5000))
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

# Validation
if not MARKETDATA_API_KEY:
    raise ValueError('MARKETDATA_API_KEY not set in environment variables')
