import sys
from datetime import datetime
import sqlite3
prices={'rice':5,'steak':100,'pasta':3,'potato':6,'soup':10,'chicken':70}

def how_many()->int:
    ''' three tries to figure out how many people in
        the group and exit the programe without error in case of bad entry
        '''
    tries=3
    for attempt in range(tries):
        try:
            number_of_friends=int(input('How many people are there '))
            if number_of_friends ==0:
                raise ZeroDivisionError('Zero isn\'t accepted')
            return number_of_friends
        except ValueError as e:
            if attempt<2:
                print(f"You're supposed to enter a number\ntry again you have {tries-attempt-1} attempt")
            else:
                print("try later")
        except ZeroDivisionError as e:
            print(f"{e} You're supposed to enter a number more than zero\ntry again you have {tries-attempt-1} attempt")
    sys.exit(0)

    

def costs(num:int)->dict[str,int]:
    ''' return a dict of the name of every person in the group with
        the cost of the dishes'''
    unknown_user=1
    final_dict={}
    for friend in range(num):
        total_cost_f_each_user=0
        name_of_user=input(f'name of the person {friend+1} ')
        if name_of_user.isspace() or name_of_user=='':
                name_of_user='guest_'+str(unknown_user)
        while True:
            order=input(f"{name_of_user} order is {list(prices.keys())} write \"done\"if there aren't more dishes ")
            
            if order=='done':
                break
            if order not in prices.keys():
                print('Not existed item type the right name of the dish ')
                continue
            total_cost_f_each_user+=prices[order]
        final_dict[name_of_user]=total_cost_f_each_user
    return final_dict


def tip_for_each(num:int,prices:dict[str,int])->float:
    '''return tip for every one of the group'''
    tot=0
    tip_percentage=0.05
    for cost in prices.values():
        tot+=cost
    return tot*tip_percentage/num


def print_out_bills(prices:dict[str,int],tip:float)->str:
    '''print out the bill'''
    output_message=''
    for customer,cost in prices.items():
        tax_percentage=0.1
        tax=cost*tax_percentage
        output_message+=f'{customer} has to pay {cost+tax+tip} $ cost of dishes {cost} + tax {tax} + tip {tip} \n'
    output_message+=f'time {datetime.today()}'
    return output_message


def the_main_process():
    number_of_customers=how_many()
    main_costs=costs(number_of_customers)
    tip=tip_for_each(number_of_customers,main_costs)
    data=print_out_bills(main_costs,tip)
    print(data)
    return data

def create_table():
    conn=sqlite3.connect("ourdatabase.db")
    cursor=conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS meal_information 
                        ( process_number INTEGER PRIMARY KEY AUTOINCREMENT,
                        Information_about_the_process  TEXT,
                        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP )
                        """)
    conn.commit()
    cursor.close()
    conn.close()
    
def update_date(process_num):
    conn=sqlite3.connect("ourdatabase.db")
    cursor=conn.cursor()
    cursor.execute("UPDATE meal_information SET date=CURRENT_TIMESTAMP WHERE process_number=?",(process_num,))
    conn.commit()
    cursor.close()
    conn.close()

def erase(process_num):
    conn=sqlite3.connect("ourdatabase.db")
    cursor=conn.cursor()
    cursor.execute("DELETE FROM meal_information WHERE process_number=?",(process_num,))
    conn.commit()
    cursor.close()
    conn.close()

def add_row(inf_of_process):
    
    conn=sqlite3.connect("ourdatabase.db")
    cursor=conn.cursor()
    cursor.execute("INSERT INTO meal_information (Information_about_the_process) VALUES (?)",(inf_of_process,))
    conn.commit()
    cursor.close()
    conn.close()



def extract_all_data():
    conn=sqlite3.connect("ourdatabase.db")
    cursor=conn.cursor()
    rows=cursor.execute("SELECT * FROM meal_information ").fetchall()
    for row in rows:
        print(row)
    cursor.close()
    conn.close()
    

def extract_specific_data(process_num):
    conn=sqlite3.connect("ourdatabase.db")
    cursor=conn.cursor()
    cursor.execute("SELECT Information_about_the_process, date FROM meal_information WHERE process_number=?",(process_num,))
    row=cursor.fetchone()

    print(row)
    cursor.close()
    conn.close()
    
    
create_table()
add_row(the_main_process())
extract_all_data()

