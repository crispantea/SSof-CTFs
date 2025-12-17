# **Challenge – Super Secure System**

## **Vulnerability**

**Stack-based Buffer Overflow with Controlled Stack Rewriting.**

The program copies user input into a fixed-size stack buffer without proper bounds checking, allowing an attacker to **overwrite adjacent stack values** and ultimately redirect execution flow.

---

## **Where**

The vulnerability exists in the password verification logic:

```c
char buffer[32];
strcpy(buffer, password);
```

The `buffer` is too small and sits next to important stack values that must remain valid for the program to continue executing correctly.

---

## **Impact**

An attacker can:

* Overwrite **specific stack values** (not just the return address)
* Preserve stack integrity to avoid segmentation faults
* Redirect execution to the privileged code path
* Print the secret flag without knowing the password

---

## **NOTE**

* This exploit **does not blindly smash the stack**
* Several stack values must be carefully controlled so the function can return normally
* GDB + pwndbg were used to:

  * Inspect stack layout
  * Identify required stack values
  * Extract GOT addresses
  * Locate the exact instruction that prints the flag

---

## **Steps to Reproduce**

1. Inspect the binary with GDB:

```gdb
disas main
stack 20
x/20wx 0x804a000
```

2. Identify:

   * The buffer size
   * Stack values that must be preserved
   * The address of the privileged `printf()` call
   * Required GOT entries for safe execution

3. Craft a payload that:

   * Fills the buffer
   * Overwrites the **first sensitive stack variable**
   * Inserts valid pointers instead of random data
   * Redirects execution to the privileged code path

4. Send the payload to the remote service.

---

## **Exploit Payload**

```python
payload = b'1'*36 + p32(0x804a010) + p32(0xffffc7a8) + p32(0x080487d9)
```

### **Payload Breakdown**

* `b'1'*36`
  → Fills the buffer **up to the first stack variable that must hold a valid value**
  → Prevents random data from corrupting critical stack entries

* `p32(0x804a010)`
  → Valid `_GLOBAL_OFFSET_TABLE_` entry to avoid invalid memory dereference

* `p32(0xffffc7a8)`
  → Restores a valid stack pointer / frame value

* `p32(0x080487d9)`
  → Redirects execution to the `printf()` call that prints the flag

---

## **Result**

Instead of crashing due to corrupted stack state, the program returns cleanly and jumps into the privileged code path that prints the flag.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab6/Super_Secure_System.py)
