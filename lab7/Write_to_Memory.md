# **Challenge – Write to Memory**

## **Vulnerability**

**Format String Vulnerability with Arbitrary Memory Write (`%n`).**

The program allows user‑controlled input to be interpreted as a format string by `printf()`, enabling writes to arbitrary memory locations.

---

## **Where**

The vulnerability is located in the function that reads user input into a local buffer and passes it directly to `printf()` without specifying a fixed format string.

---

## **Impact**

An attacker can:

* Write arbitrary values to memory
* Modify global variables
* Bypass logical checks
* Trigger privileged program behavior and print the flag

---

## **NOTE**

* The variable `target` is a **global variable**, not stored on the stack
* `printf()`’s `%n` format specifier writes to memory instead of printing
* The value written corresponds to the number of characters printed so far
* No buffer overflow or control‑flow hijack is required

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send a crafted input containing:

   * The memory address of `target`
   * A format string that triggers a write using `%n`
3. The program passes this input directly to `printf()`.
4. `printf()` interprets part of the input as an address and later uses it as the destination for `%n`.
5. The value of `target` is modified.
6. The program detects that `target` is no longer zero and prints the flag.

---

## **Exploit Payload**

The payload consists of the memory address of `target` followed by the format string `%7$n`.

---

## **Payload Explanation**

* The script connects to the remote service.
* It sends the address `0x0804c040`, which corresponds to the global variable `target`.
* This address is placed at the beginning of the input so it appears on the stack.
* The format string `%7$n` tells `printf()` to:

  * Access the 7th stack argument
  * Treat it as a pointer
  * Write the number of characters printed so far to that address
* As a result, a non‑zero value is written to `target`.

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Write_to_Memory.py)
