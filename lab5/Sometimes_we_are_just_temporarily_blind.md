# **Challenge – Sometimes we are just temporarily blind**

## **Vulnerability**

**Blind Boolean‑Based SQL Injection in the Search Bar.**
Although blog posts are no longer displayed, the **search query is still executed by the database** and the page leaks information through the **number of returned “articles”**. This allows extraction of data **character‑by‑character** using true/false conditions.

## **Where**

The vulnerability is present in the **search functionality** at:

```
http://ssof2526.challenges.cwte.me:25262
```

Even though no blog posts are rendered, the SQL query is still processed by the backend.

---

## **Concept of the Attack**

Because the application no longer displays query results, a **blind SQL injection** technique was required:

* If a condition evaluates to **true**, the response contains **N articles (N > 0)**.
* If the condition is **false**, the response shows **0 articles**.
* This Boolean behavior allows the attacker to **reconstruct database values one character at a time**.

The script works as follows:

1. A SQL condition is injected.
2. The payload is **URL‑encoded** so it is interpreted correctly as an HTTP parameter.
3. The response is analyzed:

   * **More than 0 articles → condition is TRUE**
   * **0 articles → condition is FALSE**
4. For each character position, the script **iterates through every character in a predefined charset**.
5. When a character makes the condition true, that character is confirmed for that position.
6. The process repeats until no more characters are found.

---

## **Step 1 – Table Enumeration**

To enumerate database tables, the following payload was injected into the **search bar**:

```sql
%' AND substr((SELECT name FROM sqlite_master WHERE type='table' LIMIT 1 OFFSET N),P,1)='X' --
```

### **Explanation**

* `sqlite_master` contains the list of all tables.
* `LIMIT 1 OFFSET N` selects **one table at index N**.
* `substr(..., P, 1)` extracts **a single character at position P**.
* `'X'` is a **guessed character from the charset**.
* The script **loops through all characters** until:

  * The page returns **articles > 0**, confirming the correct character.

This process revealed the hidden table:

```
super_s_sof_secrets
```

---

## **Step 2 – Column Enumeration**

Once the table was known, its columns were extracted using:

```sql
%' AND substr((SELECT name FROM pragma_table_info('super_s_sof_secrets') 
LIMIT 1 OFFSET N),P,1)='X' --
```

### **Explanation**

* `pragma_table_info()` returns **column metadata** for a given table.
* `OFFSET N` selects a specific column.
* `substr()` extracts the column name **one character at a time**.
* The same **charset brute‑force + Boolean validation** method is applied.

This revealed the column:

```
secret
```

---

## **Step 3 – Secret Extraction (Flag)**

After identifying the target column, the flag was extracted using:

```sql
%' AND substr((SELECT secret FROM super_s_sof_secrets 
LIMIT 1 OFFSET 0),P,1)='X' --
```

### **Explanation**

* `SELECT secret FROM super_s_sof_secrets` targets the sensitive value.
* `OFFSET 0` selects the only row in the table.
* `substr(..., P, 1)` extracts **one character of the secret at a time**.
* For each position `P`, all characters from the charset are tested.
* When a guessed character returns **articles > 0**, it is confirmed.
* This repeats until the entire flag is reconstructed.

---

## **Impact**

An attacker can:

* Enumerate hidden tables.
* Extract column names.
* Steal sensitive secrets.
* Fully dump protected database content **without any visible output**.

This proves that **hiding output does not prevent SQL injection exploitation**.

[extract_table_name](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab5/extract_table_name.py)

[extract_column_name](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab5/extract_column_name.py)

[extract_secret_row](https://gitlab.rnl.tecnico.ulisboa.pt/ssof2526/writeups/ist1106324/-/blob/master/code/lab5/extract_secret_row.py)