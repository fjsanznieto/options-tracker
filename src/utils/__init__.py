"""Utility functions for options tracking."""

from datetime import datetime, timedelta
from typing import List, Dict, Any


def calculate_days_to_expiration(expiration_date: str) -> int:
    """
    Calculate days remaining until expiration.
    
    Args:
        expiration_date: Date string in YYYY-MM-DD format
        
    Returns:
        Number of days to expiration
    """
    exp_date = datetime.strptime(expiration_date, '%Y-%m-%d')
    return (exp_date - datetime.now()).days


def filter_by_strike_range(options: List[Dict[str, Any]], 
                          min_strike: float, 
                          max_strike: float) -> List[Dict[str, Any]]:
    """Filter options by strike price range."""
    return [opt for opt in options 
            if min_strike <= opt.get('strike', 0) <= max_strike]


def filter_by_expiration(options: List[Dict[str, Any]], 
                         expiration: str) -> List[Dict[str, Any]]:
    """Filter options by specific expiration date."""
    return [opt for opt in options 
            if opt.get('expiration') == expiration]


def sort_by_volume(options: List[Dict[str, Any]], 
                   reverse: bool = True) -> List[Dict[str, Any]]:
    """Sort options by trading volume."""
    return sorted(options, 
                  key=lambda x: x.get('volume', 0), 
                  reverse=reverse)


def sort_by_open_interest(options: List[Dict[str, Any]], 
                          reverse: bool = True) -> List[Dict[str, Any]]:
    """Sort options by open interest."""
    return sorted(options, 
                  key=lambda x: x.get('openInterest', 0), 
                  reverse=reverse)
