# **Challenge – PwnTools Sockets**

## **Vulnerability**

**Server-side number-incrementing logic without meaningful restrictions.**
The server allows the user to repeatedly request additional numbers until a target is reached, with no limit, validation, or constraint on how many `MORE` requests can be performed.

## **Where**

The behavior occurs in the interactive socket service running at:

```
nc mustard.stt.rnl.tecnico.ulisboa.pt 25055
```

The commands accepted by the service are:

```
MORE
FINISH
```

## **Impact**

The user can freely request numbers using `MORE` until the accumulated value matches the server’s target.
Since there is no limit on how many times `MORE` can be used and no additional checks are enforced, it is always possible to reach the target exactly.

## **Notes**

* The interaction is performed over raw sockets instead of HTTP.
* The server sends structured text responses that always include:

  * the current value
  * the target value
  * the “What do you want?” prompt
* PwnTools simplifies handling the socket communication.

## **Steps to Reproduce**

1. Connect to the service using netcat or PwnTools:

   ```
   nc mustard.stt.rnl.tecnico.ulisboa.pt 25055
   ```

2. The server displays:

   * a welcome message
   * the **target value**
   * the **current value**
   * the prompt asking whether to send `MORE` or `FINISH`.

3. Read the server’s initial message and extract:

   * the target number (appears after “to …”)
   * the current number (from “CURRENT = …”)

4. As long as the current value is not equal to the target, send:

   ```
   MORE
   ```

   Each time, the server updates the current value and prints a new status message.

5. After receiving the updated output, read the new `CURRENT = <n>` and continue sending `MORE` until it matches the target.

6. Once the current value equals the target, send:

   ```
   FINISH
   ```

7. The server responds with the final message completing the interaction.

[POC](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab2/PwnTools_Sockets.py)