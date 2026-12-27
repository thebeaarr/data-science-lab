-- Remove exact duplicates AND "ghost" events sent again within 1 second.
-- A row is a duplicate if an identical event (same type, product, price,
-- user, session) happened 0 or 1 second before it.

BEGIN;   -- all or nothing: if anything fails, "customers" stays untouched

DROP TABLE IF EXISTS customers_dedup;

CREATE TABLE customers_dedup AS
SELECT event_time, event_type, product_id, price, user_id, user_session
FROM (
    SELECT *,
        -- time of the previous IDENTICAL event (same group), or NULL if none
        LAG(event_time) OVER (
            PARTITION BY event_type, product_id, price, user_id, user_session
            ORDER BY event_time
        ) AS prev_time
    FROM customers
) AS t
WHERE prev_time IS NULL                              -- first event of its group: keep
    OR event_time - prev_time > INTERVAL '1 second';  -- more than 1 s later: real event, keep
                                                    -- (gap of 0 s or 1 s = duplicate: dropped)

DROP TABLE customers;                                -- remove the old table
ALTER TABLE customers_dedup RENAME TO customers;     -- the clean one takes its name

COMMIT;
