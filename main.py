import load, csv

def get_from_db(db):
    print("Searchable fields: name, company, director, quote", end='')
    if db.revenue_tree != None:
        print(", revenue", end='')
    if db.rating_tree != None:
        print(", rating", end='')
    if db.duration_tree != None:
        print(", duration", end='')
    print()
    field = input("field? ")
    if field=='name':
        name = input("name? ")
        results = db.name_table.get(name)
    elif field=='company':
        name = input("company? ")
        results = db.company_table.get(name)
    elif field=='director':
        name = input("director? ")
        results = db.director_table.get(name)
    elif field=='quote':
        name = input("quote? ")
        results = db.quote_table.get(name)
    elif field=='revenue':
        if db.revenue_tree == None:
            print("This field needs to be indexed first")
            return
        try:
            start = float(input("min value: "))
            end = float(input("max value: "))
        except ValueError:
            print("That is not a number")
            return []
        results = db.revenue_tree.select_range(start, end)
    elif field=='rating':
        if db.rating_tree == None:
            print("This field needs to be indexed first")
            return
        try:
            start = float(input("min value: "))
            end = float(input("max value: "))
        except ValueError:
            print("That is not a number")
            return []
        results = db.rating_tree.select_range(start, end)
    elif field=='duration':
        if db.duration_tree == None:
            print("This field needs to be indexed first")
            return
        try:
            start = float(input("min value: "))
            end = float(input("max value: "))
        except ValueError:
            print("That is not a number")
            return []
        results = db.duration_tree.select_range(start, end)
    else:
        print("Not a valid field")
        return []
    if results == []:
        print("No entries found")
        return []
    for item in results:
        print(item)
    print(f"{len(results)} entries found")
    return results
    
def export(selection):
    filename = input("filename: ")
    with open(filename, 'w') as file:
        writer = csv.writer(file)
        for item in selection:
            row = [
                item.movie_name,
                item.genre,
                item.release_date,
                item.director,
                f"${item.revenue}",
                item.rating,
                item.duration, 
                item.production_company,
                item.quote
            ]
            writer.writerow(row)

def main():
    db = load.Database()
    print("Movie Database Loader")
    print("get - Gets data from the databse")
    print("export - Exports the results of the latest query")
    print("index - Alows a numerical field to be searched")
    print("exit - Leaves the program")
    while True:
        user_input = input("> ")
        if user_input=='get':
            results = get_from_db(db)
        elif user_input=='index':
            print("Indexable fields: ", end='')
            if db.revenue_tree == None:
                print("revenue", end=', ')
            if db.rating_tree == None:
                print("rating", end=', ')
            if db.duration_tree == None:
                print("duration", end='')
            print()
            index = input("index? ")
            db.add_index(index)
        elif user_input=='exit':
            print("Bye.")
            break
        elif user_input=='export':
            export(results)
        else:
            print("Unknown command")

if __name__ == '__main__':
    main()