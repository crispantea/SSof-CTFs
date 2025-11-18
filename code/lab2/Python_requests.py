import requests
import re

SERVER='http://mustard.stt.rnl.tecnico.ulisboa.pt:25053'

helloLink = f"{SERVER}/hello"
moreLink = f"{SERVER}/more"
finishLink = f"{SERVER}/finish"

session = requests.Session()

r = session.get(helloLink)

targetValue = int(re.search(r"target\s+(\d+)", r.text).group(1))
currentValue = int(re.search(r"Your current value is:\s*(\d+)", str(r.content)).group(1))


while(True):
    if targetValue ==  currentValue:
        r = session.get(finishLink)
        break

    r = session.get(moreLink)
    currentValue = int(re.search(r"Your current value is:\s*(\d+)", str(r.content)).group(1))
    print("Target: " + str(targetValue) + ", Current Value: " + str(currentValue))

print(r.content)
