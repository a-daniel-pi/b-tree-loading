# This file handles actually loading the data into memory

import csv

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
    
def get_records():
    items = []
    with open('MOCK_DATA.csv') as file:
        next(file) # Remove legend
        reader = csv.reader(file)
        for line in reader:
            items.append(DataItem(line))
    
    return items

print(len(get_records()))