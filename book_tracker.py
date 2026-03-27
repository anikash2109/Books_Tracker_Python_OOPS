class Book:

# Book Class

    def __init__(self, title, author_name, total_pages):
        self.title= title
        self.author_name = author_name
        self.total_pages = total_pages
        self.pages_read = 0 

# Add Pages

    def read_pages(self, number_of_pages):
        if self.pages_read+number_of_pages>self.total_pages:
            print("The book pages goes beyond the limit")
        else:
            self.pages_read+=number_of_pages
            print(f"You have current read {number_of_pages} pages")
            print(f" Total pages read: {self.pages_read}")


# Reading Progress


    def reading_progress(self):
        percent = (self.pages_read/self.total_pages)*100
        return f"You have currently read {self.pages_read} out of total: {self.total_pages} {round(percent,1)}% complete"


# Pages Check
    
    def pages_check(self):
        if self.pages_read==self.total_pages:
            print("Reading Completed")
        else:
            print("You are still reading the book")


# Book Summary

    def book_information(self):
        if self.pages_read==self.total_pages:
            status = "Completed"
        else:
            status = "Pending"
        return f"Title of Book: {self.title}, Author's Name: {self.author_name}, Total-Pages: {self.total_pages}, Pages Completed: {self.pages_read}, Status: {status}"



# Menu of Books

books = []

while True:
    print("\n1. Add Book")
    print("2. Read Pages")
    print("3. Show all books")
    print("4. Exit")


    choice = input("Pleasee Enter your choice......")



    if choice == "1":
        title = input("Enter Book title")
        author = input("Enter author name")
        total_pages = int(input("Enter total pages"))

        new_book = Book(title, author, total_pages)
        books.append(new_book)
        print("Books added successfully")


    elif choice == "3":
        if not books:
            print("No Books added yet")
        else:
            for x in books:
                x.book_info()

    elif choice == "2":
        if not books:
            print("No books availabel")
        else:
            for i,x in enumerate(books):
                print(i, "-", x.title)
            
            index = int(input("Select Book number"))
            pages = int(input("Enter number of peages read:"))
            books[index].read_pages(pages)


    elif choice == "4":
        print("Exiting Book Tracker. GoodBye")
        break 

    else:
        print("Invalid Choice, Please Try again ")
