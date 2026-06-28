"""
Main module for options tracking and searching.
"""

import logging
import requests
from typing import List, Dict, Any, Optional
from datetime import datetime

from .config import MARKETDATA_API_KEY, MARKETDATA_BASE_URL

logger = logging.getLogger(__name__)


class OptionsTracker:
    """
    Client for tracking and searching options on the US market using marketdata.app API.
    """

    def __init__(self):
        """Initialize the tracker with API credentials."""
        self.api_key = MARKETDATA_API_KEY
        self.base_url = MARKETDATA_BASE_URL
        self.session = requests.Session()
        self.session.params = {'token': self.api_key}

    def search_by_symbol(self, symbol: str, expiration: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search options by stock symbol.

        Args:
            symbol: Stock ticker symbol (e.g., 'AAPL')
            expiration: Optional expiration date (YYYY-MM-DD format)

        Returns:
            List of options contracts matching the criteria
        """
        try:
            endpoint = f'{self.base_url}/options/search'
            params = {'symbol': symbol}
            if expiration:
                params['expiration'] = expiration

            response = self.session.get(endpoint, params=params, timeout=10)
            response.raise_for_status()

            return response.json().get('options', [])
        except requests.RequestException as e:
            logger.error(f'Error searching options for {symbol}: {e}')
            raise

    def get_option_chain(self, symbol: str) -> Dict[str, Any]:
        """
        Get the full options chain for a symbol.

        Args:
            symbol: Stock ticker symbol

        Returns:
            Complete options chain data
        """
        try:
            endpoint = f'{self.base_url}/options/chain'
            params = {'symbol': symbol}

            response = self.session.get(endpoint, params=params, timeout=10)
            response.raise_for_status()

            return response.json()
        except requests.RequestException as e:
            logger.error(f'Error fetching options chain for {symbol}: {e}')
            raise

    def get_quote(self, symbol: str) -> Dict[str, Any]:
        """
        Get current stock quote.

        Args:
            symbol: Stock ticker symbol

        Returns:
            Stock quote data
        """
        try:
            endpoint = f'{self.base_url}/quote/{symbol}'

            response = self.session.get(endpoint, timeout=10)
            response.raise_for_status()

            return response.json()
        except requests.RequestException as e:
            logger.error(f'Error fetching quote for {symbol}: {e}')
            raise

    def search_puts(self, symbol: str, min_strike: Optional[float] = None,
                    max_strike: Optional[float] = None) -> List[Dict[str, Any]]:
        """
        Search put options for a symbol with optional strike filters.

        Args:
            symbol: Stock ticker symbol
            min_strike: Minimum strike price
            max_strike: Maximum strike price

        Returns:
            List of put options matching criteria
        """
        options = self.search_by_symbol(symbol)
        puts = [opt for opt in options if opt.get('type') == 'put']

        if min_strike or max_strike:
            puts = [opt for opt in puts
                   if (min_strike is None or opt.get('strike', 0) >= min_strike) and
                      (max_strike is None or opt.get('strike', float('inf')) <= max_strike)]

        return puts

    def search_calls(self, symbol: str, min_strike: Optional[float] = None,
                     max_strike: Optional[float] = None) -> List[Dict[str, Any]]:
        """
        Search call options for a symbol with optional strike filters.

        Args:
            symbol: Stock ticker symbol
            min_strike: Minimum strike price
            max_strike: Maximum strike price

        Returns:
            List of call options matching criteria
        """
        options = self.search_by_symbol(symbol)
        calls = [opt for opt in options if opt.get('type') == 'call']

        if min_strike or max_strike:
            calls = [opt for opt in calls
                    if (min_strike is None or opt.get('strike', 0) >= min_strike) and
                       (max_strike is None or opt.get('strike', float('inf')) <= max_strike)]

        return calls
