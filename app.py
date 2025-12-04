from itertools import zip_longest
import math

class Category:

    def __init__(self, name):
        
        self.name = name
        self.ledger = []

    
    def deposit(self, amount, description=""):

        self.ledger.append({
            "amount": amount,
            "description": description
        })
    

    def withdraw(self, amount, description=""):
        
        if self.check_funds(amount):
        
            self.ledger.append({
                "amount": amount * -1,
                "description": description
            })

            return True

        else:

            return False
    

    def get_balance(self):

        balance = 0

        for transaction in self.ledger:
            
            balance += transaction["amount"]

        return balance
    
    
    def transfer(self, amount, destination):

        if self.withdraw(amount, f'Transfer to {destination.name}'):

            destination.deposit(amount, f'Transfer from {self.name}')
            
            return True

        else:
            
            return False


    def check_funds(self, amount):

        if amount > self.get_balance():

            return False

        else:

            return True


    def __str__(self):

        display_text = ''

        title_spacing = 30 - len(self.name)
        title_start_index = (title_spacing // 2) - 1

        for i in range(title_spacing):

            display_text += '*'

            if i == title_start_index:

                for j in self.name:

                    display_text += j


        display_text += '\n'

        for transaction in self.ledger:

            for c in range(23):

                try:

                    display_text += f'{transaction["description"][c]}'

                except:

                    display_text += ' '
            
        
            amount_2dp = f'{transaction["amount"]:.2f}'
            spaces_right = 7 - len(amount_2dp)
            
            for s in range(spaces_right):

                display_text += ' '

            for d in range(7 - spaces_right):

                    display_text += amount_2dp[d]


            display_text += '\n'
        
        
        display_text += f'Total: {self.get_balance():.2f}'

        return display_text


def calculate_deposits(category):

    total_deposits = 0

    for transaction in category.ledger:

        if transaction["amount"] > 0:

            total_deposits += transaction["amount"]
    
    return total_deposits


def calculate_withdrawals(category):

    total_withdrawals = 0

    for transaction in category.ledger:

        if transaction["amount"] < 0:

            total_withdrawals += transaction["amount"]
    
    return abs(total_withdrawals)


def create_spend_chart(categories):
    
    chart_string = 'Percentage spent by category\n'
    chart_info = []

    for category in categories:

        total_deposits = calculate_deposits(category)
        total_withdrawals = calculate_withdrawals(category)

        percentage_spent = (total_withdrawals / total_deposits) * 100
        percentage_spent_rounded = math.floor(percentage_spent / 10) * 10

        chart_info.append((percentage_spent_rounded, category.name))
    
    chart_info.sort(reverse=True)

    for percentage in range(100, -1, -10):

        y_axes_label = f'{percentage}|'
        spacing = 4 - len(y_axes_label)

        for s in  range(spacing):

            chart_string += ' '

        chart_string += f'{y_axes_label} '

        for item in chart_info:

            if item[0] >= percentage:

                chart_string += 'o '
        
        chart_string += '\n'


    if chart_info: 
        
        chart_string += '    -'
    

    for i in range(len(chart_info)):

        chart_string += '--'


    chart_string += '\n'        

    
    chart_categories = []

    for item in chart_info:

        chart_categories.append(item[1])


    for i in range(len(max(chart_categories, key=len))):
        
        chart_string += '     '

        for category in chart_categories:

            try:

                chart_string += f'{category[i]} '

            except IndexError:

                chart_string += '  '
        
        chart_string += '\n'

    print(max(chart_categories, key=len))
    return chart_string



# TESTING

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(110.15, 'groceries')
food.withdraw(155.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
clothing.withdraw(27, 'jeans')
bills = Category('Bills')
bills.deposit(100, 'initial deposit')
bills.withdraw(70, 'payment')
print(food, '\n')
print(clothing, '\n')
print(bills, '\n')

print(create_spend_chart([food, clothing, bills]))