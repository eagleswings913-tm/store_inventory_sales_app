
from pathlib import Path
import win32print
import win32ui
import barcode
from openpyxl import load_workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Alignment, Font
from barcode.writer import ImageWriter
from PIL import Image, ImageWin, ImageDraw, ImageFont
from utilities.printer_ready import check_brother_status

font_style = Font(name="Aptos SemiBold", size=14)

# PRINTER_NAME = "Brother PT-D410"
current_directory = Path(__file__).resolve().parent
excel_path = current_directory.parent / "data" /"barcodes.xlsx"
temp_image_path = str(current_directory.parent / "images" /"temp_barcode")
barcode_words_path = str(current_directory.parent/"images"/"barcode_with_words.png")

def generate_barcode_image(data: str) -> tuple[str,str]:
    barcode_format = barcode.get_barcode_class('code128')
    my_barcode = barcode_format(data, writer=ImageWriter())
    options = {
        'module_height': 3.25,  # Increase or decrease this value to change the height
        'module_width': 0.15,
        'font_size':5,
        'text_distance': 2.0,  # Distance between barcode and text underneath
    }
    temp_filename = my_barcode.save(temp_image_path, options=options)
    img1 = Image.open(temp_filename)
    width, height = img1.size
    extra_padding = 200
    new_width = width + extra_padding
    new_img = Image.new("RGB", (new_width, height), (255, 255, 255))
    new_img.paste(img1, (0,0))
    draw = ImageDraw.Draw(new_img)
    custom_text = f"Silk City  Ivory\n3/2 perle cotton"
    font = ImageFont.load_default(size=20)
    x_position = 320
    y_position = 10
    draw.text((x_position, y_position), custom_text, fill="black", font=font)
    new_img.save(barcode_words_path)
    excel_image_path = str(current_directory.parent / "images" /"temp_barcode.png")
    return excel_image_path, barcode_words_path

def print_barcode_windows(image_path, printer_name, scale_height, scale_width):
    img = Image.open(image_path).convert("L")  # Convert to grayscale/monochrome
    width = int(img.size[0] * (scale_width / 100))
    height = int(img.size[1] * (scale_height / 100))
    hprinter = win32print.OpenPrinter(printer_name)
    try:
        hdc = win32ui.CreateDC()
        hdc.CreatePrinterDC(printer_name)

        hdc.StartDoc("Barcode Print Job")
        hdc.StartPage()

        dib = ImageWin.Dib(img)
        dib.draw(hdc.GetHandleOutput(), (0, 0, width, height))

        hdc.EndPage()
        hdc.EndDoc()
    finally:
        win32print.ClosePrinter(hprinter)

def get_first_empty_row(sheet):
    for row_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
        if all(cell is None for cell in row):
            return row_idx
    return sheet.max_row + 1

def write_values_excel(img1,category1, brand_name1,yarn_color1,yarn_size1,yarn_type1,fiber_type1,product_name1,item_number1):
    wb = load_workbook(filename=excel_path)
    if category1 == 'yarn':
        sheet = wb["yarn"]
        sheet.column_dimensions["A"].width = 46.43
        sheet.column_dimensions["B"].width = 26
        sheet.column_dimensions["C"].width = 26
        sheet.column_dimensions["D"].width = 15
        sheet.column_dimensions["E"].width = 26
        sheet.column_dimensions["F"].width = 26
        first_empty_row = get_first_empty_row(sheet)
        print(first_empty_row)
        sheet.column_dimensions["A"].width = (img1.width / 7) + 2
        sheet.row_dimensions[first_empty_row].height = (img1.height * 0.75) + 5
        barcode_cell = "A" + str(first_empty_row)
        img1.anchor = barcode_cell
        sheet.append({"B": brand_name1, "C": yarn_color1, "D": yarn_size1, "E": yarn_type1, "F": fiber_type1})
        range_address = f"A1:F{str(first_empty_row)}"
        for row in sheet[range_address]:
            for cell in row:
                cell.alignment = Alignment(horizontal='center', vertical='center',wrap_text=True)
                cell.font = font_style
        sheet.add_image(img1)
    else:
        sheet = wb["products"]
        sheet.column_dimensions["A"].width = 46.43
        sheet.column_dimensions["B"].width = 30
        sheet.column_dimensions["C"].width = 30
        sheet.column_dimensions["D"].width = 30
        sheet.column_dimensions["E"].width = 30
        first_empty_row = get_first_empty_row(sheet)
        print(first_empty_row)
        sheet.column_dimensions["A"].width = (img1.width / 7) + 2
        sheet.row_dimensions[first_empty_row].height = (img1.height * 0.75) + 5
        barcode_cell = "A" + str(first_empty_row)
        img1.anchor = barcode_cell
        sheet.append({"B": brand_name1, "C": product_name1, "D": item_number1, "E": category1})
        range_address = f"A1:E{str(first_empty_row)}"
        for row in sheet[range_address]:
            for cell in row:
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.font = font_style
        sheet.add_image(img1)
    wb.save(excel_path)
    wb.close()

if __name__ == "__main__":
    barcode_data = "004002001dc74"
    brand_name = "Silk City"
    yarn_color = "Ivory"
    yarn_size = "3/2"
    yarn_type = "perle"
    fiber_type = "cotton"

    action = "add"

    file_name = generate_barcode_image(barcode_data)
    img = XLImage("../images/temp_barcode.png")


    if action == "add":
        print("write to excel")
        write_values_excel(img,brand_name,yarn_color,yarn_size,yarn_type,fiber_type)
    elif action == "print":
        while True:
            printer_status = check_brother_status()
            if printer_status == "online":
                print(f"Print labels!")
                break
            elif printer_status == "offline":
                input(f"Please turn the printer on!\nThen press enter to continue...")
            else:
                print("There was an error.\nLabels will be marked to print later.")
                # save inventory with print later flag set
                break

        # print label
        PRINTER_NAME = "Brother PT-D410"
        print_barcode_windows(file_name, PRINTER_NAME, scale_height=100, scale_width=100)
    else:
        print("There was an error.")