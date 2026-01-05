import requests
import os
import dotenv
import json

# Load environment variables
dotenv.load_dotenv()
API_KEY = os.getenv('API_KEY')

# Test with a single UPC
test_upc = "630509512638"  # Board Game (Monopoly)

params = {
    'api_key': API_KEY,
    'type': 'product',
    'amazon_domain': 'amazon.com',
    'gtin': test_upc,
    'include_summarization_attributes': 'true',
    'skip_gtin_cache': 'true'
}

print(f"Testing UPC: {test_upc}")
print(f"API Request URL: https://api.rainforestapi.com/request")
print(f"Parameters: {json.dumps({k: v for k, v in params.items() if k != 'api_key'}, indent=2)}")
print("\n" + "="*80 + "\n")

try:
    response = requests.get('https://api.rainforestapi.com/request', params=params, timeout=20)
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print("\n" + "="*80 + "\n")
    
    data = response.json()
    print("Full API Response:")
    print(json.dumps(data, indent=2))
    
    if data.get('product'):
        print("\n✅ Product found!")
        print(f"ASIN: {data['product'].get('asin')}")
        print(f"Title: {data['product'].get('title')}")
    else:
        print("\n❌ No product data in response")
        
except Exception as e:
    print(f"❌ Error: {str(e)}")
