
from models.product import Product
from utilities.barcode_methods import generate_barcode_image, write_values_excel
from openpyxl.drawing.image import Image as XLImage
from views.add_product_view import AddProductView
from views.inventory_view import InventoryView
from views.product_views import information_message_box

# window_types = {"add": [AddProductView, process_add_product],
#                      "view": [ViewProduct, process_view_product], }
secondary_window: AddProductView | InventoryView

def open_window(window_function :str):
    pass
    # target = window_types.get(window_function)
    # action_view = target[0]
    # action_process = target[1]
    # secondary_window = action_view()
    # secondary_window.form_submitted.connect(action_process)
    # secondary_window.request_close.connect(close_window)
    # secondary_window.show()

def close_window():
    global secondary_window
    if secondary_window is not None:
        secondary_window.close()

def add_product():
    # self.open_window("add")
    global secondary_window
    secondary_window = AddProductView()
    secondary_window.form_submitted.connect(process_add_product)
    secondary_window.request_close.connect(close_window)
    secondary_window.show()

def update_product():
    print("Update product...")

def view_product(self):
    self.open_window("view")

def delete_product():
    print("Delete product...")

def add_inventory():
    # self.open_window("add")
    global secondary_window
    secondary_window = InventoryView()
    secondary_window.form_submitted.connect(process_add_inventory)
    secondary_window.request_close.connect(close_window)
    secondary_window.show()

def edit_inventory():
    print("Edit inventory...")

def view_inventory():
    print("View inventory...")

def delete_inventory():
    print("Delete inventory...")

def add_sale():
    print("Add sale...")

def edit_sale():
    print("Edit sale...")

def view_sale():
    print("View sale...")

def delete_sale():
    print("Delete sale...")

def reports():
    print("View Reports")

def get_product(unique_id):
    product = Product.find_product(unique_id)
    if product is not None:
        return product
    else:
        print("Product not found")
        return None

def process_add_product(data):
    global secondary_window
    # check if product already exists in the database table
    Product.init_db()
    result = Product.search_product(data["barcode"])
    if len(result) == 0:
        # if not, create object from class Product and save to database
        new_product = Product(data)
        new_product.save()
        # save to barcode reference excel workbook
        excel_barcode, print_barcode  = generate_barcode_image(new_product.barcode)
        img = XLImage(excel_barcode)
        write_values_excel(img, data['category'], data['brand_name'], data['color'], data['yarn_size'], data['type'], data['fiber_type'],data['product_name'],data['item_num'])
        secondary_window.continue_add(True)
    else:
        # else show message and return to product form window
        duplicate_product = result[0][1]
        message_type = "Error"
        message_title = f"Product '{duplicate_product}' with barcode {data["barcode"]} already exists"
        information_message_box(message_type, message_title)
        secondary_window.continue_add(False)

def process_add_inventory(data):
    print(f"Add inventory...   {data}")
    secondary_window.continue_add(True)

def process_view_product():
    print("View Product...")