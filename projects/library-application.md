# Library application

Course tutorials · Android Studio · Java · SQLite

**7 book queries**

## Which books are overdue and what fines are outstanding?

I integrated SQL into Android exercises to retrieve lending history, search titles and aggregate fines.

## Result

Screenshots document emulator interfaces and database operations. This was a classroom application.

## Moving from a screen to a query

I used Android Studio and a Java SQL command class to connect mobile exercises to SQLite. A student ID filters borrowing history. Searching by title returns matching call numbers. The checkout table links each borrower to a book and its due date.

## Handling an overdue item

An unreturned item is overdue only when its due date has passed. I combined those conditions for the overdue list, then grouped positive fines by student. A separate update command marks a book returned, allowing the next lookup to reflect its new status.

## Follow a book through checkout and return

The Android screens expose database operations through everyday library tasks. This walkthrough uses a fictional loan due on May 10 and a review date of May 12.

### Find a copy

**Title → call number**

A title search can return several books. A call number gives the user a way to choose the record they intend to inspect. A separate student lookup returns that borrower’s history.

> Keep the book identifier and borrower identifier distinct

### Check overdue status

**2 days past due**

On May 12 an outstanding loan due May 10 belongs in the overdue list. A book due May 12 itself stays off that list under a strict earlier-than comparison.

> Due date before review date AND return date empty

### Record a return

**Update the loan**

Recording the return removes this loan from the outstanding list on the next query. Keeping the checkout record intact lets the borrower still see it in their history.

> Write the return date, then rerun the overdue lookup

### Review fines

**One total per borrower**

A student can have multiple fines. Filtering for positive amounts before summing by student avoids including zero-value records. A return date alone cannot establish that a fine was paid.

> Positive fines → group by student → sum amounts

## Next check

A useful acceptance test is to return one of two overdue books. The active list should drop by one while the borrowing history retains both transactions.

## Evidence and scope

Android Studio and SQLite tutorial screenshots and Java command excerpts. Dates below are illustrative.

[All projects](../README.md)
