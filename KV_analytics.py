import requests
import os
import json

# add env to zshrc
CF_ACCOUNT_ID = os.environ.get("CF_ACCOUNT_ID")
CF_NAMESPACE_ID = os.environ.get("CF_NAMESPACE_ID")
CF_NAMESPACE_NAME = os.environ.get("CF_NAMESPACE_NAME")
CF_API_TOKEN = os.environ.get("CF_API_TOKEN")


def get_all_keys():
    url = f"https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/storage/kv/namespaces/{CF_NAMESPACE_ID}/keys"

    headers = {
        "Authorization": f"Bearer {CF_API_TOKEN}"
    }

    #You use the requests library to send HTTP requests. This is a standard way to make requests in Python.
    # Cloudflare returns at most 1000 keys per request, so follow the cursor until there are no more pages.
    keys = []
    params = {}
    while True:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        keys.extend(key["name"] for key in data["result"])

        cursor = data["result_info"].get("cursor")
        if not cursor:
            return keys
        params = {"cursor": cursor}


def get_values(keys):
    url = f"https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/storage/kv/namespaces/{CF_NAMESPACE_ID}/bulk/get"

    headers = {
        "Authorization": f"Bearer {CF_API_TOKEN}"
    }

    values = {}
    # Cloudflare allows at most 100 keys per bulk request
    for i in range(0, len(keys), 100):
        response = requests.post(url, headers=headers, json={"keys": keys[i:i + 100]})
        response.raise_for_status()
        values.update(response.json()["result"]["values"])

    return values


# if __name__ == "__main__":
#     keys = get_all_keys()
#     all_data = []
#     for key in keys:
#         value = get_value(key)
#         all_data.append(json.loads(value))

# with open("analytics.json", "w") as f:
#     json.dump(all_data, f)


if __name__ == "__main__":
    keys = get_all_keys()
    values = get_values([k for k in keys if k.startswith(("pv_daily", "pv_country", "pv_device"))])
    pageview_data = []
    daily_keys = [k for k in keys if k.startswith("pv_daily")]
    daily_data = []
    for key in daily_keys:
      parts = key.split("||")
      value = values[key]
      daily_data.append({
          "dimension":parts[0],
          "page": parts[1],
          "date": parts[2],
          "pageviews": value
      })
    country_keys = [k for k in keys if k.startswith("pv_country")]
    country_data = []
    for key in country_keys:
      parts = key.split("||")
      value = values[key]
      country_data.append({
          "dimension":parts[0],
          "country": parts[2],
          "page": parts[1],
          "date": parts[3],
          "pageviews": value
      })
    device_keys = [k for k in keys if k.startswith("pv_device")]
    device_data = []
    for key in device_keys:
      parts = key.split("||")
      value = values[key]
      device_data.append({
          "dimension":parts[0],
          "device": parts[2],
          "page": parts[1],
          "date": parts[3],
          "pageviews": value
      })
    pageview_data = daily_data + country_data + device_data
    
with open("analytics.json", "w") as f:
    json.dump(pageview_data, f)

