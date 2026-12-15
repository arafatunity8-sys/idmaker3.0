# ═══════════════════════════════════════════════════════════════
# api.py — REST API FOR GUEST ACCOUNT GENERATOR (OB55)
# ═══════════════════════════════════════════════════════════════

import os
import sys
import argparse
from flask import Flask, request, jsonify

# Add directory to sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import app

api = Flask(__name__)
# Enable pretty printed JSON responses
api.config['JSONIFY_PRETTYPRINT_REGULAR'] = True


@api.route('/', methods=['GET'])
def index():
    return jsonify({
        "service": "Free Fire Guest Account Generator API",
        "version": app.RELEASE_VERSION,
        "client_version": app.CLIENT_VERSION,
        "endpoints": {
            "/create": {
                "methods": ["GET", "POST"],
                "description": "Generate guest accounts with specified region and count",
                "parameters": {
                    "region": {
                        "type": "string / number",
                        "required": False,
                        "default": "BD",
                        "description": "Server region code (e.g. BD, IND, BR, US, PK, SG, ID, ME, VN, TH, RU, TW, SAC, NA, EUROPE) or number (1-15)"
                    },
                    "count": {
                        "type": "integer",
                        "required": False,
                        "default": 1,
                        "description": "Number of accounts/IDs to create (e.g. 1, 2, 5)"
                    }
                },
                "examples": [
                    "GET /create?region=BD&count=1",
                    "GET /create?region=IND&count=2",
                    "GET /create?region=BR",
                    "POST /create with JSON: {\"region\": \"BD\", \"count\": 1}"
                ]
            },
            "/regions": {
                "methods": ["GET"],
                "description": "List all 15 supported regions and their codes"
            }
        }
    })


@api.route('/regions', methods=['GET'])
def get_regions():
    regions_list = [
        {"id": idx, "code": code, "name": name}
        for idx, (code, name) in enumerate(app.REGION_DISPLAY, start=1)
    ]
    return jsonify({
        "status": "success",
        "total_regions": len(regions_list),
        "regions": regions_list
    })


@api.route('/create', methods=['GET', 'POST'])
@api.route('/api/create', methods=['GET', 'POST'])
@api.route('/gen', methods=['GET', 'POST'])
@api.route('/make', methods=['GET', 'POST'])
def create_endpoint():
    # 1. Extract parameters from GET query params or POST body (JSON / Form)
    region_param = None
    count_param = None

    if request.method == 'POST':
        # Check JSON body
        if request.is_json:
            json_data = request.get_json(silent=True) or {}
            region_param = json_data.get('region') or json_data.get('server')
            count_param = json_data.get('count') or json_data.get('amount') or json_data.get('total')
        # Check Form body
        if not region_param:
            region_param = request.form.get('region') or request.form.get('server')
        if not count_param:
            count_param = request.form.get('count') or request.form.get('amount') or request.form.get('total')

    # Fallback to URL query string
    if not region_param:
        region_param = request.args.get('region') or request.args.get('server')
    if not count_param:
        count_param = request.args.get('count') or request.args.get('amount') or request.args.get('total')

    # Normalize region (Default: BD)
    selected_region = app.normalize_region(region_param) if region_param else "BD"

    # Normalize count (Default: 1, clamp between 1 and 20)
    try:
        count = int(count_param) if count_param else 1
    except (ValueError, TypeError):
        count = 1
    count = max(1, min(count, 20))

    # Name is preset automatically (no name parameter required)
    default_nickname = f"G100{selected_region[:2]}"[:7]

    try:
        results = app.create_accounts_api(
            region=selected_region,
            count=count,
            nickname_prefix=default_nickname
        )

        if not results:
            return jsonify({
                "status": "error",
                "message": f"Failed to generate account for region '{selected_region}'. Please check network connection or proxy."
            }), 500

        # Clean accounts: remove 'plain_password' and avoid duplicate output
        cleaned_accounts = []
        for acc in results:
            item = dict(acc)
            item.pop("plain_password", None)
            cleaned_accounts.append(item)

        response_data = {
            "status": "success",
            "region": selected_region,
            "requested_count": count,
            "created_count": len(cleaned_accounts),
            "accounts": cleaned_accounts
        }

        return jsonify(response_data), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


def run_api(host="0.0.0.0", port=5000, debug=False):
    if not debug:
        app.start_auto_restart()
        app.start_version_auto_update()
    banner = f"""
====================================================================
  🚀 FREE FIRE GUEST ACCOUNT GENERATOR API (OB55)
====================================================================
  📡 Server running on : http://{host}:{port}
  🔗 Local access      : http://127.0.0.1:{port}
  
  📌 API Parameters:
     • region : BD, IND, BR, US, PK, SG, etc. (Default: BD)
     • count  : 1, 2, 5... (Default: 1)
     • Name   : Automatically preset! No need to provide name.

  👉 Example Requests:
     • http://127.0.0.1:{port}/create?region=BD&count=1
     • http://127.0.0.1:{port}/create?region=IND&count=2
     • http://127.0.0.1:{port}/create?region=BR
====================================================================
"""
    print(banner, flush=True)
    api.run(host=host, port=port, debug=debug, threaded=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Guest Generator API Server")
    parser.add_argument("--host", default="0.0.0.0", help="Host address (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", 5000)), help="Port number (default: 5000)")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode")
    args = parser.parse_args()

    run_api(host=args.host, port=args.port, debug=args.debug)
