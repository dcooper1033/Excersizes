from pathlib import Path

path = Path("guest_book.txt")
name = input("Enter a name: \n")
while True:
    newname = input("\nEnter a name: \n")
    name = name + '\n' + newname
    
    path.write_text(name)
   



    