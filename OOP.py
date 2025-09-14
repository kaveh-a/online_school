import random
import data
import jdatetime
from colorama import Fore
import json
class Person:
    def __init__(self):
        self._name = ''
        self._meli = ''
        self._family = ''
        self._mobile_number = '1234'
        self._date_birth = '----/--/--'
        self.user = ''
        self.pasword = ''
        self._ostan = ''
        self._shahr = ''
        self._pelak = ''
        self._kooche = ''
        self._code_posti = "0"
        self._vahed = "0"
        self._credit_card = "0"
        self.credit = False

#  ------------------name------------------
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self , value):
        if len(value) >= 2 and value.isalpha():
            self._name = value
        else:
            print("\t\tname is invalid ⚠️")
#  ------------------family------------------
    @property
    def family(self):
        return self._family
    
    @family.setter
    def family(self , value):
        if len(value) >= 2 and value.isalpha():
            self._family = value
        else:
            print("\t\tfamily is invalid ⚠️")
#  ------------------meli------------------
    @property
    def meli(self):
        return self._meli
    @meli.setter
    def meli(self , value):
        t = 0
        valid = False
        if value.isdigit() and len(set(value)) != 1:
            valid = True
        for i in range(9):
            t += int(value[i]) * (10 - i)
        s = t % 11
        if s < 2:
            se = s
        else:
            se = 11 - s

        if se == int(value[9]) and valid == True:
            print('\t\tCode is valid ✅')
        else:
            print('\t\tCode is invalid ❌')

#  ------------------mobile_number------------------
    @property
    def mobile_number(self):
        return self._mobile_number
    @mobile_number.setter
    def mobile_number(self , value):
        if len(value) >= 11 and value.isdigit():
            self._mobile_number = value
        else:
            print("\t\tmobile_number is invalid ⚠️")
            print("\t\tyour default password is '1234' 🔑")
#  ------------------date_birth------------------
    @property
    def date_birth(self):
        return self._date_birth
    @date_birth.setter
    def date_birth(self , value):
        try:
            if value.split("/"):
                x = value.split("/")
                sal = int(x[0])
                mah = int(x[1])
                roz = int(x[2])
                if jdatetime.date(sal , mah , roz):
                    self._date_birth = value
                else:
                    print("\t\tdate_birth is invalid ⚠️")
            else:
                    print("\t\tdate_birth is invalid ⚠️")
        except Exception as e:
            print(Fore.RED,f"\t\tThere's an error {e}",Fore.RESET)

#  ------------------username / password------------------
    def username(self):
        return (self._name[0:2] + self._family[0:2] + self._mobile_number[2:4])
    
    def password(self):
            return self._mobile_number
#  ------------------ostan------------------
    @property
    def ostan(self):
        return self._ostan
    @ostan.setter
    def ostan(self , value):
        with open('ostan.json' , 'r') as file:
            province = json.load(file)
        if value in province['province']:
            self._ostan = value
        else:
            print("\t\tinvalid ostan ⚠️")
#  ------------------shahr------------------
    @property
    def shahr(self):
        return self._shahr
    @shahr.setter
    def shahr(self , value):
        if 2<= len(value) <= 12:
            self._shahr = value
        else:
            print("\t\tinvalid shahr ⚠️")
#  ------------------pelak------------------
    @property
    def pelak(self):
        return self._pelak
    @pelak.setter
    def pelak(self , value):
        if len(value) >=1:
            self._pelak = value
        else:
            print("\t\tinvalid pelak ⚠️")
#  ------------------kooche------------------
    @property
    def kooche(self):
        return self._kooche
    @kooche.setter
    def kooche(self , value):
        if len(value) >3:
            self._kooche = value
        else:
            print("\t\tinvalid kooche ⚠️")
#  ------------------code_posti------------------
    @property
    def code_posti(self):
        return self._code_posti
    @code_posti.setter
    def code_posti(self , value):
        if len(value) >3:
            self._code_posti = value
        else:
            print("\t\tinvalid code_posti ⚠️")
#  ------------------vahed------------------
    @property
    def vahed(self):
        return self._vahed
    @vahed.setter
    def vahed(self , value):
        if len(value) >=1:
            self._vahed = value
        else:
            print("\t\tinvalid vahed ⚠️")
#  ------------------credit_card------------------
    @property
    def credit_card(self):
        return self.credit_card
    @credit_card.setter
    def credit_card(self , value):
        sum = 0
        for i in range(len(value)):
            if int(i + 1) % 2 == 0:
                total = int(value[i]) * 1
            else:
                total = int(value[i]) * 2
            if total > 9:
                total = total - 9

            sum += total 
        if sum % 10 == 0:
            print('\t\tCredit card is valid ✅')
        else:
            print('\t\tCredit card is invalid ❌')

#=========================================================================================== 
class Student(Person):
    def __init__(self):
        super().__init__()
        self.sabad_kharid = []
        self.payment = []
        self.yourcourse = []
        self.scores = []
        self.course = []
        self.teacher = []
        self.presence_absence = []
        self._pay = 'not paid'
#  ------------------pay------------------



        

    
#=========================================================================================== 

#=========================================================================================== 
class Employ(Person):
    def __init__(self):
        super().__init__()
        self.code = "0"
        self._credit_card = ''
        self._sabghe = 0
        self._semat = ''
        self._herfeh = ''
# ----------------------semat---------------------------
    @property
    def semat(self):
        return self._semat
    @semat.setter
    def semat(self , value):
        if value in data.semats:
            self._semat = value
        else:
            print('\t\tThe job entered is not approved ⚠️')
# ----------------------sabghe---------------------------
    @property
    def sabghe(self):
        return self._sabghe
    @sabghe.setter
    def sabghe(self , value):
        if value >= 3:
            self._sabghe = value
        else:
            print('\t\tThe entered employment history is not approved ⚠️')
# ----------------------herfeh---------------------------
    @property
    def herfeh(self):
        return self._herfeh
    @herfeh.setter
    def herfeh(self , value):
        if value in data.herfeh:
            self._herfeh = value
        else:
            print('\t\tThe job entered is not approved ⚠️')

class Course():
    def __init__(self):
        self._course_type = ''
        self._course_name = ''
        self.teachers = []
        self._class_name = ''
        self._course_code = 0
        self.students = []
        self._course_start_date = 'yyyy/mm/dd'
        self._course_end_date = 'yyyy/mm/dd'
        self._date = ''
        self._course_time = '1:11'
        self._course_price = ''
        
    # ------------date------------

    def date(self):
        return f'start: {self._course_start_date}   end: {self._course_end_date}'
    # ------------course_type------------
    @property
    def course_type(self):
        return self._course_type
    @course_type.setter
    def course_type(self , value):
        with open('course.json' , 'r') as file :
            cou = json.load(file)
        if value in cou['course_type']:
             self._course_type = value
        else:
            print("\t\ttype is invalid ⚠️")
    # ------------course_name------------
    @property
    def course_name(self):
        return self._course_name
    @course_name.setter
    def course_name(self  , value):
        if   len(value) >=4:
            self._course_name = value
        else:
            print("\t\tname is invalid ⚠️")

    # ------------class_name------------
    @property
    def class_name(self):
        return self._class_name
    @class_name.setter
    def class_name(self  , value):
        if value.isalpha() and len(value) >=4:
            self._class_name = value
        else:
            print("\t\tname is invalid ⚠️")
    # ------------course_time------------
    @property
    def course_time(self):
        return self._course_time
    @course_time.setter
    def course_time(self , value):
            self._course_time = value

    # ------------course_start_date------------
    @property
    def course_start_date(self):
        return self._course_start_date
    @course_start_date.setter
    def course_start_date(self , value):
        if value.split("/"):
            x = value.split("/")
            sal = int(x[0])
            mah = int(x[1])
            roz = int(x[2])
            if jdatetime.date(sal , mah , roz):
                self._course_start_date = value
            else:
                print("\t\tdate is invalid ⚠️")
        else:
                print("\t\tdate is invalid ⚠️")
    # ------------course_end_date------------
    @property
    def course_end_date(self):
        return self._course_end_date
    @course_end_date.setter
    def course_end_date(self , value):
        if value.split("/") and value != self._course_start_date:
            x = value.split("/")
            sal = int(x[0])
            mah = int(x[1])
            roz = int(x[2])
            if jdatetime.date(sal , mah , roz):
                self._course_end_date = value
            else:
                print("\t\tdate is invalid ⚠️")
        else:
                print("\t\tdate is invalid ⚠️")
    # ------------course_price------------

    @property
    def course_price(self):
        return self._course_price
    @course_price.setter
    def course_price(self , value):
        if value.isdigit():
            self._course_price = value
        else:
            print("\t\tprice is invalid ⚠️")

class Calendar():
    def __init__(self):
        self._year = 'yyyy'
        self._month = 'mm'
        self._day = 'dd'
        self._class_code = "---------"
        self._course_name = "---------"
        self._teacher = "---------"
        self._presence = "---------"
        self._start = "---------"
        self._end = "---------"
        self._details = "---------"
    # ---------------------
    @property
    def details(self):
        return self._details
    @details.setter
    def details(self,value):
        if value.isalpha() and len(value) > 2:
            self._details = value
        else:
            print(Fore.YELLOW,'\t\t detail is invalid ⚠️',Fore.RESET)
    # ---------------------
    @property
    def end(self):
        return self._end
    @end.setter
    def end(self,value):
        if value.split("/"):
            self._end = value
        else:
            print(Fore.YELLOW,'\t\t end date is invalid ⚠️',Fore.RESET)
    # ---------------------
    @property
    def start(self):
        return self._start
    @start.setter
    def start(self,value):
        if value.split("/"):
            self._start = value
        else:
            print(Fore.YELLOW,'\t\t start date is invalid ⚠️',Fore.RESET)
    # ---------------------
    @property
    def presence(self):
        return self._presence
    @presence.setter
    def presence(self,value):
        if value.isalpha() :
            self._presence = value
        else:
            print(Fore.YELLOW,'\t\t presence is invalid ⚠️',Fore.RESET)
    # ---------------------
    @property
    def teacher(self):
        return self._teacher
    @teacher.setter
    def teacher(self,value):
        if value.isalpha() and len(value) > 2:
            self._teacher = value
        else:
            print(Fore.YELLOW,'\t\t name is invalid ⚠️',Fore.RESET)       
    # ---------------------
    @property
    def course_name(self):
        return self._course_name
    @course_name.setter
    def course_name(self,value):
        if len(value) > 2:
            self._course_name = value
        else:
            print(Fore.YELLOW,'\t\tcourse name is invalid ⚠️',Fore.RESET)    
    # ---------------------
    @property
    def class_code(self):
        return self._class_code
    @class_code.setter
    def class_code(self,value):
        if value.isdigit():
            self._class_code = value
        else:
            print(Fore.YELLOW,'\t\tcode is invalid ⚠️',Fore.RESET)


    # ---------------------
    @property
    def year(self):
        return self._year
    @year.setter
    def year(self , value):
        if jdatetime.date(int(value) , 1 , 1):
            self._year = value
        else:
            print(Fore.YELLOW,'\t\tyear is invalid ⚠️',Fore.RESET)
    # ---------------------
    @property
    def month(self):
        return self._month
    @month.setter
    def month(self , value):
        if jdatetime.date(1111 , int(value) , 1):
            self._month = value
        else:
            print(Fore.YELLOW,'\t\tyear is invalid ⚠️',Fore.RESET)

    # ---------------------
    @property
    def day(self):
        return self._day
    @day.setter
    def day(self , value):
        if jdatetime.date(1111 , 11 , int(value)):
            self._day = value
        else:
            print(Fore.YELLOW,'\t\tyear is invalid ⚠️',Fore.RESET)

class Teacher():
    def __init__(self):
        self.students = []
        self.classes = []

class Cart():
    def __init__(self):
        self._student_code = '-----------'
        self._student_name = '-----------'
        self._student_family = '-----------'
        self._student_mobile_number = '-----------'
        self._course_id = '-----------'
        self._course_name = '-----------'
        self._course_teacher = '-----------'
        self._course_price = '-----------'
        self._payment_status = '-----------'
        self._payment_method = '-----------'
        self._payment_date = 'yyyy/mm/dd'
        self._payment_time = '0:00'
# ------------------------------------------------------------------------
    @property
    def student_code(self):
        return self._student_code
    @student_code.setter
    def student_code(self,value):
        if value.isdigit():
            self._student_code = value
    # ======================================
    @property
    def student_family(self):
            return self._student_family
    @student_family.setter
    def student_family(self,value):
        if len(value) > 2 and value.isalpha():
            self._student_family = value
    # ======================================

    @property
    def student_name(self):
        return self._student_name
    @student_name.setter
    def student_name(self,value):
        if value.isalpha():
            self._student_name = value
    # ======================================
    @property
    def student_mobile_number(self):
        return self._student_mobile_number
    @student_mobile_number.setter
    def student_mobile_number(self,value):
        if value.isdigit():
            self._student_mobile_number = value
    # ======================================
    @property
    def course_id(self):
        return self._course_id
    @course_id.setter
    def course_id(self,value):
        if value.isdigit():
            self._course_id = value
    # ======================================
    @property
    def course_name(self):
        return self._course_name
    @course_name.setter
    def course_name(self,value):
        if value.isalpha():
            self._course_name = value
    # ======================================
    @property
    def course_teacher(self):
        return self._course_teacher
    @course_teacher.setter
    def course_teacher(self,value):
        if value.isalpha():
            self._course_teacher = value
    # ======================================
    @property
    def course_price(self):
        return self._course_price
    @course_price.setter
    def course_price(self,value):
        if value.isdigit():
            self._course_price = value
    # ======================================
    @property
    def payment_status(self):
        return self._payment_status
    @payment_status.setter
    def payment_status(self,value):
        if value.isalpha():
            self._payment_status = value
    # ======================================
    @property
    def payment_method(self):
        return self._payment_method
    @payment_method.setter
    def payment_method(self,value):
        if value.isalpha():
            self._payment_method = value
    # ======================================
    @property
    def payment_date(self):
        return self._payment_date
    @payment_date.setter
    def payment_date(self,value):
        if value.split('/'):
            self._payment_date = value
    # ======================================
    @property
    def payment_time(self):
        return self._payment_time
    @payment_time.setter
    def payment_time(self,value):
        if value.split(':'):
            self._payment_time = value
    # ======================================

