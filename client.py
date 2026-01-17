import requests

resp = requests.get(url="http://127.0.0.1:5000/api/chat?prompt=what is a pencil ")

print(resp.text)