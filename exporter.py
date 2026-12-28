import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import Border, Side
import openpyxl.workbook
from openpyxl.utils.cell import get_column_interval, column_index_from_string


class Exporter():

    def __init__(self, account) -> None:
        self.account = account
        self.book = openpyxl.load_workbook("template.xlsx")
        self.sheet = self.book["DETAILED 1"]
        self.unique_categories = self.get_unique_categories()

    def get_unique_categories(self):
        unique_categories = []
        for bs in self.account.get_bank_statements():
            for item in bs.transactions:
                if item.get_category() not in unique_categories:
                    unique_categories.append(item.get_category())
        unique_categories.sort()
        return unique_categories

    def fill_book(self):
        for idx, key in enumerate(self.unique_categories, start=4):
            self.sheet.cell(row=4, column=idx, value=key.upper())

        start = 6
        end_previous = 1
        bank_statements = self.account.get_bank_statements()
        bank_statements = sorted(bank_statements, key=lambda bs: bs.period[0])
        # bank_statements.reverse()
        for month in bank_statements:
            end_current = 0
            for id_col, key in enumerate(self.unique_categories, start=4):
                for id_row, t in enumerate(month.get_by_category(key), start=0):
                    if t:
                        self.sheet.cell(
                            row=start + id_row, column=id_col, value=(abs(t.get_amount()))
                        ).comment = Comment(t, "ilya",height=100,width=300)

                        end_current = max(end_current, id_row)
            try:
                self.sheet.cell(row=start, column=1, value=str(month.period[0].strftime("%B")))
            except:
                self.sheet.cell(row=start, column=1, value=str(month.period[0]))    
            self.sheet.cell(row=start, column=2, value=month.deposit)

            if self.account.bank.endswith("CC"):
                self.sheet.cell(
                    row=start,
                    column=55,
                    value=f"=BC{start - end_previous}-SUM(B{start}:B{start+end_current+1})+SUM(D{start}:BB{start + end_current+1})",
                )
            else:
                self.sheet.cell(
                    row=start,
                    column=55,
                    value=f"=BC{start - end_previous}+SUM(B{start}:B{start+end_current+1})-SUM(D{start}:BB{start + end_current+1})",
                )
            end_previous = end_current + 2
            start += end_current + 2
        self.sheet.cell(row=1, column=2, value=self.account.company_name)

        # for col in get_column_interval(2, 54):
        #     self.sheet.cell(row=self.sheet.max_row, column=column_index_from_string(col), value=f"=SUM({col}6:{col}{self.sheet.max_row-1})")


    def save_book(self):
        self.book.save("output\\" + self.account.file_name)
