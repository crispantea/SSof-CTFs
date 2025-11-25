# Challenge Pickles in a seri(al)ous race writeup

## Vulnerability
Race Condition in File System State Management leading to Insecure Deserialization

## Where
The vulnerability exists in the interaction between:
- Mode checking and reset functionality (`check_mode()` and `reset()` functions)
- The pickle loading mechanism in Classy note mode
- The interaction between Free note and Classy note modes when accessing the same storage directory

## Impact
Exploiting this vulnerability allows:
- Arbitrary code execution on the server through pickle deserialization
- Reading arbitrary files from the server filesystem (including the flag)
- Complete server compromise

## Concurrency Analysis
The concurrency vulnerability exists in the time-of-check to time-of-use (TOCTOU) window between the mode verification and the actual file operations. When multiple processes access the same user directory simultaneously, they can interfere with each other's mode state, allowing an attacker to:
1. Start in Classy mode (which uses pickle)
2. Switch the underlying files to Free mode content 
3. Trick the Classy mode into deserializing malicious pickle payloads

## Steps to reproduce

1. Start the first process and select Classy note mode (option 0)
   - This passes the mode check and prepares to read/write notes
   - The process is now waiting for user input for the action choice

2. While the first process is waiting, start a second process with the same username
   - Select Free note mode (option 1)
   - This will reset the directory and set mode to FREE
   - Choose to write a note (option 1)
   - Provide a note name and create a malicious pickle payload as content

3. The malicious payload should contain a `__reduce__` method that executes system commands
   - For example, a payload that runs `cat /flag.txt` or other system commands

4. Return to the first process and continue with the read operation
   - Choose to read a note (option 0)
   - Provide the same note name used in the second process
   - The Classy mode will attempt to deserialize the malicious pickle file
   - This executes the embedded commands, revealing the flag

5. The exploit works because:
   - Process 1 verified the mode was CLASSY but hasn't read the file yet
   - Process 2 changed the actual file content to malicious pickle data
   - Process 1 deserializes the malicious content, executing arbitrary code

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab3/Pickles_in_a_seri(al)ous_race.py)