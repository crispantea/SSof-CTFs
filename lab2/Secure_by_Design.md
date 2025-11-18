# **Challenge – Secure by Design**

## **Vulnerability**

**Client-controlled authentication token.**
The server stores the username in a Base64-encoded cookie that the client can modify without any validation.

## **Where**

The weakness is in how the page identifies the user via the cookie:

```
user = <base64-encoded username>
```

## **Impact**

Any user can impersonate **admin** simply by replacing the `user` cookie with the Base64 encoding of `"admin"`.
The server does not verify or protect the cookie value, making the distinction between normal users and admin users ineffective.

## **Notes**

* Base64 encoding is reversible and provides no security.
* The server rewrites `"admin"` to `"fake-admin"` only when submitted through the form—**not** when the cookie is manually edited.
* All authorization logic depends solely on this modifiable cookie.

## **Steps to Reproduce**

1. Access the challenge page:
   **[http://mustard.stt.rnl.tecnico.ulisboa.pt:25056](http://mustard.stt.rnl.tecnico.ulisboa.pt:25056)**

2. Submit any username.
   The page responds with:
   *“Welcome back < username >. Unfortunately our page is still under construction for non-admin users.”*

3. Observe the cookie named `user`.
   It contains the Base64 encoding of the username you entered.

4. Notice that submitting `"admin"` through the form does **not** work—
   the server rewrites it to `"fake-admin"`, which appears Base64-encoded in the cookie.

5. Instead of using the form, manually set the cookie `user` to the Base64 value of:

   ```
   admin
   ```

   which is:

   ```
   YWRtaW4=
   ```

6. Reload the page with this modified cookie in your session.

7. The server now treats you as the admin user and displays the admin-specific content.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab2/Secure_by_Design.py)