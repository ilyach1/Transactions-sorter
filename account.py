from pdf_extractor import Extractor
from abc import ABC, abstractmethod

class Account:
    def __init__(self, file_path: str, bank: str, company_name="") -> None:
        self.extr = Extractor(file_path, bank)
        self.file_path = file_path
        self.file_name = self.set_file_name()
        self.bank = bank
        self.company_name = company_name
        self.bank_statements = self.extr.create_bank_statements()

    def get_bank_statements(self):
        return self.bank_statements
    
    def set_file_name(self):
        return self.file_path.split("\\")[-1].replace(".pdf","_Татьяна Байковская(Илья Чернявский).xlsx")
    

class AccountCreator(ABC):
    
    @abstractmethod
    def factory_method(self):
        pass


def main():
    file_path = r"C:\Users\ilyac\OneDrive\Рабочий стол\03.10.24 VOVK IMPERIAL LLC $12.pdf"
    bank = "chase"
    acc = Account(file_path=file_path, bank=bank)

    b = acc.get_bank_statements()

    for bs in b:
        print(bs.period,sep="\n\n", end="\n\n")
        print(*bs.get_by_category("UNKNOWNS"),sep="\n", end="\n"*3)


if __name__ == "__main__":
    main()