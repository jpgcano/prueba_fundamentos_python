##  agregando producto al inventario
def Add_inventory(inventory,title,author,category,price,stock):
    """Registro de inventario"""
    book = {
                "title":    title,
                "author":   author,
                "category": category,
                "price":    price,
                "stock":    stock
                }
    return book
## busqueda de producto en el inventario
def Search_invenntory(inventory,title):
    """busqueda de producto en el inventario"""
    for index,book in enumerate(inventory):
        if book["title"] == title:
            return index ,book
## actualizar producto
def update_price(inventory,title,new_price):
    """Actualiza precio del producto """
    for book in inventory:
        if book["title"]==title:
            book["price"] = new_price
            return book
    return None
def update_stock(inventory,title,new_stock):
    """Actualiza el stock del producto"""
    for book in inventory:
        if book["title"]==title:
            book["stock"] = new_stock
            return book
    return None
## eliminar producto del inventario
def eliminate_inventory(inventory,title):
    """Se elimina producto del inventaio"""
    for index, book in enumerate(inventory):
        if book["title"] == title:
            del inventory[index]
        return True
    return False 
