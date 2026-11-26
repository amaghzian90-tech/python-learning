stations=[
    {"name":"PC-01","status":"free"},
    {"name":"PC-02","status":"busy"},
]


def show_stations():
    print("\n---pc stations---")
    for pc in stations:
        print(f"{pc['name']}|{pc['status']}")



def add_station():
    name = input("new pc name:").strip().upper()

    if not name:
        print("name cannot be empty.")
        return

    for pc in stations:
        if pc["name"]==name:
            print("this pc already exists.")
            return
    
    
    
    
    
    stations.append({"name":name,"status":"Free"})
    print(f"{name} added successfully!")


def change_status():
    name = input("enter PC name:").strip().upper()

    for pc in stations:
        if pc ["name"]==name:
            if pc ["status"]=="Free":
                pc["status"]="Busy"

            else:
                pc["status"]="Free"

            print("status updeted!")
            return

    print("PC not found.")                



def main():
    while True:
        print("\n== cafe game manager ===")
        print("1)show pcs")
        print("2)add pc")
        print("3)change PC status")
        print("0)exit")

        choice = input("choose:").strip()

        if choice =="1":
            show_stations()

        elif choice == "2":
            add_station()

        elif choice == "3":
            change_status( )    

        elif choice == "0":
            print("goodbye!")
            break

        else:
            print("invalid option.")

main( )                            
    
    
             


        


              