stations= [
    {"name":"PC-01","status":"free"},
    {"name":"PC-02","status":"busy"},
    {"name":"PC-03","status":"free"}
]

free_count=0
busy_count=0
free_stations=[]
for station in stations:
    if station["status"].lower()=="free":
        free_count+=1
        free_stations.append(station["name"])
        

    if station["status"].lower()=="busy":
        busy_count+=1
               
search_name=input("Enter PC name:")
found = False

for station in stations:
    if station["name"] == search_name:
        print("status:",station["status"])
        found = True



for station in stations:
    if station ["name"] == search_name:
        print("Status:", station ["status"]) 

if not found:
    print("PC not found!!")



print("Free PCs:",free_count)
print("Busy PCs:", busy_count)
print("Available computers:",free_stations)