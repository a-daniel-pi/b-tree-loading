import load

def main():
    db = load.Database()
    while True:
        user_input = input("> ")
        if user_input=='get':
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
            else:
                print("Not a valid field")
                continue
            if results == []:
                print("No entries found")
                continue
            for item in results:
                print(item)
            print(f"{len(results)} entries found")
        if user_input=='exit':
            print("Bye.")
            break

if __name__ == '__main__':
    main()