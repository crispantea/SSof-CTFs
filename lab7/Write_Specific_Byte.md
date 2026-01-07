# **Challenge – Write Specific Byte**

## **Vulnerability**

**Format String Vulnerability with Single‑Byte Memory Write.**

The program interprets user‑controlled input as a format string, allowing precise modification of individual bytes in memory using the `%hhn` format specifier.

---

## **Where**

The vulnerability exists where user input is read into a buffer and passed directly to `printf()` without a fixed format string.

---

## **Impact**

An attacker can:

* Write a single chosen byte to an arbitrary memory address
* Modify only the most significant byte of a variable
* Satisfy strict conditional checks without changing the full value
* Trigger the flag printing logic

---

## **NOTE**

* `target` is a global variable
* The program checks only the **most significant byte** of `target`
* `%hhn` writes the **lowest byte** of the printed character count
* The final value written is taken modulo 256

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send an input containing the address of the most significant byte of `target`.
3. Force `printf()` to print a controlled number of characters.
4. Use `%7$hhn` to write one byte to that address.
5. Observe the success message and flag.

---

## **Exploit Payload**

The payload is composed of the address `0x0804c047`, followed by padding and `%7$hhn`.

---

## **Payload Explanation**

* The script sends the address `0x0804c047`, which points to the most significant byte of `target`.

* Writing this address at the start of the input causes **4 characters** to be printed immediately.

* `%254c` forces `printf()` to print **254 additional characters**.

* At the moment `%7$hhn` is executed, the total number of printed characters is:

  254 + 4 = 258

* `%hhn` writes only the lowest byte of this value:

  258 mod 256 = 2 (`0x02`)

* This sets the most significant byte of `target` to `0x02`, satisfying the condition.

---

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Write_Specific_Byte.py)