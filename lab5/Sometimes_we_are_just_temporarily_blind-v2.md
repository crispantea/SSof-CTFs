# **Challenge – Sometimes we are just temporarily blind (v2)**

## **Overview**

This challenge is a **direct follow‑up** of **Task 2.1 – Sometimes we are just temporarily blind**.
The vulnerability, exploitation method, and extraction logic are **exactly the same**, with the **only difference** being that the **flag is now case‑sensitive**.

```
http://ssof2526.challenges.cwte.me:25262
```

---

## **Vulnerability**

**Blind Boolean‑Based SQL Injection in the search bar**, identical to Task 2.1.
Although blog posts remain hidden, the backend still evaluates the SQL query and leaks information through the **number of returned articles**, enabling full blind data extraction.

---

## **Exploitation**

The **same three‑step blind extraction process** was reused:

1. **Table enumeration** via `sqlite_master`
2. **Column enumeration** via `pragma_table_info`
3. **Secret extraction** via `substr()` with Boolean validation

The same logic was applied:

* Inject a Boolean condition,
* URL‑encode the payload,
* Iterate through each character in the charset,
* Confirm correctness based on whether the page returns **0 or more than 0 articles**.

The only adjustment required was ensuring that the **charset included both lowercase and uppercase characters**, since the flag is **case‑sensitive** in this version.

---

## **Result**

Using the exact same blind SQL injection technique as Task 2.1, the **case‑sensitive flag was successfully extracted**.

---

## **Note**

This challenge does not introduce a new vulnerability or exploit chain.
For a **complete technical explanation of the attack logic, payload construction, Boolean probing, and character‑by‑character extraction**, refer to:

[Sometimes we are just temporarily blind](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/lab5/Sometimes_we_are_just_temporarily_blind.md)
