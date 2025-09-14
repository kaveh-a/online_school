import jdatetime
import colorama
from colorama import Fore
from colorama import Style
from OOP import Student
import func
import data
import random
import json
from tqdm import tqdm
import time
import mysql.connector

x = Student()
if __name__ == "__main__":
    print('='*100)
    for i in tqdm(range(100), colour='green' ,desc="Wait please....", unit="it"):
        time.sleep(0.01)
    print(Fore.GREEN,"Thanks for your patience \n Welcome",Fore.RESET)

    while True:
        # print("\t-------------------------------------------")
  
        print('='*100)
        print(Style.BRIGHT,Fore.MAGENTA,jdatetime.datetime.now(),colorama.Fore.LIGHTBLUE_EX)
        print("🎓     s ->  Student")
        print("👩     t ->  Teacher")
        print("🖥️     e ->  Employee")
        print('🙋     g  -> Guest mode')
        print("❌     q ->  Quit",colorama.Fore.RESET)
        role = input("Enter your role : ")

    # -----------------------------------admin------------------------------------------
        if role.lower() == 'e':
                    conn = mysql.connector.connect(
                        host='localhost',
                        user='root',
                        password='kaveh1387',
                        database='online_school'
                    )
                    cursor = conn.cursor()
                    user = input("Enter your Username : ").lower()
                    pas = input("Enter your Password : ").lower()
                    cursor.execute("SELECT user_name,admin_password FROM main_admin WHERE user_name = %s AND admin_password = %s",(user,pas,))

                    result = cursor.fetchone()
                    if not result : 
                        print(Fore.RED,"\t\tThere's no Account with this Info 🚫",Fore.RESET)
                    else:
                        cursor.execute("""
                            SELECT employees.employee_name FROM employees 
                            JOIN main_admin ON employees.employee_code = main_admin.admin_code 
                        """)
                        admin = cursor.fetchone()
                        # func.finance_employee()
                        print(f"\tHello {admin[0]} 👋")
                        func.main_Admin_menu()
                        print("\t-------------------------------------------")


    # -----------------------------------teacher------------------------------------------
        elif role.lower() == 't':
            try:
                func.teacher()
            except Exception as e:
                 print(Fore.RED,f"\t\tThere's an error {e}",Fore.RESET)
    # -----------------------------------student------------------------------------------
        elif role.lower() == 's':
            try:
                conn = mysql.connector.connect(
                    host='localhost',
                    user='root',
                    password='kaveh1387',
                    database='online_school'
                )
                cursor = conn.cursor()
                print('✅ y -> Yes')
                print('❌ n -> No Create account')
                ans = input("Do you have account ? ")
                if ans.lower() == 'y':
                    user = input("Enter your Student Code : ")
                    pas = input("Enter your Password : ")
                    cursor.execute("""
                    SELECT student_name 
                    FROM students 
                    WHERE student_code = %s AND student_password = %s
                    """, (user, pas))
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED,"\t\tThere's no Account with this Info 🚫",Fore.RESET)
                    else:
                        cursor.execute("SELECT student_name FROM students WHERE student_code = %s",(user,))
                        name_student = cursor.fetchone()
                        print(f'\tHello {name_student[0]} 👋')
                        func.menu_student() 
                    # else:
                elif ans.lower() == 'n':
                    func.as_student()
                    print('\tLogin again 👇')
            except Exception as e:
                 print(Fore.RED,f"\t\tThere's an error {e}",Fore.RESET)
        elif role.lower() == 'q':
            break
        elif role.lower() == 'g':
            func.guest()
                
                     