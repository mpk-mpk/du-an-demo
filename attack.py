import urllib.request
import urllib.parse

url = "http://localhost:5000/login"
for i in range(500):
    data = urllib.parse.urlencode({
        "username": "admin",
        "password": f"pass{i}"
    }).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, method='POST')
    try:
        urllib.request.urlopen(req)
    except:
        pass  # Ignore errors
    
    if i % 50 == 0:
        print(f"Sent {i} requests...")
