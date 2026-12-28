class Transaction:
    def __init__(self, date, description, amount, CATEGORIES) -> None:
        self.date = self.format_date(date)
        self.description = self.format_description(description)
        self.amount = self.format_amount(amount)
        self.category = self.check_category(CATEGORIES)

    def __repr__(self) -> str:
        return f"{self.date} {self.description} {self.amount}"
    
    def format_amount(self, amount):
        if amount.endswith("-"):
            
            amount = "-" + amount.replace("-", "")
        if amount.endswith("CR"):
            
            amount = "-" + amount.replace("CR", "")
        if amount.startswith("(") and amount.endswith(")"):
            amount = "-" + amount.replace("(", "").replace(")", "")

        return float(amount.replace(",", "").replace("$", "").replace(" ", ""))
    
    def format_description(self, description):
        return description.replace("\n"," ")
    

    def format_date(self, date):
        return date.replace("\n"," ")


    def get_amount(self):
        return self.amount

    def get_category(self):
        return self.category

    def check_category(self, CATEGORIES):
        for key, value in CATEGORIES.items():
            for substr in value:
                if substr.lower() in self.description.lower():
                    return key

        return "UNKNOWNS"

    def transaction_info(self):
        print(f"{self.category}: {self.date} {self.description} {self.amount}")
