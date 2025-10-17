import requests

response = requests.get('http://127.0.0.1:8080/api/sports')
response.encoding = 'utf-8'
print(response.json())
