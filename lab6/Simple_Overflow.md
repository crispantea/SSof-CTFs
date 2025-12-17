# **Challenge - Simple Overflow**

## **Vulnerability**

Stack-based **Buffer Overflow** caused by the unsafe use of the `gets()` function, which does not perform any boundary checking on user input.

---

## **Where**

The vulnerability is present in the `main()` function, specifically when user input is read into a fixed-size buffer:

```c
char buffer[128];
gets(buffer);
```

---

## **Impact**

Exploiting this vulnerability allows an attacker to overwrite adjacent stack variables.
In this case, it allows changing the value of the `test` variable from `0` to a non-zero value, triggering the win condition and revealing the flag.

---

## **NOTE**

* `gets()` reads an arbitrary amount of data until a newline is found.
* The `test` variable is stored on the stack immediately after `buffer`.

---

## **Steps to Reproduce**

1. Connect to the remote service.
2. Send more than **128 bytes** as input.
3. The input overflows the buffer and overwrites the `test` variable.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab6/Simple_Overflow.py)
