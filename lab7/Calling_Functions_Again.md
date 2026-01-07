# **Challenge – Calling Functions Again**

## **Vulnerability**

**Format String Vulnerability Leading to Global Offset Table (GOT) Overwrite.**

User-controlled input is passed directly to `printf()`, allowing arbitrary memory writes via format string specifiers. This can be leveraged to overwrite GOT entries and redirect execution flow.

---

## **Where**

The vulnerability exists in the `vuln()` function, where user input is printed using `printf()` without a fixed format string, followed by a call to `puts()`.

---

## **Impact**

An attacker can:

* Write arbitrary values to memory
* Overwrite GOT entries
* Redirect function calls to attacker-chosen functions
* Force execution of the `win()` function and print the flag

---

## **NOTE**

* The function `puts()` is called **after** the vulnerable `printf()`
* The address of `puts` is resolved via the GOT
* Overwriting `puts@GOT` allows redirecting execution
* `win()` already exists in the binary and prints the flag
* `%hhn` is used to write one byte at a time

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send an input containing the addresses of individual bytes of `puts@GOT`.
3. Use format string padding to write the address of `win()` byte by byte.
4. Let the program continue execution.
5. Observe `puts()` being redirected to `win()`.

---

## **Exploit Payload**

The payload consists of four addresses corresponding to individual bytes of the `puts@GOT` entry, followed by padding and four `%hhn` writes.

---

## **Target Redirection**

The goal is to overwrite:

```
puts@GOT → win
```

This ensures that when `puts("Bye!")` is called, the program instead executes `win()`.

---

## **Why Byte-Wise Writes Are Used**

* Writing the full address at once is impractical
* `%hhn` allows precise one-byte writes
* The `printf()` output counter can only increase
* Writes must be ordered by ascending byte value

---

## **Write Order and Addresses**

The payload places the following addresses at the start of the input:

* `0x0804c01a`
* `0x0804c01b`
* `0x0804c018`
* `0x0804c019`

Each corresponds to one byte of the `puts@GOT` entry.

These addresses are ordered by the **byte values of the `win()` function address**, not by memory layout.

---

## **Padding Calculus**

Before any padding is applied, the program has already printed:

```
4 addresses × 4 bytes = 16 characters
```

Padding is then applied incrementally:

### First byte

```
244 − 16 = 228 → %244c
```

Writes the first byte of `win()`.

---

### Second byte

```
(previous total + 4) → %4c
```

Writes the second byte.

---

### Third byte

```
(previous total + 14) → %14c
```

Writes the third byte.

---

### Fourth byte

```
(previous total + 124) → %124c
```

Writes the final byte.

Each `%hhn` writes the lowest byte of the current printed character count to its corresponding GOT address.

---

## **Execution Flow After Exploit**

1. `printf(buffer)` processes the malicious format string.
2. The GOT entry for `puts` is overwritten with the address of `win()`.
3. The program calls `puts("Bye!")`.
4. Execution jumps to `win()` instead.
5. The flag is printed.

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Calling_Functions_Again.py)
