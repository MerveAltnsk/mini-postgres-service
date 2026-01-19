## Performance Experiment

I analyzed query performance on a PostgreSQL table with 5,000 records.
Before indexing, the query resulted in a sequential scan.
After adding a B-tree index on the email column, PostgreSQL switched to an index scan,
significantly reducing query execution time.

This experiment helped me understand how indexing impacts query planning and performance.



## Transaction Experiment

I implemented a transaction test to observe atomicity behavior.
When an error occurred during multiple insert operations,
the transaction was rolled back, and no partial data was persisted.

This helped me understand how PostgreSQL ensures data consistency
through transactional guarantees.
