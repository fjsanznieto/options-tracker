"""Tests for the OptionsTracker class."""

import pytest
from unittest.mock import patch, MagicMock

from src.tracker import OptionsTracker


@pytest.fixture
def tracker():
    """Create a tracker instance for testing."""
    return OptionsTracker()


def test_tracker_initialization(tracker):
    """Test that tracker initializes properly."""
    assert tracker.api_key is not None
    assert tracker.base_url == 'https://api.marketdata.app/v1'
    assert tracker.session is not None


@patch('src.tracker.requests.Session.get')
def test_search_by_symbol(mock_get, tracker):
    """Test searching options by symbol."""
    # Mock response
    mock_response = MagicMock()
    mock_response.json.return_value = {
        'options': [
            {'symbol': 'AAPL', 'strike': 150, 'type': 'call'}
        ]
    }
    mock_get.return_value = mock_response

    # Test
    result = tracker.search_by_symbol('AAPL')
    assert len(result) == 1
    assert result[0]['symbol'] == 'AAPL'


@patch('src.tracker.requests.Session.get')
def test_search_calls(mock_get, tracker):
    """Test searching call options."""
    mock_response = MagicMock()
    mock_response.json.return_value = {
        'options': [
            {'symbol': 'AAPL', 'strike': 150, 'type': 'call'},
            {'symbol': 'AAPL', 'strike': 150, 'type': 'put'}
        ]
    }
    mock_get.return_value = mock_response

    result = tracker.search_calls('AAPL')
    assert len(result) == 1
    assert result[0]['type'] == 'call'


@patch('src.tracker.requests.Session.get')
def test_search_puts(mock_get, tracker):
    """Test searching put options."""
    mock_response = MagicMock()
    mock_response.json.return_value = {
        'options': [
            {'symbol': 'AAPL', 'strike': 150, 'type': 'call'},
            {'symbol': 'AAPL', 'strike': 150, 'type': 'put'}
        ]
    }
    mock_get.return_value = mock_response

    result = tracker.search_puts('AAPL')
    assert len(result) == 1
    assert result[0]['type'] == 'put'
