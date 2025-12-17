# **Challenge – Calling Functions**

## **Vulnerability**

Stack-based **Buffer Overflow** caused by the unsafe use of the `gets()` function, which does not perform any boundary checking on user input.

---

## **Where**

The vulnerability is present in the following code:

```c
int (*fp)();
char buffer[32];
gets(buffer);
```

The function pointer `fp` is stored **immediately before** the buffer on the stack.

---

## **Impact**

By overflowing the buffer, an attacker can:

* Overwrite the function pointer `fp`
* Redirect execution flow
* Force the program to call an arbitrary function
* Execute the hidden `win()` function and retrieve the flag

---

## **NOTE**

* The program checks whether `fp` is non-NULL before calling it.
* Overwriting `fp` with the address of `win()` satisfies this condition.
* The address of `win()` was obtained using **GDB**:

```gdb
p win
```

---

## **Steps to Reproduce**

1. Connect to the remote service.
2. Use GDB to find the address of the `win()` function.
3. Fill the buffer with **32 bytes** of padding.
4. Append the address of `win()`.
5. Send the crafted payload.
6. The `fp` function pointer is overwritten.
7. The program calls `fp()`, redirecting execution to `win()`.
8. The flag is printed.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab6/Calling_Functions.py)
