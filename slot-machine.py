import random

LINES_MAX = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

dashes ='-'*50

symbol_count = {
    'A': 6, 
    'B': 6,  
    'D': 4,  
    'C': 4

}

symbol_value = {
    'A': 10, 
    'B': 6, 
    'D': 3,  
    'C': 4

}

#Asking the user to deposit
def deposit():
    while True:
        amount = input("Enter the amount you'd like to deposit: $ ")
        if amount.isdigit():
            amount = int(amount)
            if amount<0:
                print('The amount must be greater than 0.')
            else:
                break    
        else:
            print('Please enter a valid number.')
    return amount         


#function to ask the user to input the number of lines
def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines from 1 - {LINES_MAX}: ")
        if lines.isdigit():
            lines = int(lines)
            if 1<=lines<=LINES_MAX:
                break
            else:
                print('Enter a valid number of lines')   
        else:
            print('Please enter a valid number of lines.')
    return lines    



#funtion to ask the user to input the number of bets
def get_number_of_bets():
    while True:
        amount = input(f"Enter the amount you'd like to bet in between ${MIN_BET}-${MAX_BET}: $ ")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f'Enter an valid amount betwenn {MIN_BET}-{MAX_BET}: ')   
        else:
            print('Please enter an amount for bet.')
    return amount 


#function to spin the slot machine


def get_slot_machine_spin(rows,cols,symbols):
    all_symbols =[]
    for symbol,symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns =[]
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)    

    return columns



#funtion to print the slot machine draws
def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i,column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else: 
                print(column[row], end="")
                
        print()

#function to winnings
def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_line = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break

        else:
            winnings += values[symbol] * bet   
            winning_line.append(line + 1)

    return winnings, winning_line





#funtion to spin the slot machine
def spin(balance):
    lines = get_number_of_lines()
    
    while True:
        bets = get_number_of_bets()
        total = bets*lines
        if total > balance:
            print(f'You do not have that much money in your balance, You only have {balance}.')
        else:
            break
    print(dashes)         
    print(f"You're betting {bets} on {lines} lines, Total bet is equal to {total}")      

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    winnings, winning_line = check_winnings(slots,lines,bets,symbol_value)
    print(f'\nYou won ${winnings}.')
    print(f'You won on lines.', *winning_line)
    return winnings - total

#main function
def main():
    balance = deposit()
    while True:
        print(dashes)
        print(f'\nCurrent balance is ${balance}\n')
        play = input('Press enter to spin (q to quit).')
        if play == 'q':
            break
        balance += spin(balance)
        
    print(f'\nYou left with ${balance}\n')
    
main()    