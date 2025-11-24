## importación de modulos
from inventory import(
    Add_inventory,
    update_price,
    update_stock,
    eliminate_inventory,
    Search_invenntory)
from sales import(Add_sale,
                  sales_report_top)
## creación e iniciar inventario
inventory = [{
                "title":    "prueba 1",
                "author":   "author 1",
                "category": "category 2",
                "price":    150000,
                "stock":    150
                },{
                "title":    "prueba 2",
                "author":   "author 2",
                "category": "category 5",
                "price":    150000,
                "stock":    150
                },
                {
                "title":    "prueba 3",
                "author":   "author 3",
                "category": "category 4",
                "price":    150000,
                "stock":    150
                },
                {
                "title":    "prueba 4",
                "author":   "author 4",
                "category": "category 4",
                "price":    150000,
                "stock":    150
                },
                ]
## registro de ventas
sales    = []
#bandera de control del while
flag = True

while flag:
    ## Menu 
    print("""
            ------------------------------------------------------
                                 Welcome
                                MAIN MENU
            ------------------------------------------------------

                        Select an option from 1 to 9:
                        [1] - Add inventory  
                        [2] - Search inventory
                        [3] - Update inventory
                        [4] - Delete inventory
                        [5] - Add_sale 
                        [6] - Statistics
                        [7] - 
                        [8] - Exit
    """)
    ## captura de opción del menu
    menu = int(input("enter the menu option: "))
    match menu:
        case 1:
            try:
                ### Registro de inventario --
                title = input("Enter the book title: ").strip().lower()
                if title =="":
                    print ("the title is missing")
                    continue
                author = input("Enter the author: ").strip().lower()
                if author =="":
                    print("the author is missing")
                    continue
                category= input("Enter to category: ").strip().lower()
                if category=="":
                    print("the category is missing")
                    continue
                price =float(input("Enter to price: "))
                if not price and price < 0:
                    print("the price is missing")
                    continue
                stock = int(input("Enter stock: ")) 
                if stock and stock < 0:
                    print("the stock is missing") 
                    continue
                book=Add_inventory(inventory,title,author,category,price,stock)
                inventory.append(book)
                print("Successful book registration:",book)
            except ValueError as e:
                print("Error entering value: ", e )
        case 2:
            ##Busqueda de producto en el inventario
            try:
                if not inventory:
                    print("Empty inventory") 
                    continue
                title = input("Enter the book title: ").strip().lower()
                if title =="":
                    print ("the title is missing")
                    continue
                book= Search_invenntory(inventory,title)
                print(book)
            except ValueError as e:
                print("Error entering value: ", e)
        case 3:
            ## actualización del inventario
            try:   
                        
               if not inventory:
                print("Empty inventory") 
                continue
               title = input("Enter the book title: ").strip().lower()
               if title =="":
                    print ("the title is missing")
                    continue
               option=int(input("What would you like to update? [1] price [2] stock: "))
               if option ==1:
                   new_price =float(input("Enter to  new price: "))
                   if not price and price < 0:
                        print("the price is missing")
                        continue
                   book=update_price(inventory,title,new_price)
                   print(book)
               elif option ==2:
                   new_stock = int(input("Enter new stock: ")) 
                   if stock and stock < 0:
                    print("the stock is missing") 
                    continue
                   book=update_stock(inventory,title,new_stock)
                   print(book)
            except ValueError as e:
                print("Error entering value: ", e)
        case 4:
            ### Eliminación del producto
            try:
               title = input("Enter the book title: ").strip().lower()
               if title =="":
                    print ("the title is missing")
                    continue
               result =eliminate_inventory(inventory,title)
               if result is True:
                   print("book successfully deleted.")
               elif result is False:
                   print("book not found")

            except ValueError as e:
                print("Error entering value: ", e)
        case 5:
            ## ingresar ventas
            try:
                if not inventory:
                    print("Empty inventory") 
                    continue
                title = input("Enter the book title: ").strip().lower()
                if title =="":
                    print ("the title is missing")
                    continue
                index,book=Search_invenntory(inventory,title)
                quantity=int(input("Enter Enter the number of books to purchase: "))
                if quantity<0 or quantity is None:
                    print("invalid purchase quantity")
                    continue
                if book["stock"]<quantity:
                    print("There is not enough stock for sale.")
                    continue
                client_name=input("enter the client name: ")
                if client_name =="":
                    print("customer name empty")
                discount=int(input("Does the discount apply [1]Yes: [0]No: "))
                author = book["author"]
                sale =Add_sale(inventory,sales,title,author,quantity,client_name,discount)
                book["stock"]-=quantity
                inventory[index].update(book)
                sales.append(sale)
                print("Successful sale registration:",sale)
            except ValueError as e:
                print("Error entering value: ", e)
        case 6:
                ## reportes
                sales_report_top(sales)
        case 8:
            flag =False
        case _:
            break