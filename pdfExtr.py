"""This module intended for sort transctions by categoryes."""
import json
from account import Account
from exporter import Exporter
import dateparser
from dateparser.search import search_dates


def load_categories():
    with open("categories.json", "r", encoding="utf-8") as file:
        categories = json.load(file)
    return categories


def save_category(category):
    with open("categories.json", "w", encoding="utf-8") as file:
        json.dump(category, file, sort_keys=False, indent=2)
    print("Save succesfuly!")


def add_transaction_to_category(category: dict, key, transaction):
    category.get(key).append(transaction)
    print("Transactions add succesfuly!")


def main():
    file_path = r"C:\Users\ilyac\OneDrive\Рабочий стол\09.15.26 VALEO MEALS CO $15.pdf"
    bank = "bank of america"
    company_name = "VALEO MEALS CO"
    
    acc = Account(file_path, bank, company_name)
    exp = Exporter(acc)
    exp.fill_book()
    exp.save_book()

    total = 0
    unknowns = 0
    bank_statements = acc.get_bank_statements()
    bank_statements = sorted(bank_statements, key=lambda bs: bs.period[0])
    bank_statements.reverse()
    print(type(bank_statements))
    for bs in bank_statements:
        try:
            print(f"{bs.period[0]}: {len(bs.transactions)}", sep="\n\n", end="\n\n")
        except:
            print(f"{bs.period[0]}: {len(bs.transactions)}", sep="\n\n", end="\n\n")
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
