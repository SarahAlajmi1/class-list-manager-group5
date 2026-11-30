# Class List Manager - Group 5
# MIS 211 Bonus Assignment (GitHub Teamwork)
 
names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]
 
 
# ===== Each student adds her function BELOW this line =====
# Written by: Sarah Alajmi (task 1)
def count_names(names):
    count = 0                     
    for name in names:              
        count = count + 1
    return count 

# Written by: Atheer Sultan  (task 2)
 def search_name(names, name):
    for n in names:                 # loop: check every name in the list
        if n == name:               # if: the name was found
            return True
    return False
 
# written by : Aljawharah bin yaeesh (task 3)
  def sort_names(names):
     return sorted(names,key=str.lower)

# Written by: Rahaf (task 6)
def to_upper(names):
    result = []
    for name in names:
        result.append(name.upper())
    return result
 
def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
     # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))

    print("Number of names:", count_names(names))
    print("Is Reem in the list?", search_name(names, "Reem"))
    print("sorted names:",sort_names(names))
    print("Uppercase names:", to_upper(names))
 
main()
