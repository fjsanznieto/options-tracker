"""Flask API server for options tracking."""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging

from ..tracker import OptionsTracker
from ..config import API_HOST, API_PORT, DEBUG, LOG_LEVEL

# Setup logging
logging.basicConfig(level=LOG_LEVEL)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Initialize tracker
tracker = OptionsTracker()


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ok'})


@app.route('/api/options/search', methods=['GET'])
def search_options():
    """
    Search for options by symbol.
    
    Query parameters:
    - symbol: Stock ticker symbol (required)
    - expiration: Optional expiration date (YYYY-MM-DD)
    """
    try:
        symbol = request.args.get('symbol')
        expiration = request.args.get('expiration')

        if not symbol:
            return jsonify({'error': 'symbol parameter is required'}), 400

        options = tracker.search_by_symbol(symbol, expiration)
        return jsonify({'symbol': symbol, 'options': options})
    except Exception as e:
        logger.error(f'Error in search_options: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/api/options/chain', methods=['GET'])
def get_chain():
    """Get full options chain for a symbol."""
    try:
        symbol = request.args.get('symbol')
        if not symbol:
            return jsonify({'error': 'symbol parameter is required'}), 400

        chain = tracker.get_option_chain(symbol)
        return jsonify(chain)
    except Exception as e:
        logger.error(f'Error in get_chain: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/api/quote/<symbol>', methods=['GET'])
def get_quote(symbol):
    """Get current stock quote."""
    try:
        quote = tracker.get_quote(symbol)
        return jsonify(quote)
    except Exception as e:
        logger.error(f'Error in get_quote: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/api/options/calls', methods=['GET'])
def search_calls():
    """Search call options with optional strike filters."""
    try:
        symbol = request.args.get('symbol')
        if not symbol:
            return jsonify({'error': 'symbol parameter is required'}), 400

        min_strike = request.args.get('min_strike', type=float)
        max_strike = request.args.get('max_strike', type=float)

        calls = tracker.search_calls(symbol, min_strike, max_strike)
        return jsonify({'symbol': symbol, 'calls': calls})
    except Exception as e:
        logger.error(f'Error in search_calls: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/api/options/puts', methods=['GET'])
def search_puts():
    """Search put options with optional strike filters."""
    try:
        symbol = request.args.get('symbol')
        if not symbol:
            return jsonify({'error': 'symbol parameter is required'}), 400

        min_strike = request.args.get('min_strike', type=float)
        max_strike = request.args.get('max_strike', type=float)

        puts = tracker.search_puts(symbol, min_strike, max_strike)
        return jsonify({'symbol': symbol, 'puts': puts})
    except Exception as e:
        logger.error(f'Error in search_puts: {e}')
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


def run(host=None, port=None, debug=None):
    """Run the Flask server."""
    app.run(
        host=host or API_HOST,
        port=port or API_PORT,
        debug=debug if debug is not None else DEBUG
    )


if __name__ == '__main__':
    run()
