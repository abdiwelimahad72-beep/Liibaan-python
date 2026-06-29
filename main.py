def main():
    students=["abdiweli","ali","noor","deeqo"]
    itemToReplace=input("enter the item to replace:")
    
    try:
        item_index=students.index(itemToReplace)
        new_item=input("enter the new item")
        students[item_index]=new_item
        print(students)
    except ValueError:
        print("the item is not in the list!")
main()
    
