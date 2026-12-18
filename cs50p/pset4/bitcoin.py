#sample program not verified due to absence of api key
import sys
import requests

if len(sys.argv) == 1:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")
    
response = requests.get("rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey").json()
amount = response["data"]["priceUsd"] * n
print(f"${amount:,.4f}")
