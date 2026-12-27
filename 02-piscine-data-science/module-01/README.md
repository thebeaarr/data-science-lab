# Module 01: Data Warehouse

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![SQL](https://img.shields.io/badge/language-SQL-informational)
![Status](https://img.shields.io/badge/status-in%20progress-yellow)

Second module of the 42 **Piscine Data Science**. The raw sales data loaded in
[module 00](../module-00/) (four monthly tables and an `items` table) is turned
into a single, clean `customers` table that analysts can query.

---

## Context: ETL and ELT

Both terms describe how raw data becomes clean data ready for analysis. Each one
has the same three steps, done in a different order.

| Step | Meaning |
|---|---|
| **Extract** | Read the raw data from its sources (here, CSV files) |
| **Transform** | Clean it: combine tables, remove duplicates, add missing information |
| **Load** | Store it in the database used for analysis (the *data warehouse*) |

- **ETL**: the data is transformed *before* it is loaded, usually by an external
  program, so only clean data ever reaches the warehouse.
- **ELT**: the raw data is loaded *first* and transformed *inside* the database
  with SQL.

This piscine follows the **ELT** pattern. Module 00 loaded the raw CSV files as
they were, and module 01 transforms them with SQL inside PostgreSQL.

```
module 00  CSV files ──▶ data_2022_oct / nov / dec, data_2023_jan, items   (Extract + Load)
module 01  ex01 stack ──▶ ex02 deduplicate ──▶ ex03 merge items            (Transform)
```

---

## Environment

| Component | Detail |
|---|---|
| Database | PostgreSQL 17 in Docker (`postgres:17`), database `piscineds` |
| GUI | pgAdmin 4 in Docker, on the same network as the database |
| Setup | [`module-00/ex00/docker-compose.yml`](../module-00/ex00/) |
| Client | `psql`, run from the Debian VM |

Every script in this module is run the same way:

```bash
psql -U <login> -d piscineds -h localhost -W -f exNN/<script>.sql
```

---

## Exercises

| Ex | Turn-in | Task | Result |
|---|---|---|---|
| 00 | *(live demo)* | Browse the database in a GUI and search by ID | pgAdmin |
| 01 | `customers_table.sql` | Combine every `data_202*_*` table into `customers` | 16 536 158 rows |
| 02 | `remove_duplicates.sql` | Delete exact duplicates and repeats sent within 1 second | 15 337 305 rows (1 198 853 removed) |
| 03 | `fusion.*` | Merge `items` into `customers` without losing information | *to do* |

---

### Ex00: Show me your DB

**Goal:** use a graphical tool to browse the database and look up rows by ID.

**Tool:** pgAdmin 4, running as a second service in the module 00
`docker-compose.yml` and opened in a browser through an SSH tunnel:

```bash
ssh -p <port> -L 5050:localhost:5050 <user>@localhost   # then open http://localhost:5050
```

**Registering the server:**

| Field | Value | Why |
|---|---|---|
| Host | `postgres` | Inside the pgAdmin container, `localhost` is pgAdmin itself. On the Docker network, the database is reached by its **service name**. |
| Port | `5432` | Default PostgreSQL port inside the network |
| Database / user | `piscineds` / your login | Same credentials as `psql` |

**Searching by ID:**
- Right-click a table → *View/Edit Data → Filtered Rows…* → `user_id = 576802932`
- or, in the Query Tool:
  ```sql
  SELECT * FROM customers WHERE product_id = 5826980 LIMIT 50;
  ```

> The data grid is read-only (🔒) because the raw tables have no primary key:
> pgAdmin needs one to know which row an edit applies to.

---

### Ex01: customers table

**Goal:** put every monthly table into one table named `customers`.

**Concept: `UNION ALL` vs `JOIN`**

| | `UNION ALL` | `JOIN` |
|---|---|---|
| Direction | vertical: stacks rows | horizontal: puts columns side by side |
| Requires | the same columns, in the same order | a column to match on |
| Used in | **ex01**: same columns, different months | **ex03**: add `items` columns to each event |

`UNION` (without `ALL`) would also remove duplicates, which is ex02's job and is
much slower, because PostgreSQL must sort or hash all 16 M rows to compare them.

**Solution (`ex01/customers_table.sql`):**

```sql
DROP TABLE IF EXISTS customers;

CREATE TABLE customers AS
SELECT * FROM data_2022_oct
UNION ALL
SELECT * FROM data_2022_nov
UNION ALL
SELECT * FROM data_2022_dec
UNION ALL
SELECT * FROM data_2023_jan;
```

`CREATE TABLE … AS SELECT` creates the table and fills it in one step. Column
names and types come from the query result. Constraints and indexes are not
copied, but the source tables have none.

**Verification:**

| Check | Expected |
|---|---|
| Command output | `SELECT 16536158` |
| `SELECT COUNT(*) FROM customers;` | 16 536 158 = 4 102 283 + 4 635 837 + 3 533 286 + 4 264 752 |
| `SELECT MIN(event_time), MAX(event_time) FROM customers;` | `2022-10-01 00:00:00+00` → `2023-01-31 23:59:58+00` |
| `\d customers` | same 6 columns and types as the `data_*` tables |

The `data_*` tables are only read, never modified. `customers` is an independent
copy, so it roughly doubles the disk space used by the customer data:

```sql
SELECT pg_size_pretty(pg_total_relation_size('customers'));
```

---

### Ex02: remove duplicates

**Goal:** delete duplicate rows from `customers`, including events that the
server sent twice within 1 second.

**Two kinds of duplicates**

| Kind | Example | Rule |
|---|---|---|
| Exact | two identical rows at `00:06:22` | gap of **0 s** |
| Server repeat | the same event at `00:00:32` and `00:00:33` | gap of **1 s** |

Both are covered by one rule. A row is a duplicate if an **identical event**
(same `event_type`, `product_id`, `price`, `user_id` and `user_session`)
happened **0 or 1 second before it**.

**Concept: window functions**

A window function lets each row look at the rows around it. `LAG(col)` returns
the value of `col` in the previous row of the same window:

```sql
LAG(event_time) OVER (
    PARTITION BY event_type, product_id, price, user_id, user_session  -- one group per identical event
    ORDER BY event_time                                                -- "previous" = just before in time
)
```

- `PARTITION BY` contains **every column except `event_time`**. If a column were
  missing, different events would be treated as duplicates and real data would
  be deleted.
- `PARTITION BY` groups `NULL` values together (unlike `=`), so identical events
  with a missing session are still detected.

**Solution (`ex02/remove_duplicates.sql`):**

```sql
BEGIN;   -- all or nothing: on error, customers stays untouched

DROP TABLE IF EXISTS customers_dedup;

CREATE TABLE customers_dedup AS
SELECT event_time, event_type, product_id, price, user_id, user_session
FROM (
    SELECT *,
           LAG(event_time) OVER (
               PARTITION BY event_type, product_id, price, user_id, user_session
               ORDER BY event_time
           ) AS prev_time
    FROM customers
) AS t
WHERE prev_time IS NULL                              -- first event of its group
   OR event_time - prev_time > INTERVAL '1 second';  -- a real new action

DROP TABLE customers;
ALTER TABLE customers_dedup RENAME TO customers;

COMMIT;
```

**How it works**

1. The subquery adds `prev_time` to each row. A window function cannot be used
   directly in `WHERE`, so it is computed first and filtered outside.
2. Rows with a gap of 0 s or 1 s are left out of the new table.
3. The old table is dropped and the clean one takes its name with
   `ALTER TABLE … RENAME TO` (instant: no data is copied).
4. `BEGIN … COMMIT` makes the swap atomic. PostgreSQL can roll back `CREATE`,
   `DROP` and `RENAME`, so a failure never leaves the database without a
   `customers` table.

A burst of clicks, each compared with the previous row:

```
00:00:32  remove_from_cart  5779403   prev = NULL  → keep
00:00:33  remove_from_cart  5779403   gap = 1 s    → delete (server repeat)
00:00:33  remove_from_cart  5779403   gap = 0 s    → delete (exact duplicate)
00:00:40  remove_from_cart  5779403   gap = 7 s    → keep   (real second action)
```

The script can safely be run again: every kept row is more than 1 s after its
previous identical event, so a second run removes nothing.

**Alternative: delete in place with `ctid`**

`ctid` is the physical address of a row. It is unique even without a primary
key, so it can tell `DELETE` which of two identical rows to remove:

```sql
DELETE FROM customers
WHERE ctid IN (
    SELECT ctid
    FROM (
        SELECT ctid,
               event_time - LAG(event_time) OVER (
                   PARTITION BY event_type, product_id, price, user_id, user_session
                   ORDER BY event_time
               ) AS gap
        FROM customers
    ) AS t
    WHERE gap <= INTERVAL '1 second'
);

VACUUM ANALYZE customers;   -- deleted rows stay on disk as dead rows (MVCC) until vacuumed
```

It gives the same result, but it is slower on about 1.2 M deletions, and the
deleted rows keep using disk space until `VACUUM` runs.

**Verification**

| Check | Expected |
|---|---|
| Command output | `SELECT 15337305` |
| Rows removed | 16 536 158 − 15 337 305 = **1 198 853** (≈ 7.2 %) |
| `SELECT COUNT(*) FROM (SELECT DISTINCT * FROM customers) d;` | equal to `COUNT(*)`: no exact duplicates left |
| Count of rows with `gap <= INTERVAL '1 second'` (query below) | `0` |

```sql
SELECT COUNT(*) FROM (
    SELECT event_time - LAG(event_time) OVER (
               PARTITION BY event_type, product_id, price, user_id, user_session
               ORDER BY event_time) AS gap
    FROM customers
) AS t
WHERE gap <= INTERVAL '1 second';
```

---

### Ex03: fusion

*To do.* Merge `items` into `customers` without losing information.

`items` has several rows for the same `product_id`, and each row can hold a
different part of the information:

| product_id | category_id | category_code | brand |
|---|---|---|---|
| 5826980 | 1487580005671109376 | NULL | masura |
| 5826980 | NULL | NULL | NULL |
| 5826980 | 1487580005671109376 | NULL | NULL |

A direct join would multiply each event by the number of matching `items` rows,
and keeping an arbitrary row could drop the brand. `items` must first be reduced
to one row per product that keeps every known value.

---

## Key SQL reference

| Statement | Purpose in this module |
|---|---|
| `UNION ALL` | Stack the rows of several queries with the same columns |
| `CREATE TABLE … AS SELECT` | Create and fill a table from a query |
| `LAG(…) OVER (PARTITION BY … ORDER BY …)` | Compare a row with the previous row of its group |
| `INTERVAL '1 second'` | Compare the difference between two timestamps |
| `ALTER TABLE … RENAME TO` | Give the rebuilt table its final name |
| `BEGIN … COMMIT` | Make a multi-step change all or nothing |
| `ctid` | Address a single row in a table with no primary key |
| `VACUUM` | Reclaim the space of deleted rows |
