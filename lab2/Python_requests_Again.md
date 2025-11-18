# **Challenge – Python requests Again**

## **Vulnerability**

**Client-controlled attempt counter.**
The number of remaining `/more` requests is stored in a cookie that the client can freely modify.

## **Where**

The limitation mechanism is exposed through:

```
/hello
/more
/finish
```

and enforced via the cookie:

```
remaining_tries
```

## **Impact**

Although the server claims the user may only call `/more` once, this restriction can be bypassed by manually resetting the cookie value.
As a result, the user can make unlimited `/more` requests and eventually reach any target value, even when the generated increments are very small.

## **Notes**

* Both the **target value** and the **current value** are disclosed by the server.
* The number of allowed `/more` requests is kept entirely on the client side.
* No integrity checks are applied to the cookie.

## **Steps to Reproduce**

1. Start at the challenge entrypoint:
   **[http://mustard.stt.rnl.tecnico.ulisboa.pt:25054/hello](http://mustard.stt.rnl.tecnico.ulisboa.pt:25054/hello)**

2. Read the server message to obtain the **target value** and the initial **current value**.

3. Send a request to `/more` to update the current value.

4. After each `/more` request, the server tells you that no further `/more` requests remain (the counter reaches zero).

5. Before performing the next `/more`, simply **reset the cookie** `remaining_tries` back to `"1"` in your session.

6. This allows you to call `/more` again despite the server’s limitation.

7. Repeat:
   request `/more` → read updated current value → reset cookie → request again.

8. Continue until the current value becomes exactly equal to the target value.

9. When the values match, access `/finish` to complete the challenge.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab2/Python_requests_Again.py)