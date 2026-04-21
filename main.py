from auth import register, login
from data import load_data, save_data
from results import add_result, view_result




def dashboard():
    print("1. Add Result")
    print("2. View Result")
    print("3. logout")

def main():
    data = load_data()
    users = data["users"]
    results = data["results"]

users = {}

while True:
    print("\n***** STUDENT MANAGER *****")
    print("1. Register")
    print("2. login")
    print("3. Exit")

    choice = input("choose:"  )
    if choice == "1":
        user = register(users)

    elif choice == "2":
        login(users)
    
        if users:
            while True:
                dashboard()
                option =input("select: ")
                if option == "1":
                    results = add_result(results, user)

                elif option == "2":
                    view_result(results, user)

                elif option == "3":
                    print("Logging out.")
                    break
                else:
                    print("invalid option")

    elif choice == "3":
        save_data({"users": users, "results": results})
        print("Data saved. thank you")
        break
    else:
        print("invalid choice")

if __name__ == "__main__":
    main()