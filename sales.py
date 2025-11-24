from datetime import date
import csv 
## generar el Id de las ventas
def get_new_id(sales):
        if len(sales) == 0:
            return 1
        last_id = int(sales[-1]["ID"])
        return last_id + 1
## agregando el registro de la venta
def Add_sale(inventory,sales,title,author,quantity,client_name,discount):
    purchase_date=date.today()
    id = get_new_id(sales)
    discount = True if discount ==1 else False
    if discount:
         discount=10
    else:
         discount=0
    total_value = sum(book["price"] * quantity for book in inventory)
    total_pay =total_value-((total_value*discount)/100)     
    sale={
         "ID":id,
         "purchase_date":purchase_date,
         "client_name":client_name,
         "title":title,
         "author":author,
         "quantity":quantity,
         "discount":discount,
         "total_value":total_value,
         "total_pay":total_pay
    }
   
    return sale
## reporte top
def sales_report_top(sales):
     """reporte de ventas"""
     ## top ventas
     tops = []

     titles = [sale["title"] for sale in sales]
     cont ={}
     for title in titles:
            cont[title] = cont.get(title,0)+1
     top = sorted(cont.items(), key=lambda x:x[1], reverse=True)
     for t in top:
            print(f"{t} \n")
                     
    ## reportes de ventas por autor
def sales_report_author():
     sale_author=[]
     for sale in sales:
        for author in sale_author:
            if sale["author"]==author["author"]:
                 author["quantity"].update((sale["quantity"]+author["quantity"]))
                 author["total_pay"].update((sale["total_pay"]+author["total_pay"]))
     
     return print(sale_author)