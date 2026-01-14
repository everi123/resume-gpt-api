import requests
import sys

def test_remote_api(service_url):
    # Remove trailing slash if present
    if service_url.endswith('/'):
        service_url = service_url[:-1]
        
    url = f"{service_url}/ask"
    
    payload = {
        "question": "What machine learning projects does Dav have?"
    }
    headers = {
        "Content-Type": "application/json"
    }

    print(f"🚀 Sending request to {url}...")
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        print("\n✅ Success!")
        print(f"Question: {payload['question']}")
        print(f"Answer: {data['answer']}")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the server. Check the URL.")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        if 'response' in locals():
            print(f"Status: {response.status_code}")
            print(f"Body: {response.text}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_remote.py <YOUR_RENDER_URL>")
        print("Example: python test_remote.py https://resumegpt-api.onrender.com")
    else:
        test_remote_api(sys.argv[1])
