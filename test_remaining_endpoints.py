import requests
import json

base_url = 'http://localhost:5001'

print('=== Testing Remaining API Endpoints ===\n')

# First, get all plans to work with
try:
    response = requests.get(f'{base_url}/api/plans')
    plans = response.json()
    print(f'Found {len(plans)} plans in database')
    if plans:
        test_plan_id = plans[0]['id']
        print(f'Using plan ID: {test_plan_id}')
    else:
        print('No plans found, creating one for testing...')
        create_data = {'prompt': 'Test plan for remaining endpoints'}
        create_response = requests.post(f'{base_url}/api/plans', json=create_data)
        if create_response.status_code == 201:
            test_plan = create_response.json()
            test_plan_id = test_plan['id']
            print(f'Created test plan with ID: {test_plan_id}')
        else:
            print('Failed to create test plan')
            test_plan_id = None
    print()
except Exception as e:
    print(f'Error getting plans: {e}')
    test_plan_id = None
    print()

# Test GET specific plan endpoint
if test_plan_id:
    try:
        response = requests.get(f'{base_url}/api/plans/{test_plan_id}')
        print('Get specific plan endpoint:')
        print(f'Status: {response.status_code}')
        if response.status_code == 200:
            plan = response.json()
            print(f'Plan ID: {plan.get("id")}')
            print(f'Title: {plan.get("title")}')
        else:
            print(f'Error: {response.json()}')
        print()
    except Exception as e:
        print(f'Get specific plan test failed: {e}')
        print()

# Test UPDATE plan endpoint
if test_plan_id:
    try:
        update_data = {
            'title': 'Updated Test Plan',
            'description': 'This plan has been updated for testing'
        }
        response = requests.put(f'{base_url}/api/plans/{test_plan_id}', json=update_data)
        print('Update plan endpoint:')
        print(f'Status: {response.status_code}')
        if response.status_code == 200:
            updated_plan = response.json()
            print(f'Updated title: {updated_plan.get("title")}')
            print(f'Updated description: {updated_plan.get("description")}')
        else:
            print(f'Error: {response.json()}')
        print()
    except Exception as e:
        print(f'Update plan test failed: {e}')
        print()

# Test DELETE plan endpoint
if test_plan_id:
    try:
        response = requests.delete(f'{base_url}/api/plans/{test_plan_id}')
        print('Delete plan endpoint:')
        print(f'Status: {response.status_code}')
        if response.status_code == 204:
            print('Plan deleted successfully')
        else:
            print(f'Error: {response.json()}')
        print()
    except Exception as e:
        print(f'Delete plan test failed: {e}')
        print()

# Test image generation endpoint (may fail without valid API key)
try:
    image_data = {'prompt': 'A simple floor plan of a small house'}
    response = requests.post(f'{base_url}/generate-image', json=image_data)
    print('Generate image endpoint:')
    print(f'Status: {response.status_code}')
    if response.status_code == 200:
        print('Image generated successfully (binary data returned)')
    elif response.status_code == 500:
        error = response.json()
        print(f'Expected error (likely missing API key): {error.get("error")}')
    else:
        print(f'Unexpected response: {response.json()}')
    print()
except Exception as e:
    print(f'Generate image test failed: {e}')
    print()

print('=== Remaining Endpoints Testing Completed ===')
