# This file handles actually loading the data into memory

import csv, hashtable, sorting, btree

class DataItem:
    def __init__(self, line):
        self.movie_name = line[0]
        self.genre = line[1]
        self.release_date = line[2]
        self.director = line[3]
        self.revenue = float(line[4][1:])
        self.rating = float(line[5])
        self.duration = int(line[6])
        self.production_company = line[7]
        self.quote = line[8]
        
    def __repr__(self):
        return self.movie_name
    
    def __str__(self):
        return f"{self.movie_name}\n\
    Genre: {self.genre}\n\
    Release Date: {self.release_date}\n\
    Director: {self.director}\n\
    Revenue: ${self.revenue}\n\
    Rating: {self.rating}\n\
    Duration: {self.duration} minutes\n\
    Production Company: {self.production_company}\n\
    Quote: {self.quote}"
    
def get_records():
    items = []
    with open('MOCK_DATA.csv') as file:
        next(file) # Remove legend
        reader = csv.reader(file)
        for line in reader:
            items.append(DataItem(line))
    
    return items

class Database:
    records = get_records()

    def __init__(self):
        self.name_table = hashtable.HashTable(15000)
        self.director_table = hashtable.HashTable(10000)
        self.company_table = hashtable.HashTable(10000)
        self.quote_table = hashtable.HashTable(15000)
        self.revenue_tree = None
        self.rating_tree = None
        self.duration_tree = None
        for item in self.records:
            self.name_table.add(item, item.movie_name)
            self.director_table.add(item, item.director)
            self.company_table.add(item, item.production_company)
            self.quote_table.add(item, item.quote)
        self.indexed = []
        
    def add_index(self, field):
        records = self.records.copy()
        if field == 'revenue':
            if self.revenue_tree != None:
                print("Already indexed")
                return
            self.revenue_tree = btree.BTree(100)
            sorting.heapSort(records, lambda a, b: a.revenue - b.revenue)
            for i in range(len(records)):
                records[i] = (records[i].revenue, records[i])
            self.revenue_tree.bulk_add(records)
        elif field == 'duration':
            if self.duration_tree != None:
                print("Already indexed")
                return
            self.duration_tree = btree.BTree(100)
            sorting.heapSort(records, lambda a, b: a.duration - b.duration)
            for i in range(len(records)):
                records[i] = (records[i].duration, records[i])
            self.duration_tree.bulk_add(records)
        elif field == 'rating':
            if self.rating_tree != None:
                print("Already indexed")
                return
            self.rating_tree = btree.BTree(100)
            sorting.heapSort(records, lambda a, b: a.rating - b.rating)
            for i in range(len(records)):
                records[i] = (records[i].rating, records[i])
            self.rating_tree.bulk_add(records)
        else:
            print("Not an indexable field")