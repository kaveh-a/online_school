from traceback import print_tb
from types import NoneType
from xml.etree.ElementTree import indent
import datetime
import colorama
from colorama import Fore
from colorama import Style
import data
import random
import OOP
import jdatetime
import json
import mysql.connector
from tabulate import tabulate
import os
import textwrap
from mysql.connector import cursor
import textwrap
from fpdf import FPDF
from pymongo import MongoClient

cart = OOP.Cart()
x = OOP.Student()
y = OOP.Employ()
c = OOP.Course()
calen = OOP.Calendar()
tea = OOP.Teacher()
# ---------------------------------------------------------------------------------
def guest():
    print('\tHello user 👋')
    calendar_student()
    print(Fore.LIGHTMAGENTA_EX,"\t\t\tFor purchasing our course's first sing in ✍️📝",Fore.RESET)

def comment():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['online_school']
    comments_collection = db['comments']

    print(Fore.MAGENTA,"\t\t📝  a -> Add Comment")
    print("\t\t🗨️  s -> See Comments",Fore.RESET)
    ch = input("\t\tChoose : ").lower()
    if ch == 'a':
        course_name = input("\t\tEnter course name : ")
        user_name = input("\t\tEnter your name : ")
        text = input("\t\tEnter your Comment : ")
        if not course_name or not user_name or not text:
            print("\t\t\tThere's error try again ⚠️")
            return
        else:
            comment = {
                "course_id": course_name,
                "user_name": user_name,
                "text": text,
                "created_at": datetime.datetime.now()
            }
            result = comments_collection.insert_one(comment)
            print(f"Comment has been added ✅ {result.inserted_id})")

    elif ch == 's':
        course_name = input("\t\tEnter name of the course : ").strip()
        comments = list(comments_collection.find({"course_id": course_name}))

        table_data = [
            [
                i,
                comment["created_at"].strftime('%Y-%m-%d %H:%M'),
                comment["user_name"],
                comment["text"]
            ]
            for i, comment in enumerate(comments, 1)
        ]
        if  comments == None:
            print("\t\t\tThere's no Comment for this course ❌")
            return
        else:
            print(f"\t\t\t\t--- Comments of '{course_name}' ---")
            head = ["#" , "Date" , "User" , "Comment" ]
            table = tabulate(table_data, headers=head , tablefmt="fancy_grid")
            indent = textwrap.indent(table, "\t\t\t\t")
            print(indent)

def my_order_factor():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cd = int(input("\t\tEnter your student code to show your orders : "))
    print(cd)

    cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
    exsist_student = cursor.fetchall()

    if not exsist_student:
        print(Fore.RED, "There's no student with this code ❌", Fore.RESET)
    else:
        cursor.execute('''SELECT 
                s.student_code,
                s.student_name,
                s.student_family,
                s.student_mobile_number,
                sc.payment_status,
                sc.payment_method,
                sc.payment_date,
                sc.payment_time,
                c.course_id,
                c.course_name,
                c.course_price
            FROM shopping_cart sc
            JOIN students s ON sc.student_code = s.student_code
            JOIN courses c ON sc.course_id = c.course_id
            WHERE sc.student_code = %s''', (cd,))
        result = cursor.fetchall()

        if not result:
            print(Fore.YELLOW, "\t\t\tThere's no orders ❌", Fore.RESET)
        else:
            head = ["Student Code", "Student Name", "Student Family", "Student MobileNumber",
                    "Payment Status", "Payment Method", "Payment Date", "Payment Time",
                    "Course ID", "Course Name", "Course Price"]
            table = tabulate(result, headers=head, tablefmt="fancy_grid")
            indent = textwrap.indent(table, "\t\t\t")
            print(indent)
            ques = input("\n\t\ty -> yes ✅ \n\t\tn -> No ❌ \n\t\tDo you want PDF ? ").lower()
            if ques == "y":
                create_pdf(result)
            else:
                return


def presence():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cd = input("\t\tEnter your student code : ")
    cursor.execute("SELECT student_code FROM students WHERE student_code = %s",(cd,))
    result_cd = cursor.fetchall()
    if not result_cd:
        print(Fore.RED,"\t\t\tThere is no student with this code ❌",Fore.RESET)
    else:
        cursor.execute("SELECT presencea FROM students WHERE student_code = %s",(cd,))
        result_presence = cursor.fetchall()
        presence1 = result_presence[0][0]
        head = ["Presense"]
        table = tabulate([[presence1]], headers=head, tablefmt="fancy_grid")
        indent = textwrap.indent(table, "\t\t")
        print(indent)
def create_pdf(results):
        import warnings
        warnings.filterwarnings("ignore", category=UserWarning)

        import arabic_reshaper

        from fpdf import FPDF
        from arabic_reshaper import arabic_reshaper
        from bidi.algorithm import get_display

        class PDF(FPDF):
            def header(self):
                pass

            def footer(self):
                pass

        def to_farsi(text):
            if not text:
                text = ""
            reshaped = arabic_reshaper.reshape(str(text))
            bidi_text = get_display(reshaped)
            return bidi_text

        pdf = PDF('P', 'mm', 'A4')
        pdf.add_page()
        pdf.add_font('Vazir', '', 'Vazirmatn-Regular.ttf', uni=True)
        pdf.set_font('Vazir', size=14)

        col_widths = [35, 35, 35, 35]  # کد، نام، تلفن، نام دوره، قیمت
        row_height = 10

        pdf.cell(0, 10, to_farsi("فاکتور ثبت‌نام دانش‌آموز"), ln=True, align='C')
        pdf.ln(10)

        headers = ["کد دانش‌آموز", "نام دانش‌آموز", "تلفن", "نام دوره", "قیمت"]
        col_widths = [35, 35, 35, 35, 35]

        for i, header in enumerate(headers):
            pdf.cell(col_widths[i], row_height, to_farsi(header), border=1, align='C')
        pdf.ln(row_height)


        first_row = results[0]
        student_code = first_row[0]
        student_name = first_row[1]
        student_family = first_row[2]
        student_mobile = first_row[3]
        course_name = first_row[9]
        course_price = first_row[10]

        pdf.cell(col_widths[0], row_height, to_farsi(str(student_code)), border=1, align='C')
        pdf.cell(col_widths[1], row_height, to_farsi(f"{student_name} {student_family}"), border=1, align='C')
        pdf.cell(col_widths[2], row_height, to_farsi(str(student_mobile)), border=1, align='C')
        pdf.cell(col_widths[3], row_height, to_farsi(str(course_name)), border=1, align='C')
        pdf.cell(col_widths[4], row_height, to_farsi(f"{int(course_price):,}"), border=1, align='C')
        pdf.ln(row_height)

        total_price = float(course_price)

        for row in results[1:]:
            course_name = row[9]
            course_price = row[10]

            pdf.cell(col_widths[0], row_height, "", border=1)
            pdf.cell(col_widths[1], row_height, "", border=1)
            pdf.cell(col_widths[2], row_height, "", border=1)
            pdf.cell(col_widths[3], row_height, to_farsi(str(course_name)), border=1, align='C')
            pdf.cell(col_widths[4], row_height, to_farsi(f"{int(course_price):,}"), border=1, align='C')
            pdf.ln(row_height)

            total_price += float(course_price)

        pdf.cell(col_widths[0] + col_widths[1] + col_widths[2] + col_widths[3], row_height, to_farsi("جمع کل"), border=1,
                 align='C')
        pdf.cell(col_widths[4], row_height, to_farsi(f"{int(total_price):,}"), border=1, align='C')
        pdf.ln(row_height)

        pdf.output('D:\\online school\\factor.pdf')
        print(Fore.BLUE,"\t\t\tPDF has been created : (D:\\online school\\invoice.pdf  )  ✅",Fore.RESET)


def delete_course_admin():
    conn = mysql.connector.connect(
        user='root',
        host='localhost',
        password='kaveh1387',
        database='online_school'
    )
    cd = input("\tEnter course name to delete : ")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM courses WHERE course_name = %s",(cd,))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED, "\t\tCourse not found ⚠️", Fore.RESET)
        return
    else:
        cursor.execute("DELETE FROM courses WHERE course_name = %s",(cd,))
        print(Fore.GREEN,"\t👍  Yes -> y")
        print(Fore.RED,"\t👎  No -> n",Fore.RESET)
        ans = input("\tAre you sure to delete : ").lower()
        if ans == 'y':
            print(Fore.YELLOW, "\t\tCourse has been deleted  🚮", Fore.RESET)
            conn.commit()
            conn.close()
        elif ans == 'n':
            return

def edit_name_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    course_name = input('\tEnter current course name: ')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM courses WHERE course_name = %s", (course_name,))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED,"\t\tCourse not found ⚠️",Fore.RESET)
        return
    else:
        new_name = input('\tEnter new course name: ')
        if new_name == result:
            print("\t\tA course with this name already exists ⚠️")
        else:
            cursor.execute("UPDATE courses SET course_name = %s WHERE course_name = %s  ",(new_name,course_name,))
            print(Fore.GREEN,f"\t\tCourse name changed from {course_name} to {new_name} ✅",Fore.RESET)
            conn.commit()
            conn.close()

def edit_type_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT course_name FROM courses")
    res = cursor.fetchall()
    print("\t-------------------------------------------")
    print("\t\tAvailable Courses")
    head = ["Course Name"]
    table1 = tabulate(res,headers=head,tablefmt='fancy_grid')
    indent_table1 = textwrap.indent(table1,"                      ")
    print(indent_table1)
    print("\t-------------------------------------------")
    # --------------------------------------------------------------------------
    with open('course.json' , 'r') as file:
        cou = json.load(file)
    course_name = input('\t\tEnter name of the course to edit : ').lower()
    cursor.execute("SELECT * FROM courses WHERE course_name = %s", (course_name,))
    res = cursor.fetchall()
    if not res:
        print(Fore.RED,"\t\tCourse not found ⚠️",Fore.RESET)
        return
    else:
        print("\t-------------------------------------------")
        head = ["Type's"]
        data = [["programming"],["network"],["security"],["ai"],["design"],["game"]]
        table2 = tabulate(data,headers=head,tablefmt='fancy_grid')
        indent_table2 = textwrap.indent(table2,"                      ")
        print(indent_table2)
        print("\t-------------------------------------------")
        # --------------------------------------------------------------------------
        type = input('\t\tEnter new type to edit : ')
        cursor.execute("UPDATE courses SET course_type = %s WHERE course_name = %s  ", (type, course_name,))
        print(Fore.LIGHTGREEN_EX, f'\t\t\t\ttype of the Course has been changed to {type} ✅', Fore.RESET)
        conn.commit()
        conn.close()

def edit_time_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT course_name FROM courses")
    res = cursor.fetchall()
    print("\t-------------------------------------------")
    print("\t\tAvailable Courses")
    head = ["Course Name"]
    table1 = tabulate(res,headers=head,tablefmt='fancy_grid')
    indent_table1 = textwrap.indent(table1,"                      ")
    print(indent_table1)
    print("\t-------------------------------------------")
    course_name = input('\t\tEnter name of the course to edit : ').lower()
    cursor.execute("SELECT * FROM courses WHERE course_name = %s", (course_name,))
    res = cursor.fetchall()
    if not res:
        print(Fore.RED,"\t\tCourse not found ⚠️",Fore.RESET)
        return
    else:
        time = input("\t\tEnter new time to edit (hh:mm / hh:mm) : ")
        cursor.execute("UPDATE courses SET course_time = %s WHERE course_name = %s  ", (time, course_name,))
        print(Fore.LIGHTGREEN_EX,f'\t\t\t\ttime of the Course has been changed to {time} ✅',Fore.RESET)
        conn.commit()
        conn.close()

def edit_date_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT course_name FROM courses")
    res = cursor.fetchall()
    print("\t-------------------------------------------")
    print("\t\tAvailable Courses")
    head = ["Course Name"]
    table1 = tabulate(res,headers=head,tablefmt='fancy_grid')
    indent_table1 = textwrap.indent(table1,"                      ")
    print(indent_table1)
    print("\t-------------------------------------------")
    print("\t\t⏳   s -> Change start date")
    print("\t\t🏁   e -> Change end date")
    print("\t-------------------------------------------")
    ch = input("\t\tChoose : ").lower()
    course_name = input('\t\tEnter name of the course to edit : ').lower()
    cursor.execute("SELECT * FROM courses WHERE course_name = %s", (course_name,))
    res = cursor.fetchall()
    if not res:
        print(Fore.RED, "\t\tCourse not found ⚠️", Fore.RESET)
        return
    date = input("\t\tEnter new date to edit (yyyy/mm/dd) : ")
    jdate = date.split('/')
    sal = int(jdate[0])
    mah = int(jdate[1])
    roz = int(jdate[2])
    if jdatetime.date(sal , mah , roz):

            if ch == 's':
                cursor.execute("UPDATE courses SET course_start = %s WHERE course_name = %s  ", (date, course_name,))
                print(Fore.LIGHTGREEN_EX, f'\t\t\t\tdate of the Course has been changed to {date} ✅', Fore.RESET)
                conn.commit()
                conn.close()
            elif ch == 'e':
                cursor.execute("UPDATE courses SET course_end = %s WHERE course_name = %s  ", (date, course_name,))
                print(Fore.LIGHTGREEN_EX, f'\t\t\t\tdate of the Course has been changed to {date} ✅', Fore.RESET)
                conn.commit()
                conn.close()
    else:
        print(Fore.RED,"\t\t\t\tdate is invalid ⚠️")

def edit_teacher_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    print("\t-------------------------------------------")
    print('\t\t👥  ad -> Add teacher to course')
    print('\t\t🗑️   de -> delete teacher from course')
    ch2 = input('\t\tChoose : ')
    print("\t-------------------------------------------")
    #     -----------------------------------------------------
    if ch2.lower() == 'ad':
            # ------------------------------------------------------------------------------------------------------------------
            cursor.execute("SELECT course_name FROM courses WHERE course_teacher IS NULL")
            courses_without_teacher = cursor.fetchall()

            if not courses_without_teacher:
                print(Fore.YELLOW + "\t\t\tAll courses already have teachers assigned!" + Fore.RESET)
                return
            # ------------------------------------------------------------------------------------------------------------------

            cursor.execute("SELECT teacher_code, teacher_name, teacher_family FROM teachers")
            teachers = cursor.fetchall()

            if not teachers:
                print(Fore.RED + "\t\t\tNo teachers found in database!" + Fore.RESET)
                return
            print("\t--------------------------------------------------------------------------------------")

            print("\t\t\tCourses without teachers:")
            table1 = (tabulate(courses_without_teacher, headers=['Course Name'], tablefmt='fancy_grid'))
            indent_table1 = textwrap.indent(table1,"                      ")
            print(indent_table1)
            print("\t\t\tAvailable teachers:")
            table = (tabulate(teachers, headers=['Code', 'First Name', 'Last Name'], tablefmt='fancy_grid'))
            indent_table = textwrap.indent(table,"                      ")
            print(indent_table)
            # ------------------------------------------------------------------------------------------------------------------
            print("\t--------------------------------------------------------------------------------------")

            course_name = input("\t\t\tEnter course name to add teacher to: ").strip()
            teacher_code = input("\t\t\tEnter teacher code: ").strip()
            cursor.execute("SELECT course_name FROM courses WHERE course_name = %s", (course_name,))
            if not cursor.fetchone():
                print(Fore.RED + "\t\t\t\tCourse not found!" + Fore.RESET)
                return
            # ------------------------------------------------------------------------------------------------------------------

            cursor.execute("SELECT teacher_name, teacher_family FROM teachers WHERE teacher_code = %s", (teacher_code,))
            # ------------------------------------------------------------------------------------------------------------------

            teacher_data = cursor.fetchone()
            if not teacher_data:
                print(Fore.RED + "\t\t\t\tTeacher not found!" + Fore.RESET)
                return
            # ------------------------------------------------------------------------------------------------------------------
            teacher_fullname = f"{teacher_data[0]} {teacher_data[1]}"
            confirm = input(f"\t\t\tAssign {teacher_fullname} (Code: {teacher_code}) to {course_name}? (y/n): ").lower()
            if confirm == 'y':
                cursor.execute("""
                    UPDATE courses 
                    SET course_teacher = %s 
                    WHERE course_name = %s
                """, (teacher_fullname, course_name))
                conn.commit()
                conn.close()
                print(Fore.GREEN + "\t\t\t\tTeacher assigned to course successfully!" + Fore.RESET)
                print("\t-------------------------------------------")

            else:
                print(Fore.YELLOW + "\t\t\t\tAssinging canceled." + Fore.RESET)
    # ==================================================================================================================
    elif ch2.lower() == 'de':
            cursor.execute("SELECT course_name, course_teacher FROM courses")
            courses = cursor.fetchall()
            if not courses:
                print(Fore.RED ,"\t\t\tNo courses found in database!" , Fore.RESET)
                return
            head = ['Course Name', 'Current Teacher']
            print("\t--------------------------------------------------------------------------------------")
            table = (tabulate(courses, headers=head, tablefmt='fancy_grid'))
            indent_table = textwrap.indent(table,"                      ")
            print(indent_table)
            print("\t--------------------------------------------------------------------------------------")


            course_name = input("\t\t\tEnter course name to remove teacher from: ").strip()

            cursor.execute("SELECT course_name FROM courses WHERE course_name = %s", (course_name,))
            course = cursor.fetchone()

            if not course:
                print(Fore.RED , "\t\t\t\tCourse not found!" , Fore.RESET)
                return
            print(f"\t\t\tSelected Course: {course[0]}")
            ans = input("\t\t\tAre you sure you want to remove the teacher from this course? (y/n): ").lower()

            if ans == 'y':
                cursor.execute("""
                    UPDATE courses 
                    SET course_teacher = NULL 
                    WHERE course_name = %s
                """, (course_name,))

                conn.commit()
                conn.close()
                print(Fore.GREEN,"\t\t\t\tTeacher removed from course successfully!",Fore.RESET)
            else:
                print(Fore.YELLOW,"\t\t\t\tDeleting canceled.",Fore.RESET)

def edit_price_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT course_name FROM courses ")
    courses = cursor.fetchall()
    print("\t-------------------------------------------")
    head = ["Course Name"]
    table = tabulate(courses,headers=head,tablefmt="fancy_grid")
    indent_table = textwrap.indent(table,"                      ")
    print(indent_table)
    print("\t-------------------------------------------")
    course_name = input('\tEnter name of the course to edit : ').lower()
    cursor.execute("SELECT course_name FROM courses WHERE course_name = %s",(course_name,))
    result = cursor.fetchall()
    if  not result:
       print(Fore.RED,"\t\t\t\tThere's no course with this name 🚫",Fore.RESET)
       return
    else:
        p = input('\tEnter price to edit : ')
        if p.isdigit():
            cursor.execute("UPDATE courses SET course_price = %s WHERE course_name = %s",(p,course_name,))
            conn.commit()
            conn.close()
            print(Fore.LIGHTGREEN_EX,f'\t\t\t\tPrice of {course_name} has been changed 💵✅',Fore.RESET)

        else:
            print(Fore.RED,'\t\t\t\tPlease enter correct amount 🚫',Fore.RESET)

def show_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT course_name FROM courses")
    res = cursor.fetchall()
    print("\t\tAvailable Courses")
    head = ["Course Name"]
    table1 = tabulate(res,headers=head,tablefmt='fancy_grid')
    indent_table1 = textwrap.indent(table1,"                      ")
    print(indent_table1)
    # -----------------------------------------------------
    course_name = input("\t\tEnter course name to search : ")
    cursor.execute("SELECT * FROM courses WHERE course_name = %s",(course_name,))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED,"\t\tThere's no course with this name 🚫",Fore.RESET)
    else:
        print("\t----------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        headers = ["Course Name","Course Type","Course Time","Course Start","Course End","Course Price","Course Teacher","Course Students"]
        table = tabulate(result,headers=headers,tablefmt="fancy_grid")
        indent_table = textwrap.indent(table,"                      ")
        print(indent_table)
        print("\t----------------------------------------------------------------------------------------------------------------------------------------------------------------------------")


    # with open('course.json' , 'r') as file:
    #     cou = json.load(file) 
    #     print("\tCourses:" , list(cou.keys()))
    #     course_name = input('\tEnter name of the course to show : ').lower()
    #     print(f'\t\t\t\t- {cou[course_name]}')

def calendar_student():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    print("\t\t<\>    p -> Programming")
    print("\t\t🛜     n -> Network")
    print("\t\t🔐     s -> Security")
    print("\t\t🎮     g -> Game making")
    print("\t\t🤖     a -> AI")
    print("\t\t🖼️     d -> Design")
    ch = input("\t\tChoose : ").lower()
    if ch == 'p':
        course_type = 'programming'
        cursor = conn.cursor()
        cursor.execute("SELECT course_name ,  course_type , course_time , course_start , course_end , course_price , course_teacher FROM courses WHERE course_type = %s",(course_type,))
        result_calendar = cursor.fetchall()
        head = ["Course Name","Course Type","Course Time","Start Date","End Date","Course Price","Course Teacher"]
        tabel = tabulate(result_calendar,headers=head,tablefmt="fancy_grid")
        indent_tabel = textwrap.indent(tabel,"\t\t\t")
        print(indent_tabel)
    elif ch == 'n':
        course_type = 'network'
        cursor = conn.cursor()
        cursor.execute("SELECT course_name ,  course_type , course_time , course_start , course_end , course_price , course_teacher FROM courses WHERE course_type = %s",(course_type,))
        result_calendar = cursor.fetchall()
        head = ["Course Name","Course Type","Course Time","Start Date","End Date","Course Price","Course Teacher"]
        tabel = tabulate(result_calendar,headers=head,tablefmt="fancy_grid")
        indent_tabel = textwrap.indent(tabel,"\t\t\t")
        print(indent_tabel)
    elif ch == 's':
        course_type = 'security'
        cursor = conn.cursor()
        cursor.execute("SELECT course_name ,  course_type , course_time , course_start , course_end , course_price , course_teacher FROM courses WHERE course_type = %s",(course_type,))
        result_calendar = cursor.fetchall()
        head = ["Course Name","Course Type","Course Time","Start Date","End Date","Course Price","Course Teacher"]
        tabel = tabulate(result_calendar,headers=head,tablefmt="fancy_grid")
        indent_tabel = textwrap.indent(tabel,"\t\t\t")
        print(indent_tabel)
    elif ch == 'g':
        course_type = 'game'
        cursor = conn.cursor()
        cursor.execute("SELECT course_name ,  course_type , course_time , course_start , course_end , course_price , course_teacher FROM courses WHERE course_type = %s",(course_type,))
        result_calendar = cursor.fetchall()
        head = ["Course Name","Course Type","Course Time","Start Date","End Date","Course Price","Course Teacher"]
        tabel = tabulate(result_calendar,headers=head,tablefmt="fancy_grid")
        indent_tabel = textwrap.indent(tabel,"\t\t\t")
        print(indent_tabel)
    elif ch == 'a':
        course_type = 'ai'
        cursor = conn.cursor()
        cursor.execute("SELECT course_name ,  course_type , course_time , course_start , course_end , course_price , course_teacher FROM courses WHERE course_type = %s",(course_type,))
        result_calendar = cursor.fetchall()
        head = ["Course Name","Course Type","Course Time","Start Date","End Date","Course Price","Course Teacher"]
        tabel = tabulate(result_calendar,headers=head,tablefmt="fancy_grid")
        indent_tabel = textwrap.indent(tabel,"\t\t\t")
        print(indent_tabel)
    elif ch == 'd':
        course_type = 'desing'
        cursor = conn.cursor()
        cursor.execute("SELECT course_name ,  course_type , course_time , course_start , course_end , course_price , course_teacher FROM courses WHERE course_type = %s",(course_type,))
        result_calendar = cursor.fetchall()
        head = ["Course Name","Course Type","Course Time","Start Date","End Date","Course Price","Course Teacher"]
        tabel = tabulate(result_calendar,headers=head,tablefmt="fancy_grid")
        indent_tabel = textwrap.indent(tabel,"\t\t\t")
        print(indent_tabel)
    else:
        print(Fore.RED,"\t\t\tSorry we dont have this course available ❌",Fore.RESET)


# ==================================================================student==============================================================================
def menu_courses_student():
    while True:
        print(Style.BRIGHT,"\t-------------------------------------------")
        print(Fore.LIGHTBLUE_EX,"\t\t🔎   s -> Search course's")
        print('\t\t🖱️    f -> Familiarity with computers')
        print('\t\t</>    p -> Programming and development')
        print('\t\t🔐    n -> Network and Security')
        print('\t\t🎨    d -> Design and graphics')
        print('\t\t🕹️    g -> Game making')
        print("\t\t❌    x -> Back to Main menu",Fore.RESET)
        print(Style.BRIGHT,"\t-------------------------------------------")
        ch = input('\t\tChoose : ')
        if ch.lower() == 'f':
            menu_computer()
        elif ch.lower() == 'p':
            menu_programming()
        elif ch.lower() == 'n':
            menu_network()

        elif ch.lower() == 'd':
            menu_edit()
        elif ch.lower() == 'g':
            menu_game()
        elif ch.lower() == 's':
            search_course()
        elif ch.lower() == 'x':
            break

def search_course():
    conn = mysql.connector.connect(
        user='root',
        host='localhost',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    se = input("\t\t\tEnter course name: ").lower()
    cursor.execute("SELECT course_name FROM courses WHERE course_name = %s",(se,))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED,"\t\t\t\tThere's no course with this name ❌",Fore.RESET)
    else:
        cursor.execute("SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = %s",(se,))
        course = cursor.fetchone()
        print(f'\t\tCourse found 👇')
        head = ["Course Name","Course Type","Start Date","End Date","Course Price","Course Teacher","Presence"]
        table = tabulate([course],headers=head,tablefmt="fancy_grid")
        indent = textwrap.indent(table,"\t\t\t\t")
        print(indent)
        ask = input(f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
        if ask == 'y':
            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
            cd = input("\t\t\tEnter your student code : ").lower()
            cursor.execute("SELECT student_code FROM students WHERE student_code = %s",(cd,))
            result = cursor.fetchone()
            # ------------------------------------------
            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s",(cd,))
            exist_cart = cursor.fetchall()
            if exist_cart[0] is None and course_cart in exist_cart[0]:
                print(Fore.YELLOW,"\t\t\t\tCourse is already in your cart ⚠️",Fore.RESET)
                return

            # ------------------------------------------

            if result[0] is None:
                print(Fore.RED,"\t\t\t\tThere's no students with this code ❌",Fore.RESET)
            else:
                cursor.execute("UPDATE students SET shopping_cart = CONCAT(shopping_cart,%s) WHERE student_code = %s",(" | " + course_cart, cd))
                conn.commit()
                print(Fore.GREEN,"\t\t\t\tSuccessfully added to your cart ✅",Fore.RESET)


def menu_computer():
                conn = mysql.connector.connect(
                    user='root',
                    host='localhost',
                    password='kaveh1387',
                    database='online_school'
                )
                cursor = conn.cursor()
                print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t🖥️  Computer Learning',Fore.RESET)
                print('\t\t\t💠 i -> 🖨️  ICDL')
                print('\t\t\t💠 t -> ⌨️  Ten-finger typing')
                print('\t\t\t💠 s -> 🔍  Search')
                print("\t\t\t❌ x -> Back to Course's menu")
                ch = input("\t\t\tChoose : ")
                with open('course.json' , 'r') as file:
                    cou = json.load(file)

                    if ch.lower() == 'i':
                        cursor.execute("SELECT course_name FROM courses WHERE course_name = 'icdl'")
                        result = cursor.fetchall()
                        if not result:
                            print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',Fore.RESET)
                        else:
                            cursor.execute(
                                "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'icdl'",)
                            course = cursor.fetchone()
                            print(f'\t\tCourse found 👇')
                            head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                    "Course Teacher", "Presence"]
                            table = tabulate([course], headers=head, tablefmt="fancy_grid")
                            indent = textwrap.indent(table, "\t\t\t\t")
                            print(indent)
                            ask = input(
                                f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                            if ask == 'y':
                                course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                                cd = input("\t\t\tEnter your student code : ").lower()
                                cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                                result = cursor.fetchone()
                                # ------------------------------------------
                                cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                                exist_cart = cursor.fetchall()
                                if exist_cart[0] is None and course_cart in exist_cart[0]:
                                    print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                    return

                    elif ch.lower() == 't':
                        cursor.execute("SELECT course_name FROM courses WHERE course_name = 'type'")
                        result = cursor.fetchall()
                        if not result:
                            print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',Fore.RESET)
                        else:
                            cursor.execute(
                                "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'type'",)
                            course = cursor.fetchone()
                            print(f'\t\tCourse found 👇')
                            head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                    "Course Teacher", "Presence"]
                            table = tabulate([course], headers=head, tablefmt="fancy_grid")
                            indent = textwrap.indent(table, "\t\t\t\t")
                            print(indent)
                            ask = input(
                                f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                            if ask == 'y':
                                course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                                cd = input("\t\t\tEnter your student code : ").lower()
                                cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                                result = cursor.fetchone()
                                # ------------------------------------------
                                cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                                exist_cart = cursor.fetchall()
                                if exist_cart[0] is None and course_cart in exist_cart[0]:
                                    print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                    return
                    elif ch.lower() == 's':
                        search_course()
                    elif ch.lower() == 'x':
                        return

def menu_programming():
                conn = mysql.connector.connect(
                    user='root',
                    host='localhost',
                    password='kaveh1387',
                    database='online_school'
                )
                cursor = conn.cursor()
                print(Style.BRIGHT,"\t-------------------------------------------")
                print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t</> Back End Programming',Fore.RESET)
                print('\t\t\t💠 py -> 🐍 Python')
                print('\t\t\t💠 j  -> ☕ Java')
                print('\t\t\t💠 c  -> #️⃣  C#')
                print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t🌐 FrontEnd,Web Development',Fore.RESET)
                print('\t\t\t💠 h  -> 💻 HTML, CSS')
                print('\t\t📲 Android  Development')
                print('\t\t\t💠 k  -> 📲 Kotlin')
                print('\t\t\t💠 s  -> 📲 Swift')
                print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t🗃️  Database',Fore.RESET)
                print('\t\t\t💠 sq -> 🔗 MySQL')
                print('\t\t\t💠 mo -> 🛢️ MongoDB')
                print('\t\t\t💠 se -> 🔍  Search')
                print("\t\t\t❌ x -> Back to Course's  menu")
                print(Style.BRIGHT,"\t-------------------------------------------")
                with open('course.json' , 'r') as file:
                    cou = json.load(file)
                ch = input("\t\t\tChoose : ")

                if ch.lower() == 'py':
                        cursor.execute("SELECT course_name FROM courses WHERE course_name = 'python' OR course_name = 'python_advance'")
                        result = cursor.fetchall()
                        if not result:
                            print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',Fore.RESET)
                        else:
                            cursor.execute(
                                "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'python' OR course_name = 'python_advance'",)
                            course = cursor.fetchone()
                            print(f'\t\tCourse found 👇')
                            head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                    "Course Teacher", "Presence"]
                            table = tabulate([course], headers=head, tablefmt="fancy_grid")
                            indent = textwrap.indent(table, "\t\t\t\t")
                            print(indent)
                            ask = input(
                                f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                            if ask == 'y':
                                course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                                cd = input("\t\t\tEnter your student code : ").lower()
                                cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                                result = cursor.fetchone()
                                # ------------------------------------------
                                cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                                exist_cart = cursor.fetchall()
                                if exist_cart[0] is None and course_cart in exist_cart[0]:
                                    print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                    return

                        # ----------------------------------------------------------
                elif ch.lower() == 'j':
                    cursor.execute("SELECT course_name FROM courses WHERE course_name = 'java'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'java'", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                        # ----------------------------------------------------------
                elif ch.lower() == 'c':
                    cursor.execute("SELECT course_name FROM courses WHERE course_name = 'c#' OR course_name = 'csharp'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'c#' OR course_name = 'csharp'", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                        # ----------------------------------------------------------
                elif ch.lower() == 'h':
                    cursor.execute("SELECT course_name FROM courses WHERE course_name = 'htmlcss'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'htmlcss' ", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                        # ----------------------------------------------------------
                elif ch.lower() == 'k':
                    cursor.execute("SELECT course_name FROM courses WHERE course_name = 'kotlin'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'kotlin' ", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                        # ----------------------------------------------------------
                elif ch.lower() == 's':
                    cursor.execute("SELECT course_name FROM courses WHERE course_name = 'swift'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'swift' ", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                        # ----------------------------------------------------------
                elif ch.lower() == 'sq':
                    cursor.execute("SELECT course_name FROM courses WHERE course_name = 'mysql' OR  course_name = 'sql'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'mysql' OR course_name = 'sql'", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                        # ----------------------------------------------------------
                elif ch.lower() == 'mo':
                    cursor.execute(
                        "SELECT course_name FROM courses WHERE course_name = 'mongodb'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'mongodb'", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return

                elif ch.lower() == 'se':
                    search_course()
                elif ch.lower() == 'x':
                      return

def menu_network():
                conn = mysql.connector.connect(
                    host='localhost',
                    user='root',
                    password='kaveh1387',
                    database='online_school'

                )
                cursor = conn.cursor()
                print(Style.BRIGHT,"\t-------------------------------------------")
                print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t🔐 Network,Security',Fore.RESET)
                print('\t\t\t💠 net -> ☁️   +Network')
                print('\t\t\t💠 sec -> 🔒  Cyber Security')
                print('\t\t\t💠 s -> 🔍  Search')
                print("\t\t\t❌ x -> Back to Course's  menu")
                print(Style.BRIGHT,"\t-------------------------------------------")
                ch = input("\t\t\tChoose : ")
                with open('course.json' , 'r') as file:
                    cou = json.load(file)

                if ch.lower() == 'net':
                    cursor.execute(
                        "SELECT course_name FROM courses WHERE course_name = 'network' OR course_name = 'network+'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'network' OR course_name = 'network+'", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                    # -----------------------------------------------------------------------------------
                elif ch.lower() == 'sec':
                    cursor.execute(
                        "SELECT course_name FROM courses WHERE course_name = 'security'")
                    result = cursor.fetchall()
                    if not result:
                        print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                              Fore.RESET)
                    else:
                        cursor.execute(
                            "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'security'", )
                        course = cursor.fetchone()
                        print(f'\t\tCourse found 👇')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate([course], headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t\t")
                        print(indent)
                        ask = input(
                            f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
                        if ask == 'y':
                            course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                            cd = input("\t\t\tEnter your student code : ").lower()
                            cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                            result = cursor.fetchone()
                            # ------------------------------------------
                            cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                            exist_cart = cursor.fetchall()
                            if exist_cart[0] is None and course_cart in exist_cart[0]:
                                print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                                return
                    # -----------------------------------------------------------------------------------
                elif ch.lower() == 's':
                    search_course()
                    # -----------------------------------------------------------------------------------
                elif ch.lower() == 'x':
                    return



def menu_edit():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'

    )
    cursor = conn.cursor()
    print(Style.BRIGHT,"\t-------------------------------------------")
    print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t🎬 Design,Editing',Fore.RESET)
    print('\t\t\t💠u - >🎨 UI/UX')
    print('\t\t\t💠p -> 🖼️  Photoshop')
    print('\t\t\t💠i -> 🖌️  Illustrator')
    print('\t\t\t💠 s -> 🔍  Search')
    print("\t\t\t❌ x -> Back to Course's  menu")
    print(Style.BRIGHT,"\t-------------------------------------------")
    ch = input("\t\t\tChoose : ")

    if ch.lower() == 'u':
        cursor.execute(
            "SELECT course_name FROM courses WHERE course_name = 'ui/ux' OR course_name = 'ui' OR course_name = 'ux'")
        result = cursor.fetchall()
        if not result:
            print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                  Fore.RESET)
        else:
            cursor.execute(
                "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'ui/ux' OR course_name = 'ui' OR course_name = 'ux'", )
            course = cursor.fetchone()
            print(f'\t\tCourse found 👇')
            head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                    "Course Teacher", "Presence"]
            table = tabulate([course], headers=head, tablefmt="fancy_grid")
            indent = textwrap.indent(table, "\t\t\t\t")
            print(indent)
            ask = input(
                f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
            if ask == 'y':
                course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                cd = input("\t\t\tEnter your student code : ").lower()
                cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                result = cursor.fetchone()
                # ------------------------------------------
                cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                exist_cart = cursor.fetchall()
                if exist_cart[0] is None and course_cart in exist_cart[0]:
                    print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                    return
    # ------------------------------------------------------------------------------------------------
    elif ch.lower() == 'p':

        cursor.execute(
            "SELECT course_name FROM courses WHERE course_name = 'photoshop'")
        result = cursor.fetchall()
        if not result:
            print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                  Fore.RESET)
        else:
            cursor.execute(
                "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'photoshop'", )
            course = cursor.fetchone()
            print(f'\t\tCourse found 👇')
            head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                    "Course Teacher", "Presence"]
            table = tabulate([course], headers=head, tablefmt="fancy_grid")
            indent = textwrap.indent(table, "\t\t\t\t")
            print(indent)
            ask = input(
                f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
            if ask == 'y':
                course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                cd = input("\t\t\tEnter your student code : ").lower()
                cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                result = cursor.fetchone()
                # ------------------------------------------
                cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                exist_cart = cursor.fetchall()
                if exist_cart[0] is None and course_cart in exist_cart[0]:
                    print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                    return
    # ------------------------------------------------------------------------------------------------
    elif ch.lower() == 'i':

        cursor.execute(
            "SELECT course_name FROM courses WHERE course_name = 'illustrator'")
        result = cursor.fetchall()
        if not result:
            print(Fore.RED, '\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫',
                  Fore.RESET)
        else:
            cursor.execute(
                "SELECT course_name , course_type , course_start , course_end , course_price , course_teacher , presence  FROM courses WHERE course_name = 'illustrator'", )
            course = cursor.fetchone()
            print(f'\t\tCourse found 👇')
            head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                    "Course Teacher", "Presence"]
            table = tabulate([course], headers=head, tablefmt="fancy_grid")
            indent = textwrap.indent(table, "\t\t\t\t")
            print(indent)
            ask = input(
                f'\n\t\t\t🛒  y -> Yes add to cart \n\t\t\t❌  n -> No return \n\t\t\tDo you want to add to cart ? ').lower()
            if ask == 'y':
                course_cart = f"{course[0]} = {course[1]} , {course[4]} , {course[5]} , {course[6]}"
                cd = input("\t\t\tEnter your student code : ").lower()
                cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
                result = cursor.fetchone()
                # ------------------------------------------
                cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
                exist_cart = cursor.fetchall()
                if exist_cart[0] is None and course_cart in exist_cart[0]:
                    print(Fore.YELLOW, "\t\t\t\tCourse is already in your cart ⚠️", Fore.RESET)
                    return
    # ------------------------------------------------------------------------------------------------
    elif ch.lower() == 's':
                search_course()

def shopping_cart():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cd = input("\t\t\tEnter your student code :  ")

    cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
    exist_student = cursor.fetchall()
    if not exist_student:
        print(Fore.RED, "\t\t\t\tThe student code is invalid ❌", Fore.RESET)
    else:
        cursor.execute("SELECT shopping_cart FROM students WHERE student_code = %s", (cd,))
        cart = cursor.fetchone()

        if cart is None or cart[0] is None or cart[0].strip() == "":
            print(Fore.RED, '\t\t\tYour cart is empty 🛒', Fore.RESET)
        else:
            temp = cart[0].split('=')
            if len(temp) < 2:
                print(Fore.RED, '\t\tInvalid cart format!', Fore.RESET)
            else:
                course_name = temp[0].split("|")
                if len(course_name) < 2:
                    print(Fore.RED, '\t\tInvalid course name ❌', Fore.RESET)
                else:
                    search = course_name[1].strip()
                    cursor.execute(
                        "SELECT course_name, course_type, course_start, course_end, course_price, course_teacher, presence FROM courses WHERE course_name = %s",
                        (search,))
                    course = cursor.fetchall()

                    if not course:
                        print(Fore.RED, "\t\tNo courses found matching the cart!", Fore.RESET)
                    else:
                        print("\t\tYour Cart 👇 ")
                        print(
                            '\t====================================================================================================')
                        head = ["Course Name", "Course Type", "Start Date", "End Date", "Course Price",
                                "Course Teacher", "Presence"]
                        table = tabulate(course, headers=head, tablefmt="fancy_grid")
                        indent = textwrap.indent(table, "\t\t\t")
                        print(indent)
                        print(
                            '\t====================================================================================================')
                        ans = input(
                            f"\t\t\t💵  p -> purchase \n\t\t\t❌  n -> Exit to menu {Fore.RESET}\n\t\t\tDo you want to purchase : ").lower()
                        if ans == 'p':
                            pay = input("\t\t\tEnter your Credit card : ")

                            sum = 0
                            for i in range(len(pay)):
                                digit = int(pay[i])
                                if (i + 1) % 2 == 0:
                                    total = digit * 1
                                else:
                                    total = digit * 2
                                if total > 9:
                                    total -= 9
                                sum += total
                            if sum % 10 == 0:
                                print('\t==================================================')
                                if pay[0:6] in data.banks.keys():
                                    print(f'\t\t\t- {data.banks[pay[0:6]]}')
                                    print(Fore.GREEN, '\t\t\tCredit card is valid ✅', Fore.RESET)
                                    # -----------------------------------------------------------------------------
                                    cursor.execute("SELECT course_name, course_type, course_start, course_end, course_price, course_teacher, presence FROM courses WHERE course_name = %s",(search,))
                                    course_detail = cursor.fetchone()
                                    # -----------------------------------------------------------------------------
                                    paid = f"{course_detail[0]} : {course_detail[2]} , {course_detail[3]} : {course_detail[4]} , {course_detail[5]}  = Paid"
                                    cursor.execute("UPDATE students SET orders = CONCAT(orders,%s) WHERE student_code = %s",(" | " + paid, cd))
                                    cursor.execute("UPDATE students SET shopping_cart = %s WHERE student_code = %s",("", cd))
                                    # -----------------------------------------------------------------------------
                                    cursor.execute("SELECT student_code  FROM students WHERE student_code = %s", (cd,))
                                    student_data = cursor.fetchone()
                                    payment_status = "Paid"
                                    payment_method = "Online"
                                    payment_date = jdatetime.date.today().strftime("%Y-%m-%d")
                                    now = jdatetime.datetime.now()
                                    payment_time = now.strftime('%H:%M:%S')
                                    cursor.execute("SELECT course_id FROM courses WHERE course_name = %s",(search,))
                                    course_id = cursor.fetchone()
                                    cursor.execute("""
                                        INSERT shopping_cart(
                                        student_code,
                                         payment_status,
                                            payment_method,
                                            payment_date,
                                            payment_time,
                                            course_id)
                                        VALUES(%s , %s , %s , %s , %s , %s)
                                    """, (student_data[0],payment_status, payment_method, payment_date, payment_time, course_id[0]))
                                    conn.commit()

                                    # ========================================================================
                                    cursor.execute(""" SELECT s.student_code,
                                                                s.student_name,
                                                                s.student_family,
                                                                s.student_mobile_number,
                                                                sc.payment_status,
                                                                sc.payment_method,
                                                                sc.payment_date,
                                                                sc.payment_time,
                                                                c.course_id,
                                                                c.course_name,c.course_price FROM shopping_cart sc JOIN students s ON sc.student_code = s.student_code JOIN courses c ON sc.course_id = c.course_id WHERE sc.student_code = %s;""",
                                                   (student_data[0],))
                                    result = cursor.fetchall()
                                    create_pdf(result)
                                    conn.commit()
                                    search = course_name[1].strip()
                                    cursor.execute(
                                        "SELECT  course_teacher FROM courses WHERE course_name = %s",
                                        (search,))
                                    exist_name = cursor.fetchall()
                                    teacher = exist_name[0][0].split(" ")
                                    teacher_name = teacher[0]
                                    teacher_family = teacher[1]

                                    cursor.execute("SELECT student_code , student_name , student_family FROM students WHERE student_code = %s",(cd,))
                                    result_student = cursor.fetchone()
                                    student_info = f"{result_student[0]} : {result_student[1]} {result_student[2]}"
                                    cursor.execute("SELECT employee_code FROM employees WHERE employee_name = %s AND employee_family  = %s AND employee_semat = 'teacher' ",(teacher_name,teacher_family))
                                    teacher_code = cursor.fetchone()
                                    cursor.execute("UPDATE teachers SET teacher_students = CONCAT(teacher_students , %s) WHERE teacher_code = %s ",("," + student_info,teacher_code[0]))
                                    conn.commit()
                                    print(Fore.GREEN, '\t\t\t\tCourse has been bought successfully ✅', Fore.RESET)
                                    print('\t==================================================')


                            else:
                                cursor.execute(
                                    "SELECT course_name, course_type, course_start, course_end, course_price, course_teacher, presence FROM courses WHERE course_name = %s",
                                    (search,))
                                course_detail = cursor.fetchone()
                                not_paid = f"{course_detail[0]} : {course_detail[2]} , {course_detail[3]} : {course_detail[4]} , {course_detail[5]}  = Not Paid"
                                cursor.execute(
                                    "UPDATE students SET orders = CONCAT(orders,%s) WHERE student_code = %s",
                                    (" | " + not_paid, cd))
                                conn.commit()
                                print(Fore.RED, '\t\t\t\tThere was a problem in purchase please try again ❌',
                                      Fore.RESET)
                                print(Fore.RED, '\t\t\t\tInvalid credit card number ❌', Fore.RESET)
                        else:
                            print("\t\t\tExiting to menu...")


def your_course():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cd = input("\tEnter your student code to show your courses : ")
    cursor.execute("SElECT student_code FROM students WHERE student_code = %s ",(cd,))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED,"\t\tThere's no student with this info ❌",Fore.RESET)
    else:
        cursor.execute("SELECT classes FROM students WHERE student_code = %s ",(cd,))
        courses_classes = cursor.fetchone()
        if courses_classes[0] is None:
            print(Fore.RED + "\t\tThere's no courses or classes registered ❌" + Fore.RESET)
        else:
            table = tabulate([courses_classes], headers=["Student Courses/Classes"], tablefmt="fancy_grid")
            indent = textwrap.indent(table, '\t\t')
            print("\t\tYour Course's and Class'es 👇")
            print(indent)

def grade():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="kaveh1387",
        database="online_school"
    )
    cursor = conn.cursor()
    cd = (input('\t\tEnter your student code : '))
    cursor.execute("SELECT student_code FROM students WHERE student_code = %s",(cd,))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED,"\t\tThere's no Account with this Info 🚫",Fore.RESET)
    else:
        cursor.execute("SELECT grades FROM students WHERE student_code = %s", (cd,))
        grade = cursor.fetchone()
        if not grade[0]:
                print(Fore.RED,"\t\t\tThere's no score to show ❌",Fore.RESET)
        else:
            head = ["Student Grades"]
            tabel = tabulate([grade], headers=head, tablefmt="fancy_grid")
            indent = textwrap.indent(tabel, "\t\t\t\t")
            print(indent)

def menu_game():
    print(Style.BRIGHT,"\t-------------------------------------------")
    print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t\t🪀 Game making',Fore.RESET)
    print('\t\t\t💠 uni -> 🎮 Unity')
    print('\t\t\t💠 unr -> 🕹️  Unreal Engine')
    print('\t\t\t💠 b ->   👾 Blender')
    print('\t\t\t💠 s -> 🔍  Search')
    print("\t\t\t❌ x -> Back to Course's  menu")
    print(Style.BRIGHT,"\t-------------------------------------------")
    ch = input("\t\t\tChoose : ")
    for i in data.courses:
        if ch.lower() == 'uni':
            if "unity" not in i.keys():
                print('\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫')
            else:
                print(f"\t\t\t\tCourse's found : {i['unity']}")
                ans = input("\t\t\t\t📦 ad -> Add to Cart \n\t\t\t\tChoose : ")
                if ans == 'ad':
                    x.sabad_kharid.append(i['mongodb'])
                    print(Fore.LIGHTGREEN_EX,"\t\t\t\t\tCourse has been added to your cart successfully ✅",Fore.RESET)
        # ------------------------------------------------------------------------------------------------
        elif ch.lower() == 'unr':
            if "unreal_engine" not in  i.keys():
                print('\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫')
            else:
                print(f"\t\t\t\tCourse's found : {i['unreal_engine']}")
                ans = input("\t\t\t\t📦 ad -> Add to Cart \n\t\t\t\tChoose : ")
                if ans == 'ad':
                    x.sabad_kharid.append(i['mongodb'])
                    print(Fore.LIGHTGREEN_EX,"\t\t\t\t\tCourse has been added to your cart successfully ✅",Fore.RESET)
        # ------------------------------------------------------------------------------------------------
        elif ch.lower() == 'b':
            if "blender" not in  i.keys():
                print('\t\t\t\tWe are sorry, we do not have the course you are looking for 🚫')
            else:
                print(f"\t\t\t\tCourse's found : {i['blender']}")
                ans = input("\t\t\t\t📦 ad -> Add to Cart \n\t\t\t\tChoose : ")
                if ans == 'ad':
                    x.sabad_kharid.append(i['mongodb'])
                    print(Fore.LIGHTGREEN_EX,"\t\t\t\t\tCourse has been added to your cart successfully ✅",Fore.RESET)
        # ------------------------------------------------------------------------------------------------
        elif ch.lower() == 's':
            search_course()
        # ---------------------
        if ch.lower() == 'x':
            break

def edit_account_student():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="kaveh1387",
        database="online_school"
    )
    cursor = conn.cursor()
    cd = (input("\tEnter your code to access to account : "))
    cursor.execute("SELECT student_code FROM students WHERE student_code = %s",(cd,))
    exist_student = cursor.fetchall()
    if not exist_student:
            print(Fore.RED,'\t\tThere is no student with this code ⛔',Fore.RESET)
    else:
        print("\t-------------------------------------------",Fore.LIGHTMAGENTA_EX)
        print(Style.BRIGHT,'\t🖋️  en -> Edit Name')
        print(Style.BRIGHT,'\t👁️  sc -> See your account Details')
        print('\t🖋️  ef -> Edit Family')
        print('\t🖋️  em -> Edit Mobile number')
        print('\t🔑  pe -> Edit password')
        print('\t❌  x -> Back to main menu',)
        print(Fore.RESET,"\t-------------------------------------------")
        ch = input("\tChoose : ")
        if ch.lower() == 'en':
            n = input("\tEnter new name to edit : ")
            if n.isalpha() and len(n) >=3:
                cursor.execute("UPDATE students SET student_name = %s WHERE student_code = %s",(n,cd))
                conn.commit()
                print(Fore.LIGHTGREEN_EX,f'\t\tName has been edited 📝',Fore.RESET)
            else:
                print(Fore.RED,'\t\t There is a problem with the name entered ❌',Fore.RESET)
        elif ch.lower() == 'sc':
            cursor.execute("SELECT student_name , student_family , student_mobile_number , student_password FROM students WHERE student_code = %s",(cd,))
            result = cursor.fetchone()
            head = ["Your Name" , "Your Family" , "Your Mobile Number" , "Your Password"]
            table = tabulate([result], headers=head, tablefmt="fancy_grid")
            indent = textwrap.indent(table, "\t\t\t")
            print(indent)
        elif ch.lower() == 'ef':
            f = input("\tEnter new family to edit : ")
            if f.isalpha() and len(f) >= 3:
                cursor.execute("UPDATE students SET student_family = %s WHERE student_code = %s", (f, cd))
                conn.commit()
                print(Fore.LIGHTGREEN_EX, f'\t\tFamily has been edited 📝',Fore.RESET)
            else:
                print(Fore.RED,'\t\t There is a problem with the Family entered ❌', Fore.RESET)

        elif ch.lower() == 'em':
            m = input("\tEnter new mobile number to edit : ")
            if m.isdigit() and len(m) == 11:
                cursor.execute("UPDATE students SET student_mobile_number = %s WHERE student_code = %s", (m, cd))
                conn.commit()
                print(Fore.LIGHTGREEN_EX, f'\t\tMobile number has been edited 📝', Fore.RESET)
            else:
                print(Fore.RED, '\t\t There is a problem with the Mobile number entered ❌', Fore.RESET)


        elif ch.lower() == 'pe':
            p = input("\tEnter new password to edit : ")
            if p.isalnum() and len(p) > 3 or p.isdigit():
                cursor.execute("UPDATE students SET student_password = %s WHERE student_code = %s", (p, cd))
                conn.commit()
                print(Fore.LIGHTGREEN_EX, f'\t\tPassword has been edited 📝', Fore.RESET)
            else:
                print(Fore.RED, '\t\t There is a problem with the Mobile number entered ❌', Fore.RESET)


def menu_student():
    while True:
        print(Style.BRIGHT,"\t-------------------------------------------")
        print(Fore.MAGENTA,"\t📚    cl -> Class'es and your Course's")
        print("\t🧾    o  -> My Order's and factor")
        print("\t👤    ac -> Account")
        print("\t🛒    sh  -> shopping cart")
        print("\t📅    ec  -> Education calendar")
        print("\t🎓    c  -> Course's")
        print("\t🗨️    cm  -> Comment's")
        print("\t🔔    p  -> My presence")
        print("\t📊    g  -> My Grade's")
        print("\t❌    x  -> Back to start menu",colorama.Fore.RESET)
        print("\t-------------------------------------------")
        ch = input("\tChoose : ")
        if ch.lower() == 'c':
            menu_courses_student()
        elif ch.lower() == 'ac':
            edit_account_student()
        elif ch.lower() == 'sh':
            shopping_cart()
        elif ch.lower() == 'cl':
            your_course()
        elif ch.lower() == 'g':
            grade()
        elif ch.lower() == 'x':
            break
        elif ch.lower() == 'cm':
            comment()
        elif ch.lower() == 'ec':
            calendar_student()
        elif ch.lower() == 'o':
            my_order_factor()
        elif ch.lower() == 'p':
            presence()

# ==================================================================admin==============================================================================
def main_Admin_menu():
    while True:
        print("\t-------------------------------------------")
        print(colorama.Fore.YELLOW,"\t📚 Student Management")
        print(colorama.Fore.CYAN,"\t👩‍🎓      as -> Add student")
        print("\t🗑️      ds -> Delete student")
        print("\t📝      es -> Edit student")
        print(colorama.Fore.YELLOW,"\t👨‍💼 Employee Management")
        print(colorama.Fore.CYAN,"\t👩‍💼      ae -> Add Employee")
        print("\t🗑️      de -> Delete Employee")
        print("\t📝      ee -> Edit Employee")
        print("\t🎥      co -> See/Add Course's ")
        print("\t🔎      se -> search ")
        print("\t📅      ca -> Education calendar ")
        print("\t❌      x -> Back to start menu",Style.RESET_ALL)
        print("\t-------------------------------------------")


        ch = input("\tChoose : ").lower()
        if ch == 'as':
            as_student()
        elif ch == 'ds':
            ds_student()
        elif ch == 'es':
            es_student()
        elif ch == 'x':
            break
        # -----------------employee-------------------------
        elif ch == 'ae':
            ae_employee()
        elif ch == 'de':
             de_employee()
        elif ch == 'ee':
             ee_employee()
        # elif ch == 'le':
        #     le_employee()
        elif ch == 'co':
            course_admin()
        elif ch == 'se':
            search_admin()
        elif ch == 'ca':
            calendar()

def edit_course_admin():

            # ========================================================================
    while True:
            print(Style.BRIGHT,"\t-------------------------------------------")
            print(Fore.LIGHTBLUE_EX,'\t\t✒️   cn -> Edit course name')
            print('\t\t📚  ct -> Edit course type')
            print('\t\t⏰  ci -> Edit course time')
            print('\t\t⏳  cd -> Edit course date')
            print('\t\t👁️   cs -> Show course ')
            print('\t\t💰  cp -> Edit course price ')
            print('\t\t📙  ctea -> Edit course teachers')
            print("\t\t❌ x -> Back to Main menu",Fore.RESET)
            print(Style.BRIGHT,"\t-------------------------------------------")
            ch = input('\t\tChoose : ')
            # =========================================================================
            if ch.lower() == 'cn':
                edit_name_course()
            # =========================================================================
            elif ch.lower() == 'ct':
                edit_type_course()
            # =========================================================================
            elif ch.lower() == 'ci':
                edit_time_course()
            # =========================================================================
            elif ch.lower() == 'cd':
                edit_date_course()
            # =========================================================================
            elif ch.lower() == 'cs':
                show_course()
            # =========================================================================
            elif ch.lower() == 'ctea':
                edit_teacher_course()
            elif ch.lower() == 'cp':
                edit_price_course()
            elif ch.lower() == 'x':
                return
    # else:
    #     print(Fore.RED,'\t\tThere is no course with this info ⛔',Fore.RESET)


def course_admin():
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='kaveh1387',
            database='online_school'
        )
        cursor = conn.cursor()

        # with open('course.json' , 'r') as file:
    #     cou = json.load(file)
        print(Fore.LIGHTMAGENTA_EX,Style.BRIGHT,'\t📥 ac -> Add Course')
        print('\t📀 ec -> Edit Course')
        print("\t📂 sc -> see Course's")
        print('\t🚮 dc -> Delete course ')
        print("\t❌ x -> Back to Main menu",Fore.RESET)
        ch = input('\tChoose : ')
        if ch.lower() == 'ac':
            c.course_name = input("\t\tEnter Course name : ")
            print(Style.BRIGHT,"\t-------------------------------------------")
            # for i in cou['course_type']:
            #     print(f'\t\t\t- {i}')
            c.course_type = input('\t\tEnter Course type : ')
            print(Style.BRIGHT,"\t-------------------------------------------")
            c.course_time = input('\t\tEnter Course time : ')
            print(Style.BRIGHT,"\t-------------------------------------------")
            c.course_start_date = input('\t\tEnter Course start date (yyyy/mm/dd) : ')
            print(Style.BRIGHT,"\t-------------------------------------------")
            c.course_end_date = input('\t\tEnter Course end date (yyyy/mm/dd) : ')
            print(Style.BRIGHT,"\t-------------------------------------------")
            c.course_price = input('\t\tEnter Course price : ')
            print(Style.BRIGHT,"\t-------------------------------------------")
            cursor.execute("SELECT teacher_code,teacher_name,teacher_family FROM teachers")
            res = cursor.fetchall()
            print("\t\tChoose 👇")
            head = ['Code','Name','family']
            print(tabulate(res,headers=head,tablefmt="fancy_grid"))
            cd = (input("\t\tEnter the teacher code for teaching in this course : "))
            cursor.execute("SELECT teacher_name,teacher_family FROM teachers WHERE teacher_code = %s",(cd,))
            resul = cursor.fetchone()
            teacher_name_family = f"{resul[0]} {resul[1]}"
            print(Style.BRIGHT,"\t-------------------------------------------")
            # -----------------------------------------------------------------------------------------
            cursor.execute('''INSERT INTO courses(course_name,course_type,course_time,course_start,course_end,course_price,course_teacher) VALUES ( %s , %s , %s , %s , %s , %s, %s) 
            ''',(c.course_name,c.course_type,c.course_time,c.course_start_date,c.course_end_date,c.course_price,teacher_name_family))
            conn.commit()
            conn.close()
            print(Fore.GREEN,'\t\t\tCourse has been added ✅',Fore.RESET)

        elif ch.lower() == 'sc':
            cursor = conn.cursor()
            course_name = input("\t\tEnter Course name to search : ")
            cursor.execute("SELECT * FROM courses WHERE course_name=%s",(course_name,))
            result = cursor.fetchall()
            header = ['Name','Type','Time','Start','End','Price',"Student's","Teacher"]
            print(Fore.YELLOW)
            if not result:
                print(Fore.RED,"\t\tThere's no course with that name 🚫",Fore.RESET)
            else:
                print(f"\t\tCourse's 👇")
                print(tabulate(result,headers=header,tablefmt='fancy_grid'),Fore.RESET)
        elif ch.lower() == 'ec':
            edit_course_admin()
        elif ch.lower() == 'dc':
            delete_course_admin()
        elif ch.lower() == 'x':
            return

def as_student():
    x.name = input("\tEnter Student's name : ")
    x.family = input("\tEnter Student's family : ")
    x.mobile_number = input("\tEnter Student's Mobile number : ")

    i = random.randint(10000000,99999999)
    student_data = {i : {'name' : x.name , 'family' : x.family , 'student_code' : i , 'mobile_number' : x.mobile_number  , 'password' : x.mobile_number , 'courses' : x.course , 'scores' : x.scores , 'teacher' : x.teacher ,  "presence_absence": x.presence_absence}}

    print(Fore.LIGHTGREEN_EX,f"\tStudent with code of {i} has been added ✅",Fore.RESET)

    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )

    print("✅ Connected.")

    cursor = conn.cursor()


    cursor.execute('''
    INSERT INTO students (student_code , student_name , student_family , student_mobile_number , student_password) VALUES (%s , %s , %s , %s ,%s)
''',(i , x.name , x.family , x.mobile_number , x.mobile_number))
    conn.commit()
    conn.close()

def ds_student():
    sh = int(input("\tEnter Student's code to delete : "))
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE student_code = %s",(sh,))
    conn.commit()
    conn.close()


def es_student():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    sh = int(input("\tEnter Student's code to edit : "))
    cursor.execute("SELECT *FROM students WHERE student_code = %s ",(sh,))
    result = cursor.fetchone()
    if not result:
        print(Fore.RED,'\t\tThere is no student with this code ⛔')
    else:

        print(Style.BRIGHT,"\t-------------------------------------------")
        print(Fore.CYAN,'\t🖋️  en -> Edit Name')
        print('\t🖋️  ef -> Edit Family')
        print('\t🖋️  em -> Edit Mobile number')
        print('\t❌  x -> Back to main menu',Fore.RESET)
        ch = input("\tChoose : ")
        if ch.lower() == 'en':
            n = input("\tEnter new name to edit : ").lower()
            if n.isalpha() and len(n) > 3:

                cursor.execute('''
                    UPDATE students SET student_name = %s WHERE student_code = %s
                ''',(n, sh))

                print(Fore.LIGHTGREEN_EX,f'\t\tName of this student with this code {sh} has been edited 📝')
                conn.commit()
                conn.close()
            else:
                print(Fore.RED,'\t\t There is a problem with the name entered ❌',Fore.RESET)
        elif ch.lower() == 'ef':
            f = input("\tEnter new family to edit : ").lower()
            if f.isalpha() and len(f) > 2:
                cursor.execute("UPDATE students SET student_family = %s WHERE student_code = %s",(f, sh))
                conn.commit()
                conn.close()
                print(Fore.LIGHTGREEN_EX,f'\t\tFamily of this student with this code {sh} has been edited 📝',Fore.RESET)
            else:
                print(Fore.RED,'\t\t There is a problem with the family entered ❌',Fore.RESET)
        elif ch.lower() == 'em':
            m = input('\tEnter new mobile number to edit : ')
            if m.isdigit() and len(m) == 11:
                cursor.execute("UPDATE students SET student_mobile_number = %s WHERE student_code = %s",(m, sh))
                conn.commit()
                conn.close()
                print(Fore.LIGHTGREEN_EX,f'\t\tMobile number of this student with this code {sh} has been edited 📝',Fore.RESET)
            else:
                print(Fore.RED,'\t\t There is a problem with the mobile number entered ❌',Fore.RESET)
        elif ch.lower() == 'x':
            return

def search_admin():
    conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='kaveh1387',
            database='online_school'
        )
    print(Style.BRIGHT,Fore.LIGHTYELLOW_EX,'\t👷   se -> Search employees')
    print('\t🎒   ss -> Search students')
    print('\t❌   x -> Back to main menu',Fore.RESET)
    ch_main = input("\tChoose : ").lower()
    if ch_main == 'ss':
        print(Style.BRIGHT,Fore.LIGHTBLUE_EX,"\t\t✏️   sn -> search by student's name")
        print(Fore.LIGHTGREEN_EX,"\t\t🎒  sc -> search by student's code",Fore.RESET)
        ch = input("\t\tChoose : ").lower()

        cursor = conn.cursor()

        if ch == 'sc':
            cd = (input("\t\tEnter student's code to search : "))
            cursor.execute("SELECT student_code,student_name,student_family,student_mobile_number FROM students WHERE student_code = %s",(cd,))
            result = cursor.fetchall()
            headers = ["Code" , "Name" , "Family" , "Phone_number" , "Password"]

            if not result:
                print(Fore.RED,"\t\t\t\tThere's no student with this code 🚫",Fore.RESET)
            else:
               print(Fore.LIGHTBLUE_EX)
               print(tabulate(result,headers=headers,tablefmt='fancy_grid'),Fore.RESET)


        elif ch == 'sn':
            name = input("\t\t\tEnter student's name to search : ")
            cursor.execute("SELECT student_code,student_name,student_family,student_mobile_number FROM students WHERE student_name LIKE %s",(name,))
            result = cursor.fetchall()
            headers = ["Code" , "Name" , "Family" , "Phone_number"]
            if not result:
                 print(Fore.RED,"\t\t\t\tThere's no student with this code 🚫",Fore.RESET)
            else:
                print(Fore.LIGHTMAGENTA_EX)
                print(tabulate(result,headers=headers,tablefmt='fancy_grid'),Fore.RESET)
# =====================================================================================================================================
    elif ch_main == 'se':
        cursor = conn.cursor()
        print(Style.BRIGHT,Fore.LIGHTBLUE_EX,"\t\t💻   sn -> search by employee's name")
        print(Fore.LIGHTGREEN_EX,"\t\t📊   sc -> search by employee's code",Fore.RESET)
        ch = input("\tChoose : ").lower()
        if ch == 'sc':
            cd = (input("\t\tEnter employee's code to search : "))
            cursor.execute("""
                SELECT employee_code, employee_name, employee_family, 
                       employee_mobile_number, employee_semat
                FROM employees 
                WHERE employee_code = %s
            """, (cd,))
            result = cursor.fetchall()
            headers = ["Code" , "Name" , "Family" , "Phone_number" , "Position"]
            if not result:
                print(Fore.RED,"\t\t\t\tThere's no employee with this code 🚫",Fore.RESET)
            else:
               print(Fore.LIGHTBLUE_EX)
               print(tabulate(result,headers=headers,tablefmt='fancy_grid'),Fore.RESET)
        # =====================================================================================================================================

        elif ch == 'sn':
            name = input("\t\t\tEnter employee's name to search : ")
            cursor.execute("""
                SELECT employee_code, employee_name, employee_family, 
                       employee_mobile_number, employee_semat
                FROM employees 
                WHERE employee_name = %s
            """, (name,))
            result = cursor.fetchall()
            headers = ["Code" , "Name" , "Family" , "Phone_number" , "Position"]
            if not result:
                print(Fore.RED,"\t\t\t\tThere's no employee's with this name 🚫",Fore.RESET)
            else:
                print(Fore.LIGHTMAGENTA_EX)
                print(tabulate(result,headers=headers,tablefmt='fancy_grid'),Fore.RESET)
    #
    # elif ch_main == 'x':
    #     return
# ------------employee------------
# def menu_employee():
#     # print(colorama.Fore.LIGHTRED_EX,"\t-------------------------------------------")
#     # print('\t💻 tec ->   Technical....(IT, Network)')
#     # print('\t💰 acc ->   Accountant...(Financial)')
#     # print('\t👨‍🏫 t   ->   Teacher......(Instructor)')
#     # print('\t🧮 f   ->   Finance......(Budget, Payments)')
#     # print('\t💁‍♂️ s   ->   Support......(Secretary, Guard, Cleaner) ')
#     # print("\t-------------------------------------------",colorama.Fore.RESET)
#
#     ch = input('\t Choose : ')
#     if ch.lower() == 't':
#         ae_employee()

def ae_employee():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    print(Style.BRIGHT,'\t------------------------')
    y.name = input("\tEnter Employee's name : ")
    print('\t------------------------')
    y.family = input("\tEnter Employee's family : ")
    print(Style.BRIGHT,'\t------------------------')
    y.meli = input("\tEnter Employee's id card number : ")
    print('\t------------------------')
    y.mobile_number = input("\tEnter Employee's Mobile number : ")
    print('\t------------------------')
    y.date_birth = input("\tEnter Employee's Date of birth : ")
    print('\t------------------------')
    with open('ostan.json' , 'r') as file:
        province = json.load(file)
        for k in province['province']:
            print(f'\t\t- {k}')
    y.ostan = input("\tEnter Province : ")
    print('\t------------------------')
    y.shahr = input("\tEnter City : ")
    print('\t------------------------')
    y.pelak = input("\tEnter Plate : ")
    print('\t------------------------')
    y.kooche = input("\tEnter The Alley : ")
    print('\t------------------------')
    y.code_posti = input("\tEnter Postal Code : ")
    print('\t------------------------')
    y.vahed = input("\tEnter Home Unit : ")
    print('\t------------------------')
    for i in data.semats:
        print(f"\t\t- {i}")
    y.semat = input("\tEnter job position from menu : ")
    print('\t------------------------')
    y.sabghe = int(input("\tEnter Employment History : "))
    print('\t------------------------')
    if y.semat == 'teacher':
        i = random.randint(10000000,99999999)
        for j in data.herfeh:
            print(f"\t\t- {j}")
        y.herfeh = input("\tEnter job profession from menu : ")
        print('\t------------------------')
        cursor.execute('''
                    INSERT INTO employees (employee_code , employee_name , employee_family , employee_mobile_number , employee_date_birth , employee_ostan , employee_shar , employee_pelak , employee_vahed , employee_kooche , employee_semat , employee_sabgeh , employee_password , employee_code_meli) 
                            VALUES  ( %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s)
                    ''', (i, y.name, y.family, y.mobile_number, y.date_birth, y.ostan, y.shahr, y.pelak, y.vahed, y.kooche, y.semat,
                          y.sabghe, y.mobile_number, y.meli))
        cursor.execute("INSERT INTO teachers(teacher_code , teacher_password) VALUES(%s , %s)",(i,y.mobile_number))

        conn.commit()
        conn.close()
        print(Fore.GREEN,f'\t\tEmployee {y.name} has been added ✅',Fore.RESET)

    else:
        i = random.randint(10000000,99999999)

        print(Fore.GREEN,f'\t\tEmployee {y.name} has been added ✅',Fore.RESET)
    # ---------------------------------------------------------
        cursor.execute('''
            INSERT INTO employees (employee_code , employee_name , employee_family , employee_mobile_number , employee_date_birth , employee_ostan , employee_shar , employee_pelak , employee_vahed , employee_kooche , employee_semat , employee_sabgeh , employee_password , employee_code_meli) 
        VALUES  ( %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s , %s)
''',(i , y.name , y.family , y.mobile_number , y.date_birth , y.ostan , y.shahr , y.pelak , y.vahed , y.kooche , y.semat , y.sabghe , y.mobile_number , y.meli ))
        conn.commit()
        conn.close()

def de_employee():
    cd = (input("\tEnter Employee's code to delete : "))
    print(Fore.LIGHTYELLOW_EX,"\t  t -> Delete teacher")
    print("\t  e -> Delete employee",Fore.RESET)
    ch = input("\tChoose : ").lower()
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    if ch == 't':
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM teachers WHERE teacher_code = %s",(cd,))
        result = cursor.fetchall()
        if not result:
            print(Fore.RED,"\t\tThere's no teacher with this code ❌",Fore.RESET)
        cursor.execute("DELETE FROM teachers WHERE teacher_code = %s",(cd,))
        cursor.execute("DELETE FROM employees WHERE employee_code = %s",(cd,))

        result = cursor.fetchall()
        conn.commit()
        conn.close()
        print(Fore.GREEN,f"\t\tTeacher with this code {cd} has been deleted ✅",Fore.RESET)
    elif ch == 'e':
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees WHERE employee_code = %s",(cd,))
        result = cursor.fetchall()
        if not result:
            print(Fore.RED,"\t\tThere's no employee with this code ",Fore.RESET)
        else:
            cursor.execute("DELETE FROM teachers WHERE teacher_code = %s",(cd,))
            conn.commit()
            conn.close()

def ee_employee():
    print(Fore.LIGHTYELLOW_EX,"\t  t -> Edit teacher")
    print("\t  e -> Edit employee",Fore.RESET)
    ch = input("Choose : ").lower()
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    if ch == 't':
        cursor = conn.cursor()
        sh = (input("\tEnter Employee's code to edit : "))
        cursor.execute("SELECT * FROM employees WHERE employee_code = %s",(sh,))
        result = cursor.fetchall()
        if not result:
            print(Fore.RED,"\t\tThere's no employee with this code ",Fore.RESET)
        else:
            print(Style.BRIGHT,"\t-------------------------------------------")
            print(Fore.GREEN,'\t🖋️  en -> Edit Name')
            print('\t🖋️  ef -> Edit Family')
            print('\t🖋️  ed -> Edit Mobile number')
            print('\t❌  x -> Back to main menu',Fore.RESET)
            ch = input("\tChoose : ")
            if ch.lower() == 'en':
                n = input("\tEnter new name to edit : ").lower()
                if n.isalpha() and len(n) > 2 :
                    cursor.execute("UPDATE employees SET employee_name = %s WHERE employee_code = %s " , (n,sh,))
                    conn.commit()
                    conn.close()
                    print(Fore.GREEN,f'\t\tName of the employee with code {sh} has been edited ✅',Fore.RESET)

                else:
                    print(Fore.RED,'\t\t There is a problem with the name entered ❌',Fore.RESET)
        # ===================================================================================================================
            elif ch.lower() == 'ef':
                f = input("\tEnter new family to edit : ")
                if f.isalpha() and len(f) > 2 :
                    cursor.execute("UPDATE employees SET employee_family = %s WHERE employee_code = %s " , (f,sh,))
                    conn.commit()
                    conn.close()
                    print(Fore.GREEN,f'\t\tFamily of the employee with code {sh} has been edited ✅',Fore.RESET)

                else:
                    print(Fore.RED,'\t\t There is a problem with the family entered ❌',Fore.RESET)
        # ===================================================================================================================

            elif ch.lower() == 'ed':
                m = input('\tEnter new Mobile number to edit : ')
                if m.isdigit() and len(m) == 11 :
                    cursor.execute("UPDATE employees SET employee_mobile_number = %s WHERE employee_code = %s " , (m,sh,))
                    conn.commit()
                    conn.close()
                    print(Fore.GREEN,f'\t\tMobile number of the employee with code {sh} has been edited ✅',Fore.RESET)

                else:
                    print(Fore.RED,'\t\t There is a problem with the mobile number entered ❌',Fore.RESET)
        # ===================================================================================================================
    elif ch == 'e':
        cursor = conn.cursor()
        sh = (input("\tEnter Employee's code to edit : "))
        cursor.execute("SELECT * FROM employees WHERE employee_code = %s",(sh,))
        result = cursor.fetchall()
        if not result:
            print(Fore.RED,"\t\tThere's no employee with this code ",Fore.RESET)
        else:
            print(Style.BRIGHT,"\t-------------------------------------------")
            print(Fore.GREEN,'\t🖋️  en -> Edit Name')
            print('\t🖋️  ef -> Edit Family')
            print('\t🖋️  ed -> Edit Mobile number')
            print('\t❌  x -> Back to main menu',Fore.RESET)
            ch = input("\tChoose : ")
            if ch.lower() == 'en':
                n = input("\tEnter new name to edit : ").lower()
                if n.isalpha() and len(n) > 2 :
                    cursor.execute("UPDATE employees SET employee_name = %s WHERE employee_code = %s " , (n,sh))
                    conn.commit()
                    conn.close()
                    print(Fore.GREEN,f'\t\tName of the employee with code {sh} has been edited',Fore.RESET)

                else:
                    print(Fore.RED,'\t\t There is a problem with the name entered ❌',Fore.RESET)
        # ===================================================================================================================
            elif ch.lower() == 'ef':
                f = input("\tEnter new family to edit : ")
                if f.isalpha() and len(f) > 2 :
                    cursor.execute("UPDATE employees SET employee_family = %s WHERE employee_code = %s " , (f,sh))
                    print(Fore.GREEN,f'\t\tFamily of the employee with code {sh} has been edited',Fore.RESET)
                    conn.commit()
                    conn.close()
                else:
                    print(Fore.RED,'\t\t There is a problem with the family entered ❌',Fore.RESET)
        # ===================================================================================================================

            elif ch.lower() == 'ed':
                m = input('\tEnter new Mobile number to edit : ')
                if m.isdigit() and len(m) == 11 :
                    cursor.execute("UPDATE employees SET employee_mobile_number = %s WHERE employee_code = %s " , (m,sh))
                    print(Fore.GREEN,f'\t\tMobile number of the employee with code {sh} has been edited',Fore.RESET)
                    conn.commit()
                    conn.close()
                else:
                    print(Fore.RED,'\t\t There is a problem with the mobile number entered ❌',Fore.RESET)
        # ===================================================================================================================

    elif ch.lower() == 'x':
        return


# def le_employee():
#     with open('employee.json' , 'r') as file :
#         emp = json.load(file)
#     for k,v in emp['employees'].items():
#         print(f"\t\t{k} - {v['name'] , v['family'] , v['mobile_number']}")

def finance_employee():
    print("\t\t💲 p -> Pay salary to employee's")
    ch = input('\t\tChoose : ')
    if ch.lower() == 'p':
        with open('employee.json' , 'r') as file:
            emp = json.load(file)
            cd = input("\t\t\tEnter employee's code : ")
            if cd in emp['employees']:
                salary = input("\t\t\tEnter amount of money to transfer : ")
                emp['employees'][cd]['salary'] = salary
                print(Fore.LIGHTGREEN_EX,'\t\t\t\tSalary has been transfered Successfully 💸',Fore.RESET)
            else:
                print(Fore.RED,"\t\t\t\tThere's no employee with this info 🚫",Fore.RESET)
        with open('employee.json' , 'w') as file:
            json.dump(emp , file , indent=4)

def presece_teacher(cd):
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT teacher_students FROM teachers WHERE teacher_code = %s", (cd,))
    result = cursor.fetchall()
    head = ["Student's"]
    table = tabulate(result, headers=head, tablefmt='fancy_grid')
    indent = textwrap.indent(table, "                        ")
    print(indent)
    print(Fore.LIGHTGREEN_EX, "\t\t\tPlease select student's code from table to edit score ", Fore.RESET)
    # =====================================================================================================
    cd = input("\t\t\tEnter student's code : ")
    cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (cd,))
    exist_student = cursor.fetchall()
    if not exist_student:
        print(Fore.RED, "\t\t\t\tThere's no student with this info 🚫", Fore.RESET)
    else:
        nam = input('\t\t\tEnter name of the class : ')
        session = input('\t\t\tEnter number of session : ')
        #
        print('\t\t\t\t💻  o -> online')
        print('\t\t\t\t🔔  p -> in person')
        p = input('\t\t\t\tChoose : ').lower()
        # ================================================================================================================================
        if p == 'o':
            present = input('\t\t\t\tab -> absent \n\t\t\t\tp -> present \n\t\t\t\tChoose : ').lower()
            if present == 'p':
                # cursor.execute("UPDATE students SET grades = CONCAT(grades,%s) WHERE student_code = %s",('|' + course_grade,s))

                persent = f'session : {session} .... class : {nam} .... type : {'online'} .... presence : {'present'}'
                # print(f'session : {session} .... class : {nam} .... type : {'online'} .... presence : {'present'}')

                cursor.execute("UPDATE students SET presencea = CONCAT(presencea,%s) WHERE student_code = %s",
                               (" | " + persent, cd))
                print(Fore.GREEN, '\t\t\t\t\tPresence has been added ✅', Fore.RESET)
                conn.commit()
            elif present == 'ab':
                absent = f'session : {session} .... class : {nam} .... type : {'online'} .... presence : {'absent'}'
                cursor.execute("UPDATE students SET presencea = CONCAT(presencea,%s) WHERE student_code = %s",
                               (" | " + absent, cd))
                print(Fore.GREEN, '\t\t\t\t\tPresence has been added ✅', Fore.RESET)
                conn.commit()
        # ================================================================================================================================
        elif p == 'p':
            present = input('\t\t\t\tab -> absent \n\t\t\t\tp -> present \n\t\t\t\tChoose : ').lower()
            if present == 'p':
                present = f'session : {session} .... class : {nam} .... type : {'in person'} .... presence : {'present'}'
                cursor.execute("UPDATE students SET presencea = CONCAT(presencea,%s) WHERE student_code = %s",
                               (" | " + present, cd))
                print(Fore.GREEN, '\t\t\t\t\tPresence has been added ✅', Fore.RESET)
                conn.commit()
            elif present == 'ab':
                absent = f'session : {session} .... class : {nam} .... type : {'in person'} .... presence : {'absent'}'
                cursor.execute("UPDATE students SET presencea = CONCAT(presencea,%s) WHERE student_code = %s",
                               (" | " + absent, cd))
                print(Fore.GREEN, '\t\t\t\t\tPresence has been added ✅', Fore.RESET)
                conn.commit()

def score_teacher(cd) :
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    print(Fore.BLUE, '\t\t\t➕ ad -> Add score')
    print('\t\t\t📝 ed -> Edit score', Fore.RESET)
    ch2 = input('\t\t\tChoose : ')
    if ch2.lower() == 'ad':
        cursor.execute("SELECT teacher_students FROM teachers WHERE teacher_code = %s", (cd,))
        result = cursor.fetchall()
        head = ["Student's"]
        table = tabulate(result, headers=head, tablefmt='fancy_grid')
        indent = textwrap.indent(table, "                        ")
        print(indent)
        print(Fore.LIGHTGREEN_EX, "\t\t\tPlease select student's code from table tp score ", Fore.RESET)
        # ---------------------------------------------
        s = (input("\t\t\tEnter student's code to grade :  "))
        cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (s,))
        exist_student = cursor.fetchall()
        if not exist_student:
            print(Fore.RED, "\t\t\t\tThere's no student with this info 🚫", Fore.RESET)
        else:
            cursor.execute("SELECT student_code,student_password FROM students WHERE student_code = %s", (s,))
            res = cursor.fetchall()
            if not res:
                print("\t\t\tThere's no student with this info 🚫")
            else:
                name = input('\t\t\tEnter course name : ')
                score = int(input('\t\t\tEnter score to grade : '))
                course_grade = f"{name} : {score}"
                cursor.execute("UPDATE students SET grades = CONCAT(grades,%s) WHERE student_code = %s",
                               ('|' + course_grade, s))
                cursor.execute("SELECT student_name FROM students WHERE student_code = %s", (s,))
                name_student = cursor.fetchone()
                conn.commit()
                print(Fore.LIGHTGREEN_EX, f'\t\t\t\tScore of student {name_student[0]} has been added ✅', Fore.RESET)
        # ---------------------------------------------

    elif ch2.lower() == 'ed':
        cursor.execute("SELECT teacher_students FROM teachers WHERE teacher_code = %s", (cd,))
        result = cursor.fetchall()
        head = ["Student's"]
        table = tabulate(result, headers=head, tablefmt='fancy_grid')
        indent = textwrap.indent(table, "                        ")
        print(indent)
        print(Fore.LIGHTGREEN_EX, "\t\t\tPlease select student's code from table to edit score ", Fore.RESET)
        s = (input("\t\t\tEnter student's code to grade :  "))
        cursor.execute("SELECT student_code FROM students WHERE student_code = %s", (s,))
        exist_student = cursor.fetchall()
        if not exist_student:
            print(Fore.RED, "\t\t\t\tThere's no student with this info 🚫", Fore.RESET)
        else:
            cursor.execute("SELECT grades FROM students WHERE student_code = %s", (s,))
            grade_student = cursor.fetchone()

            if grade_student and grade_student[0]:
                grades = grade_student[0].split("|")
                head = ["Grade's"]
                grades = [g for g in grades if g.strip()]

                if grades:
                    table = tabulate([[g] for g in grades], headers=head, tablefmt="fancy_grid")
                    indent = textwrap.indent(table, " " * 25)
                    print(indent)
                else:
                    print("\t\t\tNo grades found for this student.")
            else:
                print("\t\t\tStudent not found or has no grades.")
            # =================================================================
            cursor.execute("SELECT student_name FROM students WHERE student_code = %s", (s,))
            student_name = cursor.fetchone()

            # ==================================================================
            name_first = input('\t\t\tEnter course name from table to edit : ')
            new_name = input('\t\t\tEnter new name to edit : ')
            score = int(input('\t\t\tEnter score to edit : '))
            new_grade = f"{new_name} : {score}"
            cursor.execute("UPDATE students SET grades = REPLACE(grades , %s , %s ) WHERE student_code = %s",
                           (name_first, new_grade, s))
            print(Fore.LIGHTGREEN_EX, f'\t\t\t\tScore of student {student_name[0]} has been edited ✅', Fore.RESET)

            conn.commit()


def teacher():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()
    cd = (input('\tEnter your code : ')).lower()
    pas = input('\tEnter your password : ').lower()
    cursor.execute("SELECT teacher_code,teacher_password FROM teachers WHERE teacher_code = %s AND teacher_password = %s  ",(cd,pas))
    result = cursor.fetchall()
    if not result:
        print(Fore.RED,"\t\tThere's no Account with this Info 🚫",Fore.RESET)
    else:
        while True:
            print(Style.BRIGHT,"\t-------------------------------------------")
            print(Fore.LIGHTGREEN_EX,"\t📖   cl -> class'es")
            print("\t👩‍🎓   st -> student's")
            print("\t📝   sp -> presencea and absence")
            print("\t💯   sc -> score's")
            print("\t❌   x  -> Back to start menu",Fore.RESET)
            print(Style.BRIGHT,"\t-------------------------------------------")
            ch = input('\tChoose : ')
            if ch.lower() == 'cl':
            # -----------------------------------------------
                cursor.execute("SELECT teacher_classes FROM teachers WHERE teacher_code = %s",(cd,))
                res = cursor.fetchall()
                if not res:
                    print(Fore.RED,"\t\tThere's no course or class 🚫",Fore.RESET)

                else:
                    head = ["Class'es"]
                    table = tabulate(res,headers=head,tablefmt='fancy_grid')
                    indent = textwrap.indent(table,"                        ")
                    print(indent)
            # -----------------------------------------------

            elif ch.lower() == 'st':
                cursor.execute("SELECT teacher_students FROM teachers WHERE teacher_code = %s",(cd,))
                res = cursor.fetchall()
                if not res:
                    print(Fore.RED,"\t\tThere's no course or class 🚫",Fore.RESET)

                else:
                    head = ["Student's"]
                    table = tabulate(res,headers=head,tablefmt='fancy_grid')
                    indent = textwrap.indent(table,"                        ")
                    print(indent)
            # # -----------------------------------------------
            elif ch.lower() == 'sc':
                score_teacher(cd)

            # # -----------------------------------------------

            elif ch.lower() == 'sp':
                presece_teacher(cd)
            elif ch.lower() == 'x':
                break
    #     else:

def calendar():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='kaveh1387',
        database='online_school'
    )
    cursor = conn.cursor()


    print(Style.BRIGHT,Fore.LIGHTRED_EX,'\t📆  sc -> Show calendar')
    print('\t🌕  ec -> Edit calendar',Fore.RESET)
    ch = input("\t\tChoose : ").lower()

    if ch == 'sc':
        cursor.execute("""
        SELECT class_code ,course_name ,course_teacher ,presence ,course_start , course_end ,details 
        FROM courses
        """)
        result = cursor.fetchall()
        head = ["Class Code","Course Name","Teacher Name","Presense","Start Date","End Date","Details"]
        table = tabulate(result,headers=head,tablefmt='fancy_grid')
        indent = textwrap.indent(table,"                                            ")
        print(indent)
    elif ch ==  'ec':
        print(Fore.LIGHTGREEN_EX,"\t\t\t🔢    Edit class code -> ec")
        print("\t\t\t📝    Edit course name -> en")
        print("\t\t\t👩‍🏫  Edit course teacher -> et")
        print("\t\t\t🚀    Edit start date -> es")
        print("\t\t\t🏁    Edit end date -> ee")
        print("\t\t\t🎓    Edit presence -> ep")
        print("\t\t\t📋    Edit details  -> ed",Fore.RESET)
        ch = input("\t\t\tChoose : ").lower()
        if ch == 'en':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                new_name = input("\t\t\tEnter new name to edit course name :  ")
                cursor.execute("UPDATE courses SET course_name = %s WHERE course_id = %s",(new_name,id))
                print(Fore.GREEN,f"\t\t\t\tName of cousrse name has been Edited to '{new_name}' ✅",Fore.RESET)

                conn.commit()
        elif ch == 'ec':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                code = input("\t\t\tEnter new class code to edit code :  ")
                cursor.execute("UPDATE courses SET class_code = %s WHERE course_id = %s",(code,id))
                print(Fore.GREEN,f"\t\t\t\tCode of class  has been Edited to '{code}' ✅",Fore.RESET)

                conn.commit()
        elif ch == 'et':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                teacher_name = input("\t\t\tEnter new name to edit teacher name :  ")
                cursor.execute("UPDATE courses SET course_teacher = %s WHERE course_id = %s",(teacher_name,id))
                print(Fore.GREEN,f"\t\t\t\tName of teacher has been Edited to '{teacher_name}' ✅",Fore.RESET)
                conn.commit()
        elif ch == 'es':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                date = input("\t\t\tEnter new start date to edit start date :  ")
                if date.split("/"):
                    cursor.execute("UPDATE courses SET course_start = %s WHERE course_id = %s",(date,id))
                    print(Fore.GREEN,f"\t\t\t\tStart date has been Edited to '{date}' ✅",Fore.RESET)
                    conn.commit()
                else:
                    print(Fore.RED,"\t\t\t\tPlease enter correct date 🚫")
        elif ch == 'ee':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                date = input("\t\t\tEnter new end date to edit end date :  ")
                if date.split("/"):
                    cursor.execute("UPDATE courses SET course_end = %s WHERE course_id = %s",(date,id))
                    print(Fore.GREEN,f"\t\t\t\tEnd date has been Edited to '{date}' ✅",Fore.RESET)
                    conn.commit()
                else:
                    print(Fore.RED,"\t\t\t\tPlease enter correct date 🚫")
        elif ch == 'ed':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                details = input("\t\t\tEnter new description to edit details :  ")
                cursor.execute("UPDATE courses SET details = %s WHERE course_id = %s",(details,id))
                print(Fore.GREEN,f"\t\t\t\tDetails has been Edited ✅",Fore.RESET)
                conn.commit()
        elif ch == 'ep':
            cursor.execute("SELECT class_code , course_name , course_id FROM courses ")
            result = cursor.fetchall()
            head = ["Class Code","Course Name","Date ID"]
            table = tabulate(result,headers=head,tablefmt='fancy_grid')
            indent = textwrap.indent(table,"                                    ")
            print(indent)
            print(Fore.GREEN,"\t\t\tPlease choose the ID from table to edit",Fore.RESET)
            # ============================================================================
            id = input("\t\t\tEnter date ID : ")
            cursor.execute("SELECT course_id FROM courses WHERE course_id = %s",(id,))
            result_id = cursor.fetchall()
            if not result_id:
                print(Fore.RED,"\t\t\t\tThere's no event or date with this ID 🚫",Fore.RESET)
            else:
                print("\t\t\t🎧  o -> online")
                print("\t\t\t🏢  p -> in person")
                presence = input("\t\t\tChoose :  ").lower()
                if presence == 'o':
                    online = 'online'
                    cursor.execute("UPDATE courses SET presence = %s WHERE course_id = %s",(online,id))
                    print(Fore.GREEN,f"\t\t\t\tPresence has been Edited to '{online}' ✅",Fore.RESET)
                    conn.commit()
                elif presence == 'p':
                    in_preson = 'in person'
                    cursor.execute("UPDATE courses SET presence = %s WHERE course_id = %s",(in_preson,id))
                    print(Fore.GREEN,f"\t\t\t\tPresence has been Edited to '{in_preson}' ✅",Fore.RESET)
                    conn.commit()