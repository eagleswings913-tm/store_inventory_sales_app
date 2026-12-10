from PySide6.QtCore import Signal, QTimer, Qt, QDate, QEvent
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QInputDialog, QMessageBox, \
    QLineEdit, QPushButton, QFormLayout, QMainWindow, QHBoxLayout, QDateEdit, QSizePolicy

from utilities.window_functions import set_title_bar_color,center_on_cursor_screen

class InventoryView(QMainWindow):
    form_submitted = Signal(dict)
    request_close = Signal()
    def __init__(self):
        super().__init__()
        set_title_bar_color(self, 0xDC9570)  # 7095DC
        center_on_cursor_screen(self)
        self.is_validating = False
        self.cone_counter = 0
        self.add_cones = False
        self.same_invoice = False
        self.inventory_fields = ['invoice_date', 'invoice_id', 'supplier', 'barcode', 'product_description', 'quantity', 'wholesale_price', 'retail_price', 'dye_lot', 'cone_number', 'weight_of_cone', 'tare']
        # self.reset = False
        # self.reload = False
        # self.PRODUCT_REQUIRED_FIELDS = ['category','barcode','item_num','brand_name','product_name','discount','taxable']
        # self.YARN_EACH_REQUIRED_FIELDS = ['category','brand_name','sold_by','discount','taxable','yarn_size','fiber_type','color_num','color','unit','weight_per_unit']
        # self.YARN_WEIGHT_REQUIRED_FIELDS = ['category','brand_name','sold_by','discount','taxable','yarn_size','fiber_type','color_num','color']
        self.init_ui()

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(40,20,40,20)
        self.form_layout = QFormLayout()
        self.form_layout.setContentsMargins(0,20,0,20)

            # message label
        self.message = QLineEdit()
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.message.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        self.message.setStyleSheet("color: #dc70b9; background-color: #b6caef")
        self.message.setObjectName("message")
        self.message.setText("Message Goes Here")
        self.message.setReadOnly(True)
        self.form_layout.addRow(self.message)
        self.form_layout.setRowVisible(self.message, False)

        # Date
        self.invoice_date_label = QLabel("<b>Invoice Date</b>")
        self.invoice_date = QDateEdit()
        self.invoice_date.setDate(QDate.currentDate())
        self.invoice_date.setCalendarPopup(True)
        self.invoice_date.setDisplayFormat("MM-dd-yyyy")
        self.invoice_date.setObjectName("invoice_date")
        self.form_layout.addRow(self.invoice_date_label, self.invoice_date)
        # self.invoice_date.installEventFilter(self)

        # Invoice ID
        self.invoice_id_label = QLabel("<b>Invoice ID</b>")
        self.invoice_id = QLineEdit()
        self.invoice_id.setObjectName("invoice_id")
        self.form_layout.addRow(self.invoice_id_label, self.invoice_id)
        self.invoice_id.installEventFilter(self)
        self.invoice_id.returnPressed.connect(lambda w=self.invoice_id: self.on_change(w.text(), "invoice_id"))

        # Supplier
        self.supplier_label = QLabel("<b>Supplier</b>")
        self.supplier = QLineEdit()
        self.supplier.setObjectName("supplier")
        self.form_layout.addRow(self.supplier_label, self.supplier)
        self.supplier.installEventFilter(self)
        self.supplier.editingFinished.connect(lambda w=self.supplier: self.on_change(w.text(), "supplier"))

        # Barcode
        self.barcode_label = QLabel("<b>Barcode</b>")
        self.barcode = QLineEdit()
        self.barcode.setObjectName("barcode")
        self.form_layout.addRow(self.barcode_label, self.barcode)
        self.barcode.installEventFilter(self)
        self.barcode.editingFinished.connect(lambda w=self.barcode: self.on_change(w.text(),"barcode"))

        # Product Description
        self.product_description_label = QLabel("<b>Product Description</b>")
        self.product_description = QLineEdit()
        self.product_description.setObjectName("product_description")
        self.product_description.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        self.form_layout.addRow(self.product_description_label, self.product_description)
        self.form_layout.setRowVisible(self.product_description, False)
        self.product_description.installEventFilter(self)
        self.product_description.editingFinished.connect(lambda w=self.product_description: self.on_change(w.text(), "product_description"))

        # Quantity
        self.quantity_label = QLabel("<b>Quantity</b>")
        self.quantity = QLineEdit()
        self.quantity.setObjectName("quantity")
        self.form_layout.addRow(self.quantity_label, self.quantity)
        self.form_layout.setRowVisible(self.quantity, False)
        self.quantity.installEventFilter(self)
        self.quantity.editingFinished.connect(lambda w=self.quantity: self.on_change(w.text(), "quantity"))

        # Wholesale Price
        self.wholesale_price_label = QLabel("<b>Wholesale Price</b>")
        self.wholesale_price = QLineEdit()
        self.wholesale_price.setObjectName("wholesale_price")
        self.form_layout.addRow(self.wholesale_price_label, self.wholesale_price)
        self.form_layout.setRowVisible(self.wholesale_price, False)
        self.wholesale_price.installEventFilter(self)
        self.wholesale_price.editingFinished.connect(lambda w=self.wholesale_price: self.on_change(w.text(), "wholesale_price"))

        # Retail Price
        self.retail_price_label = QLabel("<b>Retail Price</b>")
        self.retail_price = QLineEdit()
        self.retail_price.setObjectName("retail_price")
        self.form_layout.addRow(self.retail_price_label, self.retail_price)
        self.form_layout.setRowVisible(self.retail_price, False)
        self.retail_price.installEventFilter(self)
        self.retail_price.editingFinished.connect(lambda w=self.retail_price: self.on_change(w.text(), "retail_price"))

        #  Dye Lot
        self.dye_lot_label = QLabel("<b>Dye Lot</b>")
        self.dye_lot = QLineEdit()
        self.dye_lot.setObjectName("dye_lot")
        self.form_layout.addRow(self.dye_lot_label, self.dye_lot)
        self.form_layout.setRowVisible(self.dye_lot, False)
        self.dye_lot.installEventFilter(self)
        self.dye_lot.editingFinished.connect(lambda w=self.dye_lot: self.on_change(w.text(), "dye_lot"))

        # Cone Number
        self.cone_number_label = QLabel("<b>Cone Number</b>")
        self.cone_number = QLineEdit()
        self.cone_number.setObjectName("cone_number")
        self.form_layout.addRow(self.cone_number_label, self.cone_number)
        self.cone_number.installEventFilter(self)
        self.cone_number.editingFinished.connect(lambda w=self.cone_number: self.on_change(w.text(), "cone_number"))
        self.form_layout.setRowVisible(self.cone_number, False)

        # Weight of Cone
        self.weight_cone_label = QLabel("<b>Weight of Cone</b>")
        self.weight_cone_unit = QLineEdit()
        self.weight_cone_unit.setObjectName("weight_cone_unit")
        self.form_layout.addRow(self.weight_cone_label, self.weight_cone_unit)
        self.form_layout.setRowVisible(self.weight_cone_unit, False)
        self.weight_cone_unit.installEventFilter(self)
        self.weight_cone_unit.editingFinished.connect(lambda w=self.weight_cone_unit: self.on_change(w.text(), "weight_cone_unit"))

        # Tare
        self.tare_label = QLabel("<b>Tare</b>")
        self.tare = QLineEdit()
        self.tare.setObjectName("tare")
        self.form_layout.addRow(self.tare_label, self.tare)
        self.form_layout.setRowVisible(self.tare, False)
        self.tare.installEventFilter(self)
        self.tare.editingFinished.connect(lambda w=self.tare: self.on_change(w.text(), "tare"))

        # Barcode By Weight
        self.barcode_by_weight_label = QLabel("<b>Barcode By Weight</b>")
        self.barcode_by_weight = QLineEdit()
        self.barcode_by_weight.setObjectName("barcode_by_weight")
        self.barcode_by_weight.setReadOnly(True)
        self.form_layout.addRow(self.barcode_by_weight_label, self.barcode_by_weight)
        self.form_layout.setRowVisible(self.barcode_by_weight, False)

        self.main_layout.addLayout(self.form_layout)
        self.main_layout.addStretch()

        # End of Form Layout

        # Begin Button Layout

        button_layout = QHBoxLayout()
        self.submit_button = QPushButton("Submit")
        self.submit_button.setObjectName("submit_button")
        self.submit_button.clicked.connect(self.handle_submit)
        self.reset_button = QPushButton("Reset")
        self.reset_button.setObjectName("reset_button")
        self.reset_button.clicked.connect(self.handle_reset)
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.setObjectName("cancel_button")
        self.cancel_button.clicked.connect(self.handle_cancel)

        button_layout.addWidget(self.submit_button)
        button_layout.addWidget(self.reset_button)
        button_layout.addWidget(self.cancel_button)

        self.main_layout.addLayout(button_layout)

        # End Button Layout

        self.setWindowTitle("Inventory")
        # self.resize(300, 200)

    def question_box(self,question_label):
        reply = QMessageBox.question(self, "Question Box", question_label,QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            return True
        else:
            return False

    def warning_box(self,message_text):
        QMessageBox.warning(self, "Warning",
                            message_text)

    def information_box(self,title, message_text):
        QMessageBox.information(self, title, message_text)

    def eventFilter(self, obj, event) -> bool:
        if (event.type() == QEvent.Type.FocusOut) and isinstance(obj, QLineEdit) and not self.is_validating:
            focus_widget = self.focusWidget()
            # print(f"focus_widget: {focus_widget}")
            # print(f"focus_widget name: {focus_widget.objectName()}")
            if focus_widget and focus_widget.objectName() in ('reset_button', 'cancel_button', 'submit_button'):
                return super().eventFilter(obj, event)
            widget_name = obj.objectName()
            widget_text = obj.text()
            if not self.on_change(widget_text, widget_name):
                self.is_validating = True
                def return_focus():
                    obj.setFocus()
                    obj.selectAll()
                    self.is_validating = False
                QTimer.singleShot(0, return_focus)
                return True
        # if isinstance(obj, QLineEdit) and event.type() ==QEvent.Type.FocusOut:
        #     next_widget = QApplication.focusWidget()
        #     if next_widget in (self.reset_button, self.cancel_button, self.submit_button):
        #         return super().eventFilter(obj, event)
        #     if event.type() == QEvent.Type.FocusOut:
        #         widget_name = obj.objectName()
        #         widget_text = obj.text()
        #         # print(f"obj: {obj}, event: {event}")
        #         if widget_name in self.inventory_fields:
        #             # widget = getattr(self,widget_name)
        #             # print(f"widget: {widget}")
        #             # print(f"widget name - {obj.objectName()}, field text - '{obj.text()}'")
        #             self.on_change(widget_text, widget_name)
        return super().eventFilter(obj, event)


    def on_change(self, selected_text, widget_name):
        # print(f"in on_change - widget name: {widget_name}")
        self.form_layout.setRowVisible(self.message, False)
        if widget_name == "barcode":
            if selected_text == "":
                self.message.setText(f"{widget_name} is REQUIRED!")
                text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                self.message.setMinimumWidth(text_width)
                self.form_layout.setRowVisible(self.message, True)
                # widget = getattr(self, widget_name)
                # # print(f"widget to get focus - {widget}")
                # QTimer.singleShot(0, widget.setFocus)
                return False
            else:
                # self.information_box("Information", f"Barcode: {selected_text} entered in widget: {widget_name}")
                from controllers.product_controller import get_product
                product = get_product(selected_text)
                if product is not None:
                    # print(product)
                    self.product_description.setText(product.get("product_id"))
                    text_width = self.product_description.fontMetrics().horizontalAdvance(self.product_description.text()) + 20
                    self.product_description.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.product_description, True)
                    self.form_layout.setRowVisible(self.quantity, True)
                    self.form_layout.setRowVisible(self.wholesale_price, True)
                    self.form_layout.setRowVisible(self.retail_price, True)
                    if product.get("category") == "yarn":
                        self.form_layout.setRowVisible(self.dye_lot, True)
                        if product.get("sold_by") == "Weight":
                            self.form_layout.setRowVisible(self.cone_number, True)
                            self.cone_number.setText('1')
                            self.cone_counter = 1
                            self.add_cones = True
                            self.form_layout.setRowVisible(self.weight_cone_unit, True)
                            self.form_layout.setRowVisible(self.tare, True)
                            self.form_layout.setRowVisible(self.barcode_by_weight, True)
                    self.quantity.setFocus()
                else:
                    self.information_box("Error", "Product not found")
                return True
        elif widget_name == "cone_number":
            if selected_text == "":
                self.message.setText(f"{widget_name} is REQUIRED!")
                text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                self.message.setMinimumWidth(text_width)
                self.form_layout.setRowVisible(self.message, True)
                # widget = getattr(self, widget_name)
                # print(f"widget to get focus - {widget}")
                # QTimer.singleShot(0, widget.setFocus)
                return False
            else:
                # if not an integer between 1 - 99, error
                try:
                    cone_num = int(selected_text)
                    total_cones = self.quantity.text()
                    if 1 <= cone_num <= int(total_cones):
                        if cone_num < 10:
                            cone_number_str = "0" + str(cone_num)
                        else:
                            cone_number_str = str(cone_num)
                        barcode = self.barcode.text()
                        new_barcode = barcode + "-" + cone_number_str
                        self.barcode_by_weight.setText(new_barcode)
                        return True
                    else:
                        self.message.setText(f"{widget_name} must be between 1 and {total_cones}!")
                        text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                        self.message.setMinimumWidth(text_width)
                        self.form_layout.setRowVisible(self.message, True)
                        return False
                except ValueError:
                    self.message.setText(f"{widget_name} must be an integer!")
                    text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                    self.message.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.message, True)
                    return False
        else:
            if selected_text == "":
                self.message.setText(f"{widget_name} is REQUIRED!")
                text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                self.message.setMinimumWidth(text_width)
                self.form_layout.setRowVisible(self.message, True)
                # widget = getattr(self, widget_name)
                # print(f"widget to get focus - {widget}")
                # QTimer.singleShot(0, widget.setFocus)
                return False
            elif widget_name == "quantity":
                try:
                    quantity = int(selected_text)
                    if 1 <= quantity <= 1000:
                        return True
                    else:
                        self.message.setText(f"{widget_name} must be between 1 and 1000!")
                        text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                        self.message.setMinimumWidth(text_width)
                        self.form_layout.setRowVisible(self.message, True)
                        return False
                except ValueError:
                    self.message.setText(f"{widget_name} must be an integer!")
                    text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                    self.message.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.message, True)
                    return False
            elif widget_name == "wholesale_price":
                try:
                    wholesale_price_tag = float(selected_text)
                    if 1 <= wholesale_price_tag <= 1000:
                        return True
                    else:
                        self.message.setText(f"{widget_name} must be between 1 and 1000!")
                        text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                        self.message.setMinimumWidth(text_width)
                        self.form_layout.setRowVisible(self.message, True)
                        return False
                except ValueError:
                    self.message.setText(f"{widget_name} must be a decimal number!")
                    text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                    self.message.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.message, True)
                    return False
            elif widget_name == "retail_price":
                try:
                    retail_price_tag = float(selected_text)
                    if 1 <= retail_price_tag <= 1000:
                        return True
                    else:
                        self.message.setText(f"{widget_name} must be between 1 and 1000!")
                        text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                        self.message.setMinimumWidth(text_width)
                        self.form_layout.setRowVisible(self.message, True)
                        return False
                except ValueError:
                    self.message.setText(f"{widget_name} must be a decimal number!")
                    text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                    self.message.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.message, True)
                    return False
            elif widget_name == "weight_cone_unit":
                try:
                    cone_weight = float(selected_text)
                    if 0 < cone_weight <= 5:
                        return True
                    else:
                        self.message.setText(f"{widget_name} must be between 1 and 5 lbs!")
                        text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                        self.message.setMinimumWidth(text_width)
                        self.form_layout.setRowVisible(self.message, True)
                        return False
                except ValueError:
                    self.message.setText(f"{widget_name} must be a decimal number!")
                    text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                    self.message.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.message, True)
                    return False
            elif widget_name == "tare":
                try:
                    tare_weight = float(selected_text)
                    if 0 <= tare_weight <= 1:
                        return True
                    else:
                        self.message.setText(f"{widget_name} must be between 0 and 1 lbs!")
                        text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                        self.message.setMinimumWidth(text_width)
                        self.form_layout.setRowVisible(self.message, True)
                        return False
                except ValueError:
                    self.message.setText(f"{widget_name} must be a decimal number!")
                    text_width = self.message.fontMetrics().horizontalAdvance(self.message.text()) + 20
                    self.message.setMinimumWidth(text_width)
                    self.form_layout.setRowVisible(self.message, True)
                    return False
            return True

    def continue_add(self, flag):
        if flag:
            total_cones = int(self.quantity.text())
            if self.cone_counter < total_cones and self.add_cones:
                new_cone_num = self.cone_counter + 1
                self.cone_number.setText(str(new_cone_num))
                self.weight_cone_unit.setText("")
                self.barcode_by_weight.setText("")
                self.on_change(self.cone_number.text(), "cone_number")
                self.weight_cone_unit.setFocus()
                self.cone_counter += 1
            else:
                self.cone_counter = 0
                self.add_cones = False
                if self.question_box("Do you want to add another product?"):
                    if self.question_box("Is this product on the same invoice?"):
                        self.same_invoice = True
                        self.handle_reset(self.same_invoice)
                    #     reset all fields except invoice number and supplier
                    else:
                        self.handle_reset(self.same_invoice)
                else:
                    self.request_close.emit()

    def handle_submit(self):
        form_values = {}
        self.information_box("Information", "Data Submitted")

        for i in range(self.form_layout.count()):
            item = self.form_layout.itemAt(i)
            if item is not None:
                widget = item.widget()
                if widget is not None:
                    widget_name = widget.objectName()
                    if isinstance(widget, QDateEdit):
                        qdate = self.invoice_date.date()
                        # py_date = qdate.toPython()
                        iso_string = qdate.toString(Qt.DateFormat.ISODate)
                        # custom_string = qdate.toString("MM/dd/yyyy")
                        form_values[widget_name] = iso_string
                    elif isinstance(widget, QLineEdit):
                        if widget_name != "message":
                            widget_value = getattr(self, widget_name).text()
                            form_values[widget_name] = widget_value
                    elif isinstance(widget, QLabel):
                        pass
                    else:
                        pass

        self.form_submitted.emit(form_values)

    def handle_reset(self,continue_invoice):
        if self.add_cones:
            self.information_box("Information", "Finish entering cones!")
            return
        self.reset = True
        for i in range(self.form_layout.count()):
            item = self.form_layout.itemAt(i)
            if item is not None:
                widget = item.widget()
                if isinstance(widget, QDateEdit):
                    self.invoice_date.setDate(QDate.currentDate())
                elif isinstance(widget, QLineEdit):
                    if widget is not None:
                        widget_name = widget.objectName()
                        if widget_name in ["invoice_id", "supplier"] and continue_invoice:
                            pass
                        else:
                            getattr(self, widget_name).setText("")
                            if widget_name not in ["invoice_id", "supplier", "barcode"]:
                                target_widget = getattr(self, widget_name)
                                self.form_layout.setRowVisible(target_widget, False)
                                getattr(self, widget_name).setVisible(False)
                else:
                    pass
        if continue_invoice:
            self.barcode.setFocus()
        self.continue_invoice = False
        self.form_layout.setRowVisible(self.message, False)
        self.reset = False
        QTimer.singleShot(0, self.adjustSize)
        self.information_box("Reset", "Reset the form")

    def handle_cancel(self):
        if self.add_cones:
            self.information_box("Information", "Finish entering cones!")
            return
        self.information_box("Cancel", "Canceled, Return to main window")
        self.form_layout.setRowVisible(self.message, False)
        self.cone_counter = 0
        self.request_close.emit()