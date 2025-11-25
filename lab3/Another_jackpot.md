# Challenge Another jackpot writeup

## Vulnerability
Race Condition in Authentication Flow

## Where
The vulnerability exists in:
- The `/login` endpoint's session management
- The gap between setting the session username and verifying credentials
- The `jackpot` endpoint's admin privilege check

## Impact
Exploiting this vulnerability allows:
- Gaining temporary admin session privileges
- Accessing the `/jackpot` endpoint as admin
- Retrieving the flag without valid admin credentials

## Concurrency Analysis
The concurrency vulnerability occurs due to an insecure authentication sequence:
1. The login function first sets `current_session.username = username` (line 135)
2. Then it verifies if the credentials are valid (lines 137-146)
3. If credentials are invalid, it reverts the session username to `None`
4. Between steps 1 and 3, there's a window where the session has the admin username but before credential verification fails
5. During this window, accessing `/jackpot` will pass the admin check and reveal the flag

## Steps to reproduce

1. Start with a valid session cookie obtained from the application

2. Launch two concurrent threads:
   - **Login thread**: Continuously sends login requests with username "admin" and any password
   - **Jackpot thread**: Continuously accesses the `/jackpot` endpoint with the same session

3. The login thread performs the race condition by:
   - Sending POST requests to `/login` with username "admin" and arbitrary password
   - This temporarily sets the session username to "admin" before credential verification
   - The credential verification fails and reverts the username, but there's a timing window

4. The jackpot thread repeatedly:
   - Sends GET requests to `/jackpot` endpoint
   - Checks the response for the flag pattern
   - Eventually catches the session in the vulnerable state where:
     - The username is set to "admin" (from login request)
     - The credential verification hasn't completed/reverted yet

5. When the race condition is successfully exploited:
   - The `/jackpot` endpoint sees the session with username "admin"
   - The admin privilege check passes
   - The flag is returned in the response

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab3/Another_jackpot.py)