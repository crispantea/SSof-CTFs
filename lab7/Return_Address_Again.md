# **Challenge – Return Address Again**

## **Vulnerability**

**Format String Vulnerability Leading to Return Address Overwrite.**

User-controlled input is passed directly to `printf()` as a format string, allowing arbitrary memory writes. This can be leveraged to overwrite the saved return address on the stack and redirect execution flow.

---

## **Where**

The vulnerability exists in the `vuln()` function, where user input is read into a buffer and then passed directly to `printf()` without a fixed format string.

---

## **Impact**

An attacker can:

* Write arbitrary values to stack memory
* Overwrite the saved return address
* Redirect execution flow
* Force execution of the `win()` function and retrieve the flag

---

## **NOTE**

* The program does **not** call `win()` explicitly
* After `printf()` finishes, the function returns
* The saved return address is stored on the stack
* `%hhn` allows precise, one-byte writes
* The `printf()` output counter can only increase

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send an input containing the addresses of each byte of the saved return address.
3. Use controlled padding so each `%hhn` writes the desired byte.
4. Let `vuln()` return.
5. Observe execution jumping to `win()`.

---

## **Exploit Payload**

The payload consists of four stack addresses corresponding to the saved return address bytes, followed by padding and four `%hhn` writes.

---

## **Target Redirection**

The goal is to overwrite the saved return address so that:

```
return address → win
```

When `vuln()` finishes, execution continues at `win()` instead of returning to `main()`.

---

## **Write Addresses Used**

The payload places the following addresses at the start of the input:

* `0xffffdd0e`
* `0xffffdd0f`
* `0xffffdd0d`
* `0xffffdd0c`

Each address corresponds to one byte of the saved return address on the stack.

They are ordered according to the **byte values of the `win()` address**, not by memory order.

---

## **How Stack Arguments Are Used**

* Each 4-byte address placed at the start of the input becomes a stack argument
* They are accessed using:

  * `%7$hhn`
  * `%8$hhn`
  * `%9$hhn`
  * `%10$hhn`
* Each `%hhn` writes one byte to its corresponding return-address byte

---

## **Padding Calculus**

Before any padding is applied, the program has already printed:

```
4 addresses × 4 bytes = 16 characters
```

Padding is then applied incrementally.

### Write `0x04`

```
244 − 16 = 228 → %244c
```

---

### Write `0x08`

```
8 − 4 = 4 → %4c
```

---

### Write `0x91`

```
145 − 8 = 137 → %137c
```

---

### Write `0xF6`

```
246 − 145 = 101 → %101c
```

Each `%hhn` writes the lowest byte of the printed character count, resulting in the exact desired byte values.

---

## **Execution Flow After Exploit**

1. `printf(buffer)` processes the malicious format string.
2. The saved return address is overwritten byte by byte.
3. `vuln()` returns.
4. Execution jumps directly to `win()`.
5. The flag is printed.

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Return_Address_Again.py)