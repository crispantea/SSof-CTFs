# **Challenge – Just my boring cookies**

## **Vulnerability**

**Reflected Cross-Site Scripting (XSS).**
User-controlled input is reflected into the HTML page without proper sanitization or encoding, allowing arbitrary JavaScript execution in the victim’s browser.

## **Where**

The vulnerability is present in the **search input field** of the application hosted at:

```
http://ssof2526.challenges.cwte.me:25251
```

The user input is directly reflected into the HTML `value` attribute of an `<input>` tag without proper escaping.

## **Impact**

An attacker can execute arbitrary JavaScript in the context of the victim’s browser.
This allows stealing sensitive data such as:

* Session cookies
* Authentication tokens
* User-specific secrets (including the `SECRET` cookie)

In this challenge, it allows the attacker to **read and display their own cookies**, revealing the challenge flag.

## **Steps to Reproduce**

1. Open the challenge page at:

   ```
   http://ssof2526.challenges.cwte.me:25251
   ```

2. Locate the **search input field** on the page.

3. Enter the following XSS payload into the search field:

   ```
   "><script>alert(document.cookie)</script>
   ```

4. Submit the search query.

5. The browser executes the injected JavaScript because:

   * `"` closes the original `value="..."`
   * `>` closes the `<input>` tag
   * `<script>` is now interpreted as valid HTML

6. A **JavaScript alert box appears displaying `document.cookie`**, exposing all cookies for the current session.

7. Extract the value of the `SECRET` cookie from the alert popup.

8. Submit the extracted value as the flag in the scoreboard.