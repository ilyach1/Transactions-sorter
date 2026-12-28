import openpyxl.cell
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import NamedStyle, Font, Border, Side, Alignment, PatternFill
from openpyxl.styles.numbers import BUILTIN_FORMATS
import openpyxl.workbook
from openpyxl.utils.cell import (
    get_column_interval,
    column_index_from_string,
    get_column_letter,
    cols_from_range,
)

from account import Account
from exporter import Exporter


class Sheet_builder:
    def __init__(self, account) -> None:
        self.account = account
        self.wb = openpyxl.Workbook()
        self.wb.remove(self.wb.active)

        self.sheet_total = self.wb.create_sheet("TOTAL 1")
        self.sheet_detaled = self.wb.create_sheet("DETAILED 1")

        self.unique_categories = self.get_unique_categories()
        self.quantity_cat = len(self.unique_categories)
        self.collumn_letters = get_column_interval(1, self.quantity_cat + 3)
        self.ending_balance_cell = ""

        # styles
        self.thins = Side(border_style="thin", color="000000")
        self.medium = Side(border_style="medium", color="000000")
        self.double = Side(border_style="double", color="000000")
        self.border = Border(
            top=self.thins, bottom=self.thins, left=self.thins, right=self.thins
        )
        self.border2 = Border(top=self.double)
        self.border3 = Border(
            top=self.medium, bottom=self.medium, left=self.medium, right=self.medium
        )

        self.font = Font(name="Arial", size=10, bold=True, color="000000")

        self.font2 = Font(name="Arial", size=10, color="000000")

        self.font3 = Font(name="Times New Roman", size=14, color="3366FF")

        self.font4 = Font(name="Arial", size=10, bold=True, color="C0504D")

        self.font5 = Font(name="Arial", size=14, bold=True, color="FF0000")

        self.font6 = Font(name="Arial", size=11, bold=False, color="FF0000")

        self.alignment = Alignment(
            horizontal="center", vertical="center", wrap_text=True
        )
        self.alignment_r = Alignment(
            horizontal="right", vertical="center", wrap_text=True
        )
        self.alignment_l = Alignment(
            horizontal="left", vertical="center", wrap_text=True
        )

        self.digit_style1 = NamedStyle(
            name="digit1",
            border=self.border,
            font=self.font,
            number_format=BUILTIN_FORMATS[2],
        )
        self.digit_style2 = NamedStyle(
            name="digit2",
            border=self.border,
            font=self.font2,
            number_format=BUILTIN_FORMATS[2],
        )
        self.digit_style3 = NamedStyle(
            name="digit3", font=self.font2, number_format=BUILTIN_FORMATS[2]
        )
        self.digit_style4 = NamedStyle(
            name="digit4",
            font=self.font4,
            alignment=self.alignment_r,
            number_format=BUILTIN_FORMATS[2],
        )
        self.digit_style5 = NamedStyle(
            name="digit5",
            font=self.font5,
            alignment=self.alignment,
            number_format=BUILTIN_FORMATS[2],
        )
        self.digit_style6 = NamedStyle(
            name="digit6",
            font=self.font6,
            alignment=self.alignment,
            number_format=BUILTIN_FORMATS[2],
        )
        self.digit_style7 = NamedStyle(
            name="digit7",
            font=self.font2,
            alignment=self.alignment,
            number_format=BUILTIN_FORMATS[2],
        )
        self.text_style1 = NamedStyle(
            name="text1", border=self.border, alignment=self.alignment, font=self.font
        )
        self.text_style2 = NamedStyle(name="text2", border=self.border, font=self.font)
        self.wb.add_named_style(self.digit_style1)

    def create_total(self):
        self.sheet_total.column_dimensions["A"].width = 30
        self.sheet_total.column_dimensions["B"].width = 20

        self.sheet_total.cell(
            row=2, column=1, value=f"='{self.sheet_detaled.title}'!B1"
        ).font = self.font3
        print(self.sheet_total.title)

        max_row = self.sheet_total.max_row + 2
        for i in self.collumn_letters[1:-1]:
            self.sheet_total.cell(
                row=max_row,
                column=1,
                value=f"='{self.sheet_detaled.title}'!{i}3",
            ).style = self.digit_style1
            self.sheet_total.cell(
                row=max_row,
                column=2,
                value=f"='{self.sheet_detaled.title}'!{i}4",
            ).style = self.digit_style1
            skip_cat = 0
            if self.sheet_detaled[f"{i}3"].value not in [
                "DEPOSIT",
                "DEPOSITS",
                "TRNSFER FROM",
                "DIVIDENTS",
                "RETURN",
                "DEPOSITS",
            ]:
                self.sheet_total.cell(
                    row=max_row,
                    column=3,
                    value=f"=B{max_row}",
                ).style = self.digit_style3
            print(self.sheet_detaled[f"{i}3"].value)

            max_row += 1

        max_row = self.sheet_total.max_row

        self.sheet_total.cell(
            row=max_row + 2, column=1, value=f"TOTAL"
        ).style = self.digit_style4

        self.sheet_total.cell(
            row=max_row + 2, column=2, value=f"=B4-SUM(B6:B{max_row})"
        ).style = self.digit_style4
        self.sheet_total.cell(row=max_row + 2, column=3, value=f"=B{max_row+2}").style = self.digit_style4

        self.sheet_total.cell(row=max_row + 4, column=1, value=f"BEGINNING BALANCE")
        self.sheet_total.cell(
            row=max_row + 4,
            column=2,
            value=f"='DETAILED 1'!{self.collumn_letters[-1]}4",
        )

        self.sheet_total.cell(row=max_row + 5, column=1, value=f"DEPOSITS")
        self.sheet_total.cell(row=max_row + 5, column=2, value=f"=B4")

        self.sheet_total.cell(row=max_row + 6, column=1, value=f"EXPENSES")
        self.sheet_total.cell(row=max_row + 6, column=2, value=f"=SUM(B6:B{max_row})")

        self.sheet_total.cell(
            row=max_row + 7, column=1, value=f"ENDING BALANCE"
        ).border = self.border2
        self.sheet_total.cell(
            row=max_row + 7, column=2, value=f"=B{max_row+4}+B{max_row+5}-B{max_row+6}"
        ).border = self.border2
        self.sheet_total.cell(
            row=max_row + 7,
            column=3,
            value=f"='DETAILED 1'!{self.ending_balance_cell.coordinate}",
        )

    def get_unique_categories(self):
        unique_categories = []
        for bs in self.account.get_bank_statements():
            for item in bs.transactions:
                if item.get_category() not in unique_categories:
                    unique_categories.append(item.get_category())
        unique_categories.sort()
        return unique_categories

    def create_detaled(self):
        bank_statements = self.account.get_bank_statements()

        self.sheet_detaled.freeze_panes = "A5"
        self.sheet_detaled.cell(
            row=1, column=2, value=self.account.company_name
        ).font = Font(name="Times New Roman", size=16, color="000000")
        self.sheet_detaled.cell(
            row=2, column=2, value=str(bank_statements[0].period[0].strftime("%Y"))
        ).font = self.font3

        start = 5
        end_previous = 1
        cl = self.collumn_letters.copy()

        for i in ["TRNSFER FROM", "DIVIDENTS", "RETURN", "DEPOSITS"]:
            if i in self.unique_categories:
                categ = self.unique_categories.pop(self.unique_categories.index(i))
                self.unique_categories.insert(0, categ)
                cl.pop(0)

        for month in bank_statements:
            self.sheet_detaled.cell(
                row=start, column=1, value=str(month.period[0].strftime("%B"))
            ).font = self.font2
            self.sheet_detaled.cell(
                row=start, column=2, value=month.deposit
            ).font = self.font2

            end_current = 0
            for id_col, key in enumerate(self.unique_categories, start=3):
                self.sheet_detaled.cell(row=3, column=id_col, value=key.upper())

                for id_row, t in enumerate(month.get_by_category(key), start=0):
                    if t:
                        current_cell = self.sheet_detaled.cell(
                            row=start + id_row,
                            column=id_col,
                            value=(abs(t.get_amount())),
                        )
                        current_cell.comment = Comment(t, "ilya", height=100, width=300)
                        current_cell.style = self.digit_style7
                        end_current = max(end_current, id_row)

            if self.account.bank.endswith("CC"):
                self.ending_balance_cell = self.sheet_detaled.cell(
                    row=start,
                    column=self.quantity_cat + 3,
                    value=f"={cl[-1]}{start - end_previous}-SUM(B{start})+SUM({cl[2]}{start}:{cl[-2]}{start + end_current+1})",
                )
                self.sheet_detaled["B3"].value = "PAYMENTS"
            else:
                self.ending_balance_cell = self.sheet_detaled.cell(
                    row=start,
                    column=self.quantity_cat + 3,
                    value=f"={cl[-1]}{start - end_previous}+SUM(B{start})-SUM({cl[2]}{start}:{cl[-2]}{start + end_current+1})",
                )
                self.sheet_detaled["B3"].value = "DEPOSIT"

            end_previous = end_current + 2
            start += end_current + 2

        max_row = self.sheet_detaled.max_row

        for col in get_column_interval(2, self.quantity_cat + 2):
            self.sheet_detaled.cell(
                row=max_row + 2,
                column=column_index_from_string(col),
                value=f"=SUM({col}5:{col}{max_row+1})",
            ).style = self.digit_style6
            self.sheet_detaled.cell(
                row=4, column=column_index_from_string(col), value=f"={col}{max_row+2}"
            ).style = self.digit_style5

        cells_cols = list(
            cols_from_range(
                f"B3:{get_column_letter(self.sheet_detaled.max_column)}{self.sheet_detaled.max_row}"
            )
        )

        for col in cells_cols:
            for cell in col:
                self.sheet_detaled[cell].border = self.border

        for i in self.collumn_letters:
            self.sheet_detaled.column_dimensions[i].width = 15

        for col in self.sheet_detaled.iter_rows(
            min_col=2, max_col=self.sheet_detaled.max_column, min_row=3, max_row=3
        ):
            for cell in col:
                cell.style = self.text_style1
                cell.border = self.border3
        self.sheet_detaled.cell(
            row=3, column=self.sheet_detaled.max_column, value="BALANCE"
        )
        self.sheet_detaled.cell(
            row=4, column=self.sheet_detaled.max_column, value=0
        ).fill = PatternFill("solid", fgColor="FFFF00")
        self.sheet_detaled.column_dimensions["A"].width = 10
        self.sheet_detaled.column_dimensions["B"].width = 20
        self.sheet_detaled.row_dimensions[3].height = 50

    def save_book(self):
        self.wb.save(r"C:\Users\ilyac\OneDrive\Рабочий стол" + "\\test2.xlsx")


def main():
    file_path = r"C:\Users\ilyac\OneDrive\Рабочий стол\06.19.26 CNS LT CORP STATEMENTS $15.pdf"
    bank = "bank of america"
    company_name = "CNS LT CORP"

    acc = Account(file_path, bank, company_name)
    builder = Sheet_builder(acc)
    builder.create_detaled()
    builder.create_total()
    builder.save_book()

    total = 0
    unknowns = 0
    bank_statements = acc.get_bank_statements()
    bank_statements.reverse()
    print(type(bank_statements))
    for bs in bank_statements:
        print(
            f"{bs.period[0].strftime('%B')}: {len(bs.transactions)}",
            sep="\n\n",
            end="\n\n",
        )
        print(
            *bs.get_by_category("UNKNOWNS"), sep="\n" + "-" * 100 + "\n", end="\n" * 3
        )
        total += len(bs.transactions)
        unknowns += len(bs.get_by_category("UNKNOWNS"))

    print(f"Unknowns: {unknowns}")
    print(f"Total: {total}")
    print(len(acc.bank_statements))


if __name__ == "__main__":
    main()
