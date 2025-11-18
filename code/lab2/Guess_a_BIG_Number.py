import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 23052

link = f"{SERVER}:{PORT}"

s = requests.Session()

s.get(link)

valMin = 0
valMax = 100000

val_to_test = int((valMax - valMin)/ 2)
while(True):

    response = s.get(link + "/number/" + str(val_to_test))
    print(response.text)
    if ("Lower" in response.text):
        valMax = val_to_test
        print
    elif ("Higher!" in response.text):
        valMin = val_to_test
    else:
        print("Value found: " + response.text)
        break

    val_to_test = int((valMax - valMin)/ 2) + valMin
    print("Next value to test " + str(val_to_test))