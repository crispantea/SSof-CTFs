# **Challenge – Short Local Read**

## **Vulnerability**

**Format String Vulnerability.**

The program uses user‑controlled input directly as the format string in a `printf()` call, allowing direct reading of stack memory.

---

## **Where**

The vulnerability exists where the program prints user input using `printf()` without specifying a fixed format string, even though the input buffer is very small.

---

## **Impact**

An attacker can:

* Read values directly from the stack
* Dereference pointers stored on the stack
* Leak local variables
* Print the secret flag without overflowing the buffer

---

## **NOTE**

* The smaller buffer size does not prevent exploitation
* The local variable `secret_value` is stored on the stack
* `secret_value` holds a pointer to the flag
* A single format string is enough to leak it

---

## **Steps to Reproduce**

1. Connect to the remote challenge service at the provided host and port.
2. Send the input `%7$s` to the program.
3. The program passes this input directly to `printf()`.
4. `printf()` interprets `%7$s` as:

   * Access the 7th value on the stack
   * Treat it as a pointer to a string
   * Print the string it points to
5. The program outputs the contents of `secret_value`, which is the flag.
6. Read and display the server’s response.

---

## **Exploit Payload**

The payload used is `%7$s`.

---

## **Payload Explanation**

* The script connects to the remote service.
* It sends `%7$s` as input.
* `%7$s` tells `printf()` to read the 7th stack argument.
* That stack argument corresponds to the `secret_value` pointer.
* `printf()` dereferences that pointer and prints the flag.
* The script receives the output and prints it to the screen.

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Short_Local_Read.py)
