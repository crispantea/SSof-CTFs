# **Challenge – Write Specific Value**

## **Vulnerability**

**Format String Vulnerability with Controlled Memory Write.**

The program allows user input to be interpreted as a format string by `printf()`, making it possible to write a precise value to an arbitrary memory address using `%n`.

---

## **Where**

The vulnerability exists in the function that reads user input into a local buffer and passes it directly to `printf()` without a fixed format string.

---

## **Impact**

An attacker can:

* Write to arbitrary memory locations
* Precisely control the value written
* Modify global variables
* Bypass application logic and retrieve the flag

---

## **NOTE**

* The variable `target` is a global variable stored outside the stack
* The `%n` format specifier writes the number of printed characters to a given address
* By controlling the number of printed characters, the written value can be fully controlled
* No buffer overflow or return‑address overwrite is needed

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send a crafted input containing the address of `target`.
3. Force `printf()` to print exactly 327 characters.
4. Use `%7$n` to write the printed character count to the target address.
5. Trigger the program’s success condition and receive the flag.

---

## **Exploit Payload**

The payload is composed of the address `0x0804c040`, followed by padding that forces `printf()` to print exactly 327 characters, and finally `%7$n`.

---

## **Payload Explanation**

* The script connects to the remote service.
* It sends the address of `target` as the first bytes of the input.
* The format string `%0323x` causes `printf()` to print 323 characters.
* Combined with the already printed bytes, the total number of printed characters becomes 327.
* `%7$n` instructs `printf()` to write this value to the address stored in the 7th stack position.
* This updates `target` to exactly 327.

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Write_Specific_Value.py)
