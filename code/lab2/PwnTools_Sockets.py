from pwn import *
import re

HOST = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25055

io = remote(HOST, PORT)

# Receive the welcome & parse target
banner = io.recvuntil(b"What do you want?")
text = banner.decode()

print(text)

# Extract target (the number after "to ")
target = int(re.search(r"to\s+(\d+)", text).group(1))

# Extract current
current = int(re.search(r"CURRENT\s*=\s*(\d+)", text).group(1))

print(f"Target = {target}, Current = {current}")

# Main loop
while current != target:
    # Request more
    io.sendline(b"MORE")

    # Read response until NEXT prompt
    response = io.recvuntil(b"What do you want?")
    s = response.decode()
    print(s)

    # Update current
    current = int(re.search(r"CURRENT\s*=\s*(\d+)", s).group(1))
    print(f"Current updated: {current}")

# When we reach the target
io.sendline(b"FINISH")

final = io.recvall().decode()
print("Final response:")
print(final)
