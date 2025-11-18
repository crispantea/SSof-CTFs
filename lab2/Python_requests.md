# **Challenge – Python requests**

## **Vulnerability**

**Unrestricted progression of the game state.**
The server allows the client to request `/more` as many times as needed, and each request updates the running total without any limitation.

## **Where**

The relevant logic is exposed in:

```
/hello
/more
/finish
```

## **Impact**

A user can reach the target value simply by repeating `/more` until the accumulated value matches the target.
No restrictions or safeguards prevent unlimited progression.

## **Notes**

* The server reveals both the **target value** and the **current value**.
* The session maintains state across requests.
* There is no enforced limit on the number of `/more` requests.

## **Steps to Reproduce**

1. Visit the challenge entrypoint:
   **[http://mustard.stt.rnl.tecnico.ulisboa.pt:25053/hello](http://mustard.stt.rnl.tecnico.ulisboa.pt:25053/hello)**

2. Start a session so that the server keeps track of the current value.

3. Read the response and extract the **target value** and the **current value**.

4. Request `/more` to update the current value.

5. After each `/more` request, read the new current value provided by the server.

6. Continue requesting `/more` until the current value becomes exactly equal to the target value.

7. Once the values match, access `/finish` to complete the challenge.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab2/Python_requests.py)
