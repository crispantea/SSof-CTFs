# **Challenge – Return Address**

## **Vulnerability**

**Stack-based Buffer Overflow allowing Return Address Overwrite.**

The program uses `gets()` to read user input into a small stack buffer, allowing an attacker to overwrite the **saved return address** of the function and redirect execution flow.

---

## **Where**

The vulnerability is present in the `challenge()` function:

```c
void challenge() {
  char buffer[10];
  gets(buffer);
}
```

The buffer is too small and `gets()` performs **no bounds checking**, making it possible to overwrite stack metadata.

---

## **Impact**

By overflowing the buffer, an attacker can:

* Overwrite the saved return address on the stack
* Redirect execution flow after `challenge()` returns
* Force execution of the `win()` function
* Obtain the flag

---

## **NOTE**

* The address of the `win()` function was obtained using **GDB**:

```gdb
p win
```

* To calculate how many bytes were required to reach the return address, the following expression was used in GDB:

```gdb
p (long)0xffffc7ec - (long)&buffer
```

This computes the exact offset between the start of `buffer` and the saved return address on the stack.

---

## **Steps to Reproduce**

1. Connect to the remote service.
2. Use GDB to determine the address of the `win()` function.
3. Calculate the offset from the buffer to the saved return address.
4. Fill the buffer with padding until the return address is reached.
5. Overwrite the return address with the address of `win()`.
6. Send the crafted payload.
7. When `challenge()` returns, execution jumps to `win()`.
8. The flag is printed.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab6/Return_Address.py)
