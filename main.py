import load

def get_from_db(db):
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
        start = float(input("min value: "))
        end = float(input("max value: "))
        results = db.revenue_tree.select_range(start, end)
    elif field=='rating':
        if db.rating_tree == None:
            print("This field needs to be indexed first")
            return
        start = float(input("min value: "))
        end = float(input("max value: "))
        results = db.rating_tree.select_range(start, end)
    elif field=='duration':
        if db.duration_tree == None:
            print("This field needs to be indexed first")
            return
        start = float(input("min value: "))
        end = float(input("max value: "))
        results = db.duration_tree.select_range(start, end)
    else:
        print("Not a valid field")
        return
    if results == []:
        print("No entries found")
        return
    for item in results:
        print(item)
    print(f"{len(results)} entries found")

def main():
    db = load.Database()
    while True:
        user_input = input("> ")
        if user_input=='get':
            get_from_db(db)
        elif user_input=='index':
            index = input("index? ")
            db.add_index(index)
        elif user_input=='exit':
            print("Bye.")
            break
        else:
            print("Unknown command")

if __name__ == '__main__':
    main()