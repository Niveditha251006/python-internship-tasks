
import requests

try:
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    data = response.json()

    for post in data[:5]:
        print(post["id"], post["title"])

except Exception as e:
    print("Error:", e)
