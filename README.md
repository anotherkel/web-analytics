# Cloudflare KV Analytics Exporter

This script fetches analytics data stored in a Cloudflare Workers KV namespace and exports it to a local `analytics.json` file.

## What It Does

- Connects to your Cloudflare Workers KV using your account and namespace credentials.
- Retrieves all keys from the namespace.
- Fetches values for keys related to daily, country, and device pageviews.
- Parses and organizes the data into structured JSON.
- Saves the combined analytics data to `analytics.json`.

## Requirements

- Python 3.x
- `requests` library

## Setup

1. **Install dependencies:**
   ```sh
   python3 -m pip install requests
   ```

2. **Set environment variables:**
   Make sure the following environment variables are set in your shell (e.g., in `.zshrc` or `.bashrc`):
   - `CF_ACCOUNT_ID`
   - `CF_NAMESPACE_ID`
   - `CF_API_TOKEN`

   Example:
   ```sh
   export CF_ACCOUNT_ID=your_account_id
   export CF_NAMESPACE_ID=your_namespace_id
   export CF_API_TOKEN=your_api_token
   ```

3. **Run the script:**
   ```sh
   python3 KV_analytics.py
   ```
   If you get `No module named 'requests'`, `python3` is pointing at a Python without it. On this Mac, use `/usr/local/bin/python3 KV_analytics.py`.

4. **View the dashboard:**
   ```sh
   python3 -m http.server 8000 --bind 127.0.0.1
   ```
   Then open <http://localhost:8000/dashboard.html>. Press Ctrl+C to stop the server.

## Output

- The script will create (or overwrite) a file called `analytics.json` in the current directory, containing all the fetched analytics data.

## Notes

- The script expects your KV keys to be formatted with double pipes (`||`) separating fields, e.g., `pv_daily||page_name||date`.
- Make sure your API token has permissions to read from the specified KV