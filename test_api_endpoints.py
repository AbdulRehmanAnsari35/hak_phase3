import asyncio
import json
from datetime import datetime, timedelta
from jose import jwt
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

# Import the settings to get the secret
import sys
sys.path.append('backend')
from backend.app.core.config import settings

# Create a mock token for testing
def create_mock_token():
    # Create a token with a mock user ID
    to_encode = {"userId": "mock-user-id-123"}
    expire = datetime.utcnow() + timedelta(hours=24)  # Token valid for 24 hours
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.BETTER_AUTH_SECRET, algorithm=settings.ALGORITHM)
    return encoded_jwt

async def test_api_endpoints():
    import httpx
    
    # Create a mock token
    token = create_mock_token()
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    base_url = "http://localhost:8000/api"
    
    print("Testing API endpoints with mock token...")
    print(f"Using token: {token[:20]}...")
    print()
    
    async with httpx.AsyncClient() as client:
        # Test GET /todos - Fetch all tasks
        print("1. Testing GET /todos/ (fetch tasks)")
        try:
            response = await client.get(f"{base_url}/todos/", headers=headers)
            print(f"   Status: {response.status_code}")
            if response.headers.get('content-type', '').startswith('application/json'):
                print(f"   Response: {response.json()}")
            else:
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"   Error: {e}")
        print()
        
        # Test POST /todos - Create a new task
        print("2. Testing POST /todos/ (create task)")
        new_task = {
            "title": "Test task from API test",
            "description": "This is a test task created via API",
            "completed": False
        }
        try:
            response = await client.post(f"{base_url}/todos/", headers=headers, json=new_task)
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
        
        # Assuming we got a task ID from the previous step, let's update it
        # For this example, I'll hardcode a task ID since the creation might fail without proper DB setup
        task_id = None  # Will be set if creation succeeds
        
        # Let's try to get all tasks first to find an existing one
        try:
            response = await client.get(f"{base_url}/todos/", headers=headers)
            if response.status_code == 200:
                if response.headers.get('content-type', '').startswith('application/json'):
                    response_json = response.json()
                    if isinstance(response_json, list) and len(response_json) > 0:
                        task_id = response_json[0]['id']
                        print(f"   Using existing task ID: {task_id} for update/delete tests")
                        
                        # Test PUT /todos/{id} - Update a task
                        print("3. Testing PUT /todos/{id} (update task)")
                        update_data = {
                            "title": "Updated test task",
                            "completed": True
                        }
                        try:
                            response = await client.put(f"{base_url}/todos/{task_id}", headers=headers, json=update_data)
                            print(f"   Status: {response.status_code}")
                            if response.headers.get('content-type', '').startswith('application/json'):
                                print(f"   Response: {response.json()}")
                            else:
                                print(f"   Response: {response.text}")
                        except Exception as e:
                            print(f"   Error: {e}")
                        print()
                        
                        # Test DELETE /todos/{id} - Delete a task
                        print("4. Testing DELETE /todos/{id} (delete task)")
                        try:
                            response = await client.delete(f"{base_url}/todos/{task_id}", headers=headers)
                            print(f"   Status: {response.status_code}")
                            if response.headers.get('content-type', '').startswith('application/json'):
                                print(f"   Response: {response.json()}")
                            else:
                                print(f"   Response: {response.text}")
                        except Exception as e:
                            print(f"   Error: {e}")
                        print()
                else:
                    print("   No tasks found in the database.")
        except Exception as e:
            print(f"   Could not get existing tasks for update/delete tests: {e}")
            print("   This might be because no tasks exist in the database yet or due to other issues.")
            print()

if __name__ == "__main__":
    asyncio.run(test_api_endpoints())