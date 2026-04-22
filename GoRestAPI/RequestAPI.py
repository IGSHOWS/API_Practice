import requests
import json
import random
import string   

base_url = "https://gorest.co.in"

auth_token = "Bearer c4521f948c3099c09a449ef1cc570e5b6efc9fce5c78f9c8aba7a7cd491bdc31"

def generate_random_email():
    name = ''.join(random.choices(string.ascii_letters, k=10))
    email = f"{name.lower()}@example.com"  
    return email


# GET request to retrieve a list of users
def get_request():
    url = base_url + "/public/v2/users"
    print("Sending GET request to:", url)
    headers = {
        "Authorization": auth_token
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    json_data = response.json()
    json_formatted = json.dumps(json_data, indent=4)  # Format the JSON response for better readability
    print("GET request successful. Response:",json_formatted)

def post_request():
    url = base_url + "/public/v2/users"
    print("Sending POST request to:", url)
    headers = {
        "Authorization": auth_token,
        # "Content-Type": "application/json"
    }
    # Generate random user data
    data = {
        "name": "YOYO Ji",
        "email": generate_random_email(),
        "gender": "male",
        "status": "active" 
    }
    response = requests.post(url,json=data, headers=headers)  
    json_data = response.json()
    json_formatted = json.dumps(json_data, indent=4)  # Format the JSON response for better readability
    print("json POST response body: ", json_formatted)
    user_id = json_data.get("id")
    assert response.status_code == 201
    assert "name" in json_data and json_data["name"] == data["name"]
    return user_id


def put_request(user_id):
    url = base_url + f"/public/v2/users/{user_id}"
    print("Sending PUT request to:", url)
    headers = {
        "Authorization": auth_token,
        "Content-Type": "application/json"
    }
    # Generate random user data
    data = {
        "name": "Gupta Ji yoyo",
        "email": generate_random_email(),
        "gender": "male",
        "status": "inactive" 
    }
    response = requests.put(url, json=data, headers=headers)
    assert response.status_code == 200
    json_data = response.json()
    json_str = json.dumps(json_data, indent=4)
    print("json PUT response body: ", json_str)
    assert json_data["id"] == user_id
    # assert json_data["name"] == "Naveen Automation Labs"
    print(".......PUT/Update USER IS DONE.......")
    print(".......=====================.......")


def delete_request(user_id):
    url = base_url + f"/public/v2/users/{user_id}"
    print("Sending DELETE request to:", url)
    headers = {
        "Authorization": auth_token
    }
    response = requests.delete(url, headers=headers)
    assert response.status_code == 204
    print("User with ID", user_id, "has been deleted successfully.")    

# Call the request function
get_request()
user_id = post_request()    
put_request(user_id)
delete_request(user_id)


