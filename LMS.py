class Library:
    def __init__(self,Books):
        self.__Books = Books
        self.__issue = {}
    
    def Book_List(self):
        if not self.__Books:
            print("No Books Available!")
            return

        print("\nAvailable Books:")
        for book in self.__Books:
            print("-", book)

    def Borrow(self):
        issue = input("Book Name: ").strip()

        for book in self.__Books :
            if book.casefold() == issue.casefold():
                print("Available..!")
                name = input("Student Name: ").strip()
                student_id = input("Student ID: ").strip()

                if not name or not student_id:
                    print("Student details cannot be empty!")
                    return

                for detail in self.__issue.values():
                    if detail["id"] == student_id:
                        if detail["name"].casefold() != name.casefold():
                            print("Student ID belongs to another student!")
                            return
                
                self.__issue[book] = {
                    "name": name,
                    "id": student_id
                }

                self.__Books.remove(book)
                print("Book Issued Successfully..!")
                return
            
        print("Currently Not Available...!!!")

    def Return(self):
        Return = input("Book Name: ").strip()

        for book in self.__issue :
            if book.casefold() == Return.casefold():

                student_id = input("Student ID: ").strip()
                if self.__issue[book]["id"] != student_id:
                    print("Student ID does not match!")
                    return

                self.__Books.append(book)
                del self.__issue[book]

                print("Book Returned Successfully..!")
                return
            
        print("This Book was not Issued!")

    def Issued_Book(self):
        if not self.__issue:
            print("No Books Issued!")
            return
        
        print("\nIssued Books:-")

        for book,detail in self.__issue.items():
            print(f"Book Name: {book}")
            print(f"Student Name: {detail['name']}")
            print(f"Student ID: {detail['id']}")
            print("-" * 30)

    def Add_Book(self):
        Add = input("Book Name: ").strip()

        if not Add:
            print("Book Name Cannot Be Empty!")
            return

        for book in self.__Books + list(self.__issue):
            if book.casefold() == Add.casefold():
                print("Book Already Exists!")
                return

        self.__Books.append(Add)
        print("Book Added Successfully...!!")

    def Search_Book(self):
        name = input("Book Name: ").strip()

        for book in self.__Books:
            if book.casefold() == name.casefold():
                print(f"{book} is Available!")
                return
            
        for book in self.__issue:
            if book.casefold() == name.casefold():
                print(f"{book} is Already Issued!")
                return
            
        print("Book Not Found!")

    def Remove_Book(self):
        name = input("Book Name: ").strip()

        for Book in self.__Books:
            if Book.casefold() == name.casefold():
                self.__Books.remove(Book)
                print(f"{Book} is Removed Successfully!")
                return
            
        for Book in self.__issue:
            if Book.casefold() == name.casefold():
                print("Cannot Remove an Issued Book!")
                return
            
        print("Book is not Found!")

    def Total_Books(self):
        available = len(self.__Books)
        issued = len(self.__issue)
        total = available + issued 

        print(f"Available Books: {available}")
        print(f"Issued Books: {issued}")
        print(f"Total Books: {total}")

    def Student_Search(self):
        student_id = input("Enter Student ID: ").strip()

        borrowed=[]

        for book,detail in self.__issue.items():
            if detail["id"] == student_id:

                if not borrowed:
                    print(f"Student Name: {detail['name']}")
                    print(f"Student ID: {detail['id']}")

                borrowed.append(book)

        if not borrowed:    
            print("No books currently issued to this ID.")
            return

        print("Borrowed Books:")

        for book in borrowed:
            print(f"- {book}")
                
        print(f"Total Borrowed Books: {len(borrowed)}")
    

class Student():
    def __init__(self,lib):
        self.lib= lib

    def run(self):
        print("Welcome to Library")

        while True:
            print("\n1.Books List")
            print("2.Borrow Book")
            print("3.Return Book")
            print("4.Issued Books List")
            print("5.Add Book")
            print("6.Search Book")
            print("7.Remove Book")
            print("8.Total Book")
            print("9.Student Search")
            print("10.Exit")
            n = input("Enter your choice: ")

            if n=="1":
                self.lib.Book_List()
            elif n=="2":
                self.lib.Borrow()
            elif n=="3":
                self.lib.Return()
            elif n=="4":
                self.lib.Issued_Book()
            elif n=="5":
                self.lib.Add_Book()
            elif n=="6":
                self.lib.Search_Book()
            elif n=="7":
                self.lib.Remove_Book()
            elif n=="8":
                self.lib.Total_Books()
            elif n=="9":
                self.lib.Student_Search()
            elif n=="10":
                print("Thank you for visiting...@!")
                break
            else:
                print("Invalid...!!!")

if __name__ == "__main__":
    lib = Library(Books = ["Advanced Python","C language","C++","Core Java"])
    std = Student(lib)
    std.run()