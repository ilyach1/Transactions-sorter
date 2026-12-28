import re
import json
from pdfminer.high_level import extract_text
from PyPDF2 import PdfReader
import pdfplumber
import fitz
from transaction import Transaction
from bank_statement import Bank_statement
from bank_settings import banks_regexp
import dateparser


import pytesseract
from pytesseract import get_tesseract_version
from pdf2image import convert_from_path, convert_from_bytes

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"




class Extractor():
    def __init__(self, file_path, bank) -> None:
        self.file_path = file_path
        self.file_name = ""
        self.bank = bank
        self.custom_config = r'--oem 3 --psm 6'
        self.regexp = banks_regexp[bank]
        self.CATEGORIES = self.load_categories()
        self.list_pages = self.extract_pdf()
        self.months = self.find_month()
        
    def format_period(self, period):
        # date = period.replace("\n", " ")
        try:
            date = map(dateparser.parse, period)
        except TypeError:
            return None
        return tuple(date)
       
    def recognize_scan(self):
        images = convert_from_path(self.file_path)
        pages = []
        for img in images:

            pages.append(pytesseract.image_to_string(img, config=self.custom_config))

        return pages

    def extract_pdf(self, type="pymupdf"):
        """Extract text from pdf file."""
        list_pages = []
        pr = PdfReader(self.file_path)
        pages = range(len(pr.pages))

        if type == "pdfminer":
            for num in pages:
                list_pages.append(extract_text(self.file_path, page_numbers=[num]))
        elif type == "pypdf2":
            for num in pages:
                page = pr.pages[num]
                list_pages.append(page.extract_text())
        elif type == "plumber":
            with pdfplumber.open(self.file_path) as pdf:
                for num in pages:
                    list_pages.append(pdf.pages[num].extract_text())
        elif type == "pymupdf":
            doc = fitz.open(self.file_path)

            for num in pages:
                page = doc.load_page(num)
                list_pages.append(page.get_text())
        elif type == "tesseract":
            list_pages = self.recognize_scan()


        with open("text.txt", "w", encoding="utf-8") as file:
            file.writelines(list_pages)

        return list_pages
    
    def find_month(self):
        months = {}
        date = ""
        for page in self.list_pages:
            date = self.format_period(self.get_date(page))
            if date == None: continue
            if date not in months:
                months[date] = ""
            months[date] = " ".join([months.get(date), page])
        return list(months.values())
    
    def find_month2(self):
        months = ""
        
        for page in self.list_pages:
            months += page
        return months

    def get_date(self, text):
        try:
            date = re.compile(self.regexp["date"]).search(text).groups()
        except Exception:
            return None
        return date

    def get_deposit(self, text):
        
        try:
            deposit = re.compile(self.regexp["deposit"]).search(text).group(1)
        except AttributeError:
            deposit = "0"
        return deposit
    
    def get_transactions(self, text) -> list:
        """Find all trasactions from text."""
        
        # transaction_matches = re.compile(self.regexp["transaction"]).findall(text)
        transaction_matches = re.finditer(self.regexp["transaction"], text,re.MULTILINE)
        transactions = []
        for match in transaction_matches:
            m = match.groupdict()
            if not m["desc"]:
                continue
            transactions.append(Transaction(m["date"],m["desc"],m["amount"], self.CATEGORIES))
        return transactions
    
    def create_bank_statements(self):
        bank_statements = []
        for month in self.months:
            bank_statements.append(Bank_statement(self.get_date(month), self.get_deposit(month), self.get_transactions(month)))
        return bank_statements

    def load_regexp(self, bank):
        with open("regexp.json", "r", encoding="utf-8") as file:
            regexp = json.load(file)
        return regexp[bank]
    
    def load_categories(self):
        with open("categories.json", "r", encoding="utf-8") as file:
            categories = json.load(file)
        return categories


def main():
    print(get_tesseract_version())
    # file_path = r"C:\Users\ilyac\OneDrive\Рабочий стол\DK GLOBAL INC STATEMENTS $15.pdf"
    # bank = "chase"
    # extr = Extractor(file_path, bank)

    # b = extr.create_bank_statements()

    # for bs in b:
    #     print(bs, end="\n\n")


if __name__ == "__main__":
    main()
