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

    response = requests.get(url, headers=headers)
    #You use the requests library to send HTTP requests. This is a standard way to make requests in Python.

    data = response.json()
   
    return [key["name"] for key in data["result"]]


def get_value(key):
    url = f"https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/storage/kv/namespaces/{CF_NAMESPACE_ID}/values/{key}"

    headers = {
        "Authorization": f"Bearer {CF_API_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    data = response.text
   
    return data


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
    pageview_data = []
    daily_keys = [k for k in keys if k.startswith("pv_daily")]
    daily_data = []
    for key in daily_keys:
      parts = key.split("||")
      value = get_value(key)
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
      value = get_value(key)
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
      value = get_value(key)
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

