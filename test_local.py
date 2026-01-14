import requests
import json

def test_api():
    url = "http://localhost:8000/ask"
    payload = {
        "question": "What is David's experience with Python?"
    }
    headers = {
        "Content-Type": "application/json"
    }

    try:
        print(f"Sending request to {url}...")
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        print("\n✅ Success!")
        print(f"Question: {payload['question']}")
        print(f"Answer: {data['answer']}")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API. Is the server running?")
        print("Run 'uvicorn app.main:app --reload' in a separate terminal.")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        if 'response' in locals():
            print(f"Response status: {response.status_code}")
            print(f"Response body: {response.text}")

if __name__ == "__main__":
    test_api()
