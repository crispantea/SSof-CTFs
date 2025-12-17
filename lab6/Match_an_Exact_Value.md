# **Challenge – Match an Exact Value**

## **Vulnerability**

Stack-based **Buffer Overflow** caused by the unsafe use of the `gets()` function, which does not perform any boundary checking on user input.

---

## **Where**

The vulnerability is present in the `main()` function, specifically when user input is read into a fixed-size buffer:

```c
char buffer[64];
gets(buffer);
```

The `test` variable is stored on the stack **right before** `buffer`.

---

## **Impact**

By overflowing the buffer, an attacker can:

* Overwrite the value of the `test` variable.
* Set `test` to a controlled value.
* Satisfy the win condition and obtain the **flag**.

---

## **NOTE**

* The system runs on **x86 architecture**, which is **little-endian**.
* The target value `0x61626364` corresponds to the ASCII string `"abcd"`.
* Due to little-endian memory layout, the bytes must be written **in reverse order** as `dcba`.

---

## **Steps to Reproduce**

1. Connect to the remote service.
2. Fill the `buffer` completely with **64 bytes** of padding.
3. Append **4 bytes** to overwrite the `test` variable.
4. Use the reversed byte order (`dcba`) to match `0x61626364`.
5. Send the payload to the program.
6. The `test` variable is overwritten with the correct value.
7. The program prints the flag.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab6/Match_an_Exact_Value.py)
