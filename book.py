class publisher:
def __init__(self,pub_name):
    self.pub_name=pub_name
class book(publisher):
        def __init__(self,pub_name,title,author):
               super().__init__(pub_name)
               self.title=title
               self.author=author
class python(book):
def __init__(self,pub_name,title,author,price,pages):
       super().__init__(pub_name,title,author)
       self.price=price
       self.pages=pages
def display(self):
         print("publisher name:",self.pub_name)
         print("title:",self.title)
         print("author:",self.author)
         print("price:",self.price)
         print("pages:",self.pages)
b1=python("Pearsons","Python easy learning","Nissey Maria",899,400)
b1.display()
