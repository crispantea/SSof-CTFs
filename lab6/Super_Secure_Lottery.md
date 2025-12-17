# **Challenge – Super Secure Lottery**

## **Vulnerability**

**Stack-based Buffer Overflow leading to Logic Bypass.**

The program reads more data than the destination buffer can hold, allowing an attacker to overwrite adjacent stack memory and force a successful comparison.

---

## **Where**

The vulnerability exists in the `run_lottery()` function:

```c
#define GUESS_SIZE 64
#define LOTTERY_LEN 8

char guess[LOTTERY_LEN];
read(0, guess, GUESS_SIZE);
```

The `guess` buffer is only **8 bytes**, but `read()` allows **64 bytes** to be written, overflowing the buffer.

---

## **Impact**

An attacker can:

* Overwrite adjacent stack memory beyond `guess`
* Control both operands of the `memcmp()` comparison
* Force the lottery check to always succeed
* Obtain the flag without guessing the random value

---

## **NOTE**

* This exploit does **not require knowing the lottery value**
* The attack abuses a **logic flaw caused by memory corruption**
* No return address overwrite is required

---

## **Steps to Reproduce**

1. Connect to the remote service.
2. Send an input larger than `LOTTERY_LEN`.
3. The oversized input overwrites both:

   * The `guess` buffer
   * The memory region holding the `prize` pointer or its referenced value
4. When `memcmp()` compares the first 8 bytes, both values match.
5. The program prints the flag.

---

## **Exploit Payload**

```python
payload = b'1' * 64
```

---

## **Result**

Because both the guessed value and the prize value are overwritten with the same repeated bytes, the `memcmp()` comparison succeeds, and the program prints the secret flag.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab6/Super_Secure_Lottery.py)
