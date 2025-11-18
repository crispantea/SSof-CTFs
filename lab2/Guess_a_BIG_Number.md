# **Challenge – Guess a BIG Number**

## **Vulnerability**

**Brute-force via information disclosure.**
The server reveals whether the guessed value is **Higher** or **Lower**, which makes finding the secret number trivial with binary search.

## **Where**

The vulnerability is in the endpoint:

```
/number/<guess>
```

## **Impact**

An attacker can consistently find the correct number in a small number of requests, instead of trying all 100k possibilities.
No rate-limit or protection exists.

## **Notes**

* Session state persists across requests.
* The hint messages fully reveal the direction of the search.

## **Steps to Reproduce**

1. Navigate to the challenge endpoint:
   **[http://mustard.stt.rnl.tecnico.ulisboa.pt:23052](http://mustard.stt.rnl.tecnico.ulisboa.pt:23052)**

2. Start a new HTTP session so the server maintains your guessing state.

3. The server reveals the guessing range (0 to 100000) and asks you to guess the hidden number.

4. Begin the attack using **binary search**.
   Your first tentative value is the **midpoint** of the full range.

5. Send a GET request to `/number/<guess>` with this initial midpoint.

6. The server’s response will tell you how to adjust the range:

   * **If the response is “Higher!”**
     → Your guess is too low.
     → Update the **lower bound** to the value you just guessed.
   * **If the response is “Lower”**
     → Your guess is too high.
     → Update the **upper bound** to the value you just guessed.
   * If neither appears, you hit the **correct number**.

7. **Compute the next tentative value**:
   After updating the lower and upper bounds, calculate the **new midpoint** of the reduced range.
   This midpoint becomes your next guess.
   *This step halves the search interval each round, making the attack very efficient.*

8. Repeat the process:
   send the guess → read feedback → update bounds → compute next midpoint.

9. Continue until the guessed value matches the server’s secret number.
   At that moment, the server responds confirming the correct value.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab2/Guess_a_BIG_Number.py)
