#problem 1: make get request to api and print it in json format
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
print(response)
data = response.json()
print(data)

#problem 2: extract specific field from json responce    
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()
for row in data:
    print("ID:" , row["id"])
    print("Title:", row["title"])

# problem 3:pass query parameter in get:   #write
import requests

params = {"userId" : 1}
response = requests.get("https://jsonplaceholder.typicode.com/posts", params=params)
data = response.json()

for post in data:
    print("ID:" , post["id"])
    print("Title:", post["title"])
    print("_"*30)

#problem 4:check and print http status   
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)

if response.status_code == 200:
    print("Request succesfull")
else:
    print("Request failed")

#problem 5: handle  api failure using try and except
import requests
try: 
   url = "https://jsonplaceholder.typicode.com/posts"
   response = requests.get(url)
   data = response.json()
   print(data)

except requests.exceptions.ConnectionError as e:
    print("Error:", e)
except requests.exceptions.Timeout as e:
    print("Error:", e)
except requests.exceptions.HTTPError as e:
    print("Error:", e)
except Exception as e:
    print("Error:", e)

#problem 6: count how many items are there in api request
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()
print(len(data))

#problem 7: find and print items where a field contains a sp word title containing qui 
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()

for post in data:
    if 'que' in post['title']:
        print(post['title'])

#problem 8: store api dict in list  
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()
users = [ ]
for post in data:
    user = {"Id": post['id'], "Tile" : post['title']}
    users.append(user)

print(users)

#problem 9: fetch a single resource using ID   
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Id", data["id"])
    print("Title:", data["title"])
    print("Body:", data["body"])

else : 
    print("Request failed")

#problem 10: call an api multiple times and combine its result

import requests

user_url = "https://jsonplaceholder.typicode.com/users"
post_url= "https://jsonplaceholder.typicode.com/posts"

response = requests.get(user_url)
users = response.json()

all_post = [ ]

for user in users:
    user_id = user['id']
    
    response = requests.get(post_url, params= {"userId": user_id})
    posts = response.json()

for post in posts:
    all_post.append(post)

print(len(all_post))

#problem 11: send a post request to create a new data using json body 
import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "My new post",
    "body" :"This is the content of the post",
    "userID" : 1
    }

response = requests.post(url, json = data)
print("Status code:", response.status_code)
data = response.json()
print(data)

#problem 12: send custom headers in api request 
import requests

url = "https://jsonplaceholder.typicode.com/posts"

header = {
    "Authoriztion": "My new post",
    "Content_type" :"This is the content of the post",
    "Custom_header" : 1
    }

response = requests.post(url, headers=header)
data = response.json()
print(data)

#problem 13: check if key exist in api request before accesiing it 
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()

    if 'title' in data:
        print("Title:", data["title"])
    else:
        print("Title key not found.")

    body = data.get("body", "Body key is missing.")
    print("Body:", body())

else:
    print("Request failed!")

#problem 14: create a small menu based on api program

import requests

base_url = "https://jsonplaceholder.typicode.com/posts"

def get_all_post():
    response = requests.get(url)
    if response.status_code == 200:
        posts = response.json()

        for post in posts:
            print(f"ID : {post['id']}, Title : {post['title']}")
    
    else:
        print("Request failed")

def get_posts_by_user():
    user_id = input("Enter user Id:").strip()

    if not user_id.isdigit():
        print("Invalid user ID.")
    return
    
    params = {"user ID": user_id}
    response = requests.get(url, params=params)

    if response.status_code == 200:
        posts = response.json()

    for post in posts:
        print(f"ID : {post['id']}, Title : {post['title']}")
    
    else:
        print("Request failed")

def get_single_post():
    post_id = input("Enter post ID").strip()
    
    if not post_id.isdigit():
        print("Invalid post ID.")
    return

    url= f"{base_url}/{post_id}"
    response = requests.get(url, params=params)

    if response.status_code == 200:
        posts = response.json()

    for post in posts:
        print(f"ID : {post['id']}, Title : {post['title']}")
    
    else:
        print("Request failed")

def menu():
    while True:
        print("\n-----Menu-----")
        print("1. Get all posts")
        print("2. Get posts by user")
        print("3. Get a single post")
        print("EXIT")

    choice = input("Enter a choice:").strip()

    if choice == 1:
        get_all_post()
    elif choice == 2:
        get_posts_by_user
    elif choice == 3:
        get_single_post
    elif choice == 4:
        print("Exiting program!!")
        # break

    else:
        print("Invalid choice. choose from 1 to 4")

if __name__ ==  "__main__":
    menu()
