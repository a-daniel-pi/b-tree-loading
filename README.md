# b-tree-loading

Running the program is as simply as downloading the repository and running `python main.py` in the project direcctory.

Initializing the database is an O(n log n) process as putting all the entries in the hashtable requires calculating the hash and then putting it in the databse which will require around log n steps to put it at the end of the linked list.

Indexing a field is an O(n) as it requires sorting, which is an O(log n) operation and then requires bulk loading it which is an O(n) operation

Querying the databse is an O(log n) operation if you are querying a hashed field as it just has to find it and then search through a linked list. Querying an indexed field is an O(n) operation as it requires descending down the B Tree and then creating a list of all of them, which is an O(n) where n is the ammount of entries found.

The genre field is not searchable because it is the same across thousands of entries. Unless I were implementing an and operation on queries, it would not make sense. The release_date field is not searchable because it does not make sense as a hashed field and to make it an indexable field would require parsing the date which was not in scope for this assignment. 
