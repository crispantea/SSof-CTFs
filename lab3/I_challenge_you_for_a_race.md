# CTF Challenge Writeup: Race Condition in File Access Check

## Vulnerability
Time-of-Check to Time-of-Use (TOCTOU) Race Condition in File Permission Verification

## Where
The vulnerability exists in:
- The `access()` function call that checks file permissions
- The subsequent `fopen()` and `fread()` calls that actually read the file
- The gap between permission verification and file operations in the `/challenge/challenge` binary

## Impact
Exploiting this vulnerability allows:
- Reading any file on the system regardless of permissions
- Bypassing file permission checks to read the root-owned flag file
- Privilege escalation through symbolic link manipulation

## Concurrency Analysis
The concurrency vulnerability is a classic TOCTOU race condition where:
1. The program first checks if the current user has read permissions using `access()`
2. Then later opens and reads the file using `fopen()` and `fread()`
3. Between these two operations, an attacker can change what file the path points to
4. The binary has SUID root permissions (`rws`), so when it reads files, it does so with root privileges

## Steps to reproduce

1. Create a working directory in `/tmp` with write permissions
   - `mkdir /tmp/weird_dir_name`
   - `cd /tmp/weird_dir_name`

2. Create a dummy file that you have read permissions for
   - `touch test.txt`

3. Set up two scripts running concurrently:
   - **Flip script**: Rapidly switches a symbolic link between the dummy file and the target flag file
   - **Runner script**: Continuously executes the challenge binary with the symbolic link as input

4. The flip script performs the race condition attack by:
   - Creating a symbolic link pointing to the dummy file (which passes the `access()` check)
   - Immediately switching the same symbolic link to point to `/challenge/flag`
   - Repeating this rapidly to increase chances of winning the race

5. The runner script repeatedly:
   - Executes the challenge binary with the symbolic link path as input
   - Checks the output for the flag pattern
   - Eventually catches the binary in a state where:
     - `access()` checked permissions on the dummy file (success)
     - `fopen()` and `fread()` actually read from the flag file (success)

6. When the race condition is successfully exploited:
   - The `access()` check passes because it sees the dummy file
   - The subsequent file operations read the flag file with root privileges
   - The flag content is displayed in the output

[runner.sh] (https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab3/runner.sh)
[flip.sh] (https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab3/flip.sh)
[exploitation_commands.md]  (https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab3/exploitation_commands.md)