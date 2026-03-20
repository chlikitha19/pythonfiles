# magic methods = Dunder emthods (double underscores) __init__ ,__str__,__eq__
#                they are automatically claled by many of python's bulit in oeprations.
#                they allow developers to define ro customize the behaviour of objects
class Book:
    def __init__(self,title,author,num_pages):
        self.title = title
        self.author= author
        self.num_pages = num_pages
        
    def __str__ (self):                #instead of returning a memory address we can  also customie this behaviour
        return f"'{self.title}' by {self.author}"
    
    def __eq__(self,other):                      #for  equal 
        return self.title == other.title and self.author == other.author  
    
    def __lt__(self,other):                      #for less than 
        return self.num_pages < other.num_pages
    
    def __gt__(self,other):                      #for greater than 
        return self.num_pages > other.num_pages
    
    def __add__(self,other):                     #for adding two books pagenumbers
        return self.num_pages + other.num_pages
    
    def __contains__(self,keyword):      #for searching any keyword that is present in that book
        return keyword in self.title or keyword in self.author
    
    def __getitem__(self,key):
        if key == "title":
            return self.title
        elif key =="author":
            return self.author
        elif key=="num_pages":
            return self.num_pages
        else:
            return "NOne"
    
book1 = Book("who will cry when you die","robin sharma",345)

book2 = Book("harry potter","j,k rowling",343)
book3 = Book("harry potter","j,k rowling",343)
print(book1)
print(book2)
print(book3 == book2)
print(book1<book2)
print(book1>book2)
print(book1+book2)
print("die" in book1)
print(book1["title"])
print(book2["num_pages"])