import requests
import json

BASE_URL = "http://localhost:8000"

def test_auth_api():
    print("Testing Auth API...")
    
    # Test registration
    print("\n1. Testing User Registration:")
    reg_data = {
        "email": "testuser@example.com",
        "password": "securepassword123"
    }
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=reg_data)
        print(f"Registration Status: {response.status_code}")
        print(f"Registration Response: {response.json()}")
        if response.status_code == 200:
            user_data = response.json()
            print(f"Registered user ID: {user_data.get('id')}")
    except Exception as e:
        print(f"Registration Error: {e}")
    
    # Test login
    print("\n2. Testing User Login:")
    login_data = {
        "email": "testuser@example.com",
        "password": "securepassword123"
    }
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        print(f"Login Status: {response.status_code}")
        print(f"Login Response: {response.json()}")
        if response.status_code == 200:
            token_data = response.json()
            token = token_data.get('access_token')
            print(f"Received token: {token[:20] if token else 'None'}...")
            return token
    except Exception as e:
        print(f"Login Error: {e}")
        return None

def test_chatbot_api(token):
    print("\n\nTesting Chatbot API...")
    
    if not token:
        print("Cannot test chatbot API without a valid token")
        return
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    print("\n3. Testing Chatbot Message Processing:")
    chat_data = {
        "message": "Add a task to buy groceries"
    }
    try:
        response = requests.post(f"{BASE_URL}/api/chatbot/message", json=chat_data, headers=headers)
        print(f"Chatbot Status: {response.status_code}")
        print(f"Chatbot Response: {response.json()}")
    except Exception as e:
        print(f"Chatbot Error: {e}")

def test_health_check():
    print("\n\nTesting Health Check:")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health Check Status: {response.status_code}")
        print(f"Health Check Response: {response.json()}")
    except Exception as e:
        print(f"Health Check Error: {e}")

if __name__ == "__main__":
    print("Testing the newly added Auth and Chatbot APIs...")
    
    test_health_check()
    token = test_auth_api()
    test_chatbot_api(token)
    
    print("\n\nAPI Testing Complete!")