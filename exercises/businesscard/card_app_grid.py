from datetime import date
import calendar

from PyQt6.QtCore import QRegularExpression, Qt
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtWidgets import (
    QFrame, QLabel, QLineEdit, QGridLayout,
    QPushButton, QTextBrowser, QComboBox,
    QMessageBox
)


class PhoneValidator(QRegularExpressionValidator):

    def __init__(self, parent=None):
        pattern = QRegularExpression(
            r"(?:[0-9]{10}|[0-9]{3}-[0-9]{3}-[0-9]{4})"
        )
        super().__init__(pattern, parent)


class CardApp(QFrame):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(720, 320)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # Add objects
        lyt = QGridLayout(self)

        # First row: Name
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # Second row: Address
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # Third row: City
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # Fourth row: ZIP
        LB_zip = QLabel("ZIP:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # Fifth row: Phone
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        self.LE_phone.setPlaceholderText("206-555-0123")
        self.LE_phone.setValidator(
            PhoneValidator(self.LE_phone)
        )
        lyt.addWidget(self.LE_phone, 4, 1)

        # Sixth row: Email
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        self.LE_email.setPlaceholderText("example@email.com")
        lyt.addWidget(self.LE_email, 5, 1)

        # Seventh row: Date of birth
        LB_dob = QLabel("Date of Birth:")
        lyt.addWidget(LB_dob, 6, 0)

        DOB_layout = QGridLayout()

        self.CB_year = QComboBox()
        self.CB_month = QComboBox()
        self.CB_day = QComboBox()

        current_year = date.today().year

        # Birth year
        for year in range(current_year, 1899, -1):
            self.CB_year.addItem(str(year))

        # Birth month
        for month in range(1, 13):
            self.CB_month.addItem(str(month))

        DOB_layout.addWidget(QLabel("Year"), 0, 0)
        DOB_layout.addWidget(QLabel("Month"), 0, 1)
        DOB_layout.addWidget(QLabel("Day"), 0, 2)

        DOB_layout.addWidget(self.CB_year, 1, 0)
        DOB_layout.addWidget(self.CB_month, 1, 1)
        DOB_layout.addWidget(self.CB_day, 1, 2)

        lyt.addLayout(DOB_layout, 6, 1)

        # Add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 8, 1)

        # Print button
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 7, 0, 1, 2)

        # Connect signals
        PB_print.clicked.connect(self.on_print_clicked)

        self.LE_name.textChanged.connect(self.update_card)
        self.LE_address.textChanged.connect(self.update_card)
        self.LE_city.textChanged.connect(self.update_card)
        self.LE_zip.textChanged.connect(self.update_card)
        self.LE_phone.textChanged.connect(self.update_card)
        self.LE_email.textChanged.connect(self.update_card)

        self.CB_year.currentIndexChanged.connect(
            self.update_days
        )
        self.CB_month.currentIndexChanged.connect(
            self.update_days
        )
        self.CB_day.currentIndexChanged.connect(
            self.update_card
        )

        lyt.setColumnStretch(1, 1)
        lyt.setColumnStretch(2, 1)

    def set_defaults(self):

        self.CB_year.setCurrentText("2000")
        self.CB_month.setCurrentText("1")
        self.update_days()
        self.CB_day.setCurrentText("1")
        self.update_card()

    def update_days(self, *args):

        year = int(self.CB_year.currentText())
        month = int(self.CB_month.currentText())

        old_day = self.CB_day.currentText()

        # Find the number of days in the selected month
        number_of_days = calendar.monthrange(year, month)[1]

        self.CB_day.blockSignals(True)
        self.CB_day.clear()

        for day in range(1, number_of_days + 1):
            self.CB_day.addItem(str(day))

        if old_day:
            new_day = min(int(old_day), number_of_days)
            self.CB_day.setCurrentText(str(new_day))

        self.CB_day.blockSignals(False)

        self.update_card()

    def calculate_age(self):

        year = int(self.CB_year.currentText())
        month = int(self.CB_month.currentText())
        day = int(self.CB_day.currentText())

        birthday = date(year, month, day)
        today = date.today()

        if birthday > today:
            return None

        age = today.year - birthday.year

        if (today.month, today.day) < (
            birthday.month, birthday.day
        ):
            age -= 1

        return age

    def get_card(self):

        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip_code = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()

        age = self.calculate_age()

        if age is None:
            age = "Invalid date of birth"

        card = f"""
Name:    {name}
Address: {address}
City:    {city}, {zip_code}
Phone:   {phone}
Email:   {email}
Age:     {age}
"""

        return card

    def update_card(self, *args):

        if not self.CB_day.currentText():
            return

        self.viewer.setPlainText(self.get_card())

    def on_print_clicked(self):

        # Check the phone number
        if not self.LE_phone.hasAcceptableInput():
            QMessageBox.warning(
                self,
                "Invalid Phone Number",
                "Please enter a valid 10-digit phone number.",
                QMessageBox.StandardButton.Ok
            )
            return

        # Check the date of birth
        if self.calculate_age() is None:
            QMessageBox.warning(
                self,
                "Invalid Date of Birth",
                "Date of birth cannot be in the future.",
                QMessageBox.StandardButton.Ok
            )
            return

        # Display the business card in a message box
        message = QMessageBox(self)
        message.setWindowTitle("Business Card")
        message.setTextFormat(Qt.TextFormat.PlainText)
        message.setText(self.get_card())
        message.setStandardButtons(
            QMessageBox.StandardButton.Ok
        )
        message.exec()