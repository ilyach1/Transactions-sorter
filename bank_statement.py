import dateparser

class Bank_statement:
    def __init__(self, period, deposit, transactions) -> None:
        self.period = self.format_period(period)
        self.deposit = self.format_deposit(deposit)
        self.transactions = transactions
        self.expenses = []
        self.income = []

        self.separate_income_expenses()

    def format_deposit(self, deposit):
        return float(deposit.replace("-", "").replace(",", "").replace("$", ""))
    
    def format_period(self, period):
        # date = period.replace("\n", " ")
        date = map(dateparser.parse, period)
        return list(date)

    def get_by_category(self, category):
        sublist = []
        for item in self.transactions:
            if item.get_category() == category:
                sublist.append(item)
        return sublist
    
    def __repr__(self) -> str:
        return f"{self.period} {self.deposit} \n {self.transactions}"
    
    def separate_income_expenses(self):
        for t in self.transactions:
            if t.amount<0:
                self.expenses.append(t)
            else:
                self.income.append(t)

    def __str__(self) -> str:
        pass
        
    # def separate_income_expenses(self):
    #     for t in self.transactions:
    #         if t.amount.startswith('-') or t.amount.endswith('-'):
    #             self.expenses.append(t)
    #         else:
    #             self.income.append(t)