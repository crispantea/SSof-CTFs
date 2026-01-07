# **Challenge – Simple Local Read**

## **Vulnerability**

**Format String Vulnerability.**

The program uses user‑controlled input directly as the format string in a `printf()` call, allowing an attacker to read arbitrary values from the stack.

---

## **Where**

The vulnerability is located in the function that prints user input, where the input buffer is passed to `printf()` without a fixed format string.

---

## **Impact**

An attacker can:

* Read values stored on the stack
* Leak local variables
* Dereference pointers present on the stack
* Print the secret flag even though it is never explicitly printed by the program

---

## **NOTE**

* The variable `secret_value` is a local stack variable
* It stores a pointer returned by `get_flag()`
* Format string specifiers allow stack traversal and pointer dereferencing
* No control‑flow hijacking or memory corruption is required

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send a crafted format string as input.
3. Use stack enumeration knowledge to target the stack position where `secret_value` is stored.
4. Apply a string dereference format specifier to that stack offset.
5. Receive the program output and observe the leaked secret value.

---

## **Exploit Payload**

The payload consists of a format string that accesses the **7th stack argument** and interprets it as a pointer to a string, causing `printf()` to print the contents of `secret_value`.

---

## **Payload Explanation**

* The chosen stack offset corresponds to the location of `secret_value`
* The string dereference format specifier forces `printf()` to treat the value as a pointer
* The memory pointed to by `secret_value` contains the flag
* As a result, the flag is printed directly to standard output

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Simple_Local_Read.py)
