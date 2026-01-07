# **Challenge – Write Big Numbers**

## **Vulnerability**

**Format String Vulnerability with Multi-Byte Arbitrary Memory Writes.**

User-controlled input is passed directly to `printf()`, allowing controlled byte-level writes to arbitrary memory locations.

---

## **Where**

The vulnerability exists in the function that reads user input into a buffer and passes it directly to `printf()` without specifying a fixed format string.

---

## **Impact**

An attacker can:

* Write arbitrarily large values to memory
* Modify global variables byte by byte
* Bypass strict value comparisons
* Force execution of privileged logic and retrieve the flag

---

## **NOTE**

* `target` is a global variable
* The program checks for an exact 32-bit value (`0xdeadbeef`)
* Writing such a value requires multiple writes
* `%hhn` allows writing **one byte at a time**
* The `printf()` output counter can **only increase**

---

## **Steps to Reproduce**

1. Connect to the remote challenge service.
2. Send an input containing one address per byte of `target`.
3. Order those addresses by the **byte values to be written**.
4. Pad the output so each `%hhn` writes the intended byte.
5. Trigger the success condition and receive the flag.

---

## **Exploit Payload**

The payload consists of four addresses followed by padding and four `%hhn` writes.

---

## **Byte Layout of `target`**

The desired value is:

```
target = 0xdeadbeef
```

On little-endian x86, memory is laid out as:

| Address      | Byte | Decimal |
| ------------ | ---- | ------- |
| `0x0804c044` | EF   | 239     |
| `0x0804c045` | BE   | 190     |
| `0x0804c046` | AD   | 173     |
| `0x0804c047` | DE   | 222     |

---

## **Why Write Order Matters**

The `%hhn` format specifier writes:

```
(number of characters printed so far) mod 256
```

Since the printed character count **can only increase**, bytes must be written in **ascending value order**, not memory order.

Sorted by value:

| Value | Hex | Address      |
| ----- | --- | ------------ |
| 173   | AD  | `0x0804c046` |
| 190   | BE  | `0x0804c045` |
| 222   | DE  | `0x0804c047` |
| 239   | EF  | `0x0804c044` |

This ordering guarantees that the output counter never needs to decrease.

---

## **How Stack Arguments Are Used**

* Each 4-byte address placed at the start of the input becomes a stack argument
* They are accessed using positional specifiers:

  * `%7$hhn`
  * `%8$hhn`
  * `%9$hhn`
  * `%10$hhn`

Each `%hhn` writes to its corresponding address.

---

## **Padding Calculus**

Before any padding is applied, the program has already printed:

```
4 addresses × 4 bytes = 16 characters
```

From this point, padding is calculated incrementally.

### Write `0xAD` (173)

```
173 − 16 = 157
```

Add padding so the printed character count reaches 173, then write the byte.

---

### Write `0xBE` (190)

```
190 − 173 = 17
```

Add 17 more characters, then write the next byte.

---

### Write `0xDE` (222)

```
222 − 190 = 32
```

Add 32 more characters, then write the next byte.

---

### Write `0xEF` (239)

```
239 − 222 = 17
```

Add 17 more characters, then write the final byte.

Each `%hhn` writes **exactly the intended value** because the output counter matches the target byte at that moment.

---

## **Final Memory State**

| Address      | Byte |
| ------------ | ---- |
| `0x0804c044` | EF   |
| `0x0804c045` | BE   |
| `0x0804c046` | AD   |
| `0x0804c047` | DE   |

```
target = 0xdeadbeef
```

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab7/Write_Big_Numbers.py)