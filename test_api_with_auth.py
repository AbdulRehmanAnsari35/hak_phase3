import asyncio
import json
from datetime import datetime, timedelta
from jose import jwt

# Import the settings to get the secret
from dotenv import load_dotenv
load_dotenv('backend/.env')

import sys
sys.path.append('backend')
from backend.app.core.config import settings

async def test_api_with_proper_auth():
    import httpx
    
    base_url = "http://localhost:8000"
    
    print("Testing API endpoints with proper authentication flow...")
    print()
    
    async with httpx.AsyncClient() as client:
        # Step 1: Register a test user
        print("1. Registering a test user")
        user_data = {
            "email": "test@example.com",
            "password": "securepassword123"
        }
        try:
            response = await client.post(f"{base_url}/auth/register", json=user_data)
            print(f"   Registration Status: {response.status_code}")
            if response.status_code in [200, 201]:
                user_info = response.json()
                print(f"   User registered: {user_info}")
            else:
                print(f"   Registration failed: {response.text}")
        except Exception as e:
            print(f"   Registration error: {e}")
        print()
        
        # Step 2: Login to get a real token
        print("2. Logging in to get a real token")
        login_data = {
            "email": "test@example.com",
            "password": "securepassword123"
        }
        try:
            response = await client.post(f"{base_url}/auth/login", json=login_data)
            print(f"   Login Status: {response.status_code}")
            if response.status_code == 200:
                auth_response = response.json()
                print(f"   Auth response: {auth_response}")
                # Extract token from response if available
                if 'access_token' in auth_response:
                    token = auth_response['access_token']
                    print(f"   Got token: {token[:20]}...")
                else:
                    print("   No token in response - using mock token for next steps")
                    # Create a mock token as fallback
                    to_encode = {"userId": "mock-user-id-123"}
                    expire = datetime.utcnow() + timedelta(hours=24)
                    to_encode.update({"exp": expire})
                    token = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=settings.ALGORITHM)
            else:
                print(f"   Login failed: {response.text}")
                # Create a mock token as fallback
                to_encode = {"userId": "mock-user-id-123"}
                expire = datetime.utcnow() + timedelta(hours=24)
                to_encode.update({"exp": expire})
                token = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=settings.ALGORITHM)
                print(f"   Using mock token: {token[:20]}...")
        except Exception as e:
            print(f"   Login error: {e}")
            # Create a mock token as fallback
            to_encode = {"userId": "mock-user-id-123"}
            expire = datetime.utcnow() + timedelta(hours=24)
            to_encode.update({"exp": expire})
            token = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=settings.ALGORITHM)
            print(f"   Using mock token: {token[:20]}...")
        print()
        
        # Prepare headers with the token
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        
        # Step 3: Test GET /api/todos/ - Fetch all tasks
        print("3. Testing GET /api/todos/ (fetch tasks)")
        try:
            response = await client.get(f"{base_url}/api/todos/", headers=headers)
            print(f"   Status: {response.status_code}")
            if response.headers.get('content-type', '').startswith('application/json'):
                print(f"   Response: {response.json()}")
            else:
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"   Error: {e}")
        print()
        
        # Step 4: Test POST /api/todos/ - Create a new task
        print("4. Testing POST /api/todos/ (create task)")
        new_task = {
            "title": "Test task from API test",
            "description": "This is a test task created via API",
            "completed": False
        }
        try:
            response = await client.post(f"{base_url}/api/todos/", headers=headers, json=new_task)
            print(f"   Status: {response.status_code}")
            if response.headers.get('content-type', '').startswith('application/json'):
                if response.status_code == 200:
                    task_data = response.json()
                    task_id = task_data['id']
                    print(f"   Response: {task_data}")
                    print(f"   Created task ID: {task_id}")
                else:
                    print(f"   Response: {response.json()}")
            else:
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"   Error: {e}")
        print()

if __name__ == "__main__":
    asyncio.run(test_api_with_proper_auth())