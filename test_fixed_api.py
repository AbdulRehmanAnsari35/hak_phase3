import asyncio
import json
from datetime import datetime, timedelta
from jose import jwt
from dotenv import load_dotenv
import httpx

# Load environment variables
load_dotenv('backend/.env')

import sys
sys.path.append('backend')
from backend.app.core.config import settings

async def test_api_endpoints():
    # Create a token for the test user we created
    # Use the actual user ID from the local database
    to_encode = {"userId": "a388e822-b9a7-4f33-84e8-4c8824417f13"}
    expire = datetime.utcnow() + timedelta(hours=24)  # Token valid for 24 hours
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=settings.ALGORITHM)
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    base_url = "http://localhost:8000/api/v1"
    
    print("Testing API endpoints with mock token...")
    print()
    
    async with httpx.AsyncClient() as client:
        # Test GET /api/v1/todos - Fetch all tasks
        print("1. Testing GET /api/v1/todos (fetch tasks)")
        try:
            response = await client.get(f"{base_url}/todos", headers=headers)
            print(f"   Status: {response.status_code}")
            if response.headers.get('content-type', '').startswith('application/json'):
                print(f"   Response: {response.json()}")
            else:
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"   Error: {e}")
        print()
        
        # Test POST /api/v1/todos - Create a new task
        print("2. Testing POST /api/v1/todos (create task)")
        new_task = {
            "title": "Test task from API test",
            "description": "This is a test task created via API",
            "completed": False,
            "priority": "medium"
        }
        try:
            response = await client.post(f"{base_url}/todos", headers=headers, json=new_task)
            print(f"   Status: {response.status_code}")
            if response.headers.get('content-type', '').startswith('application/json'):
                if response.status_code == 200:
                    task_data = response.json()
                    task_id = task_data['data']['id']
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
    asyncio.run(test_api_endpoints())