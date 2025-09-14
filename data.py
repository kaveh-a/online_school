import json

admins = {'main_admin' : 'admin' , 'web_admin' : 'web'}

students = {
    
        "1": {
            "name": "kaveh",
            "family": "arabi",
            "student_code": 1,
            "mobile_number": "09019766526",
            "password": "1",
            "courses": [],
            "scores": [],
            'teacher' : []
        }

}
    
employees = {
    "employees": {
        "1": {
            "name": "kaveh",
            "family": "arabi",
            "code": 1,
            "mobile_number": "1",
            "date_birth": "1387/1/1",
            "ostan": "zanjan",
            "shahr": "",
            "pelak": "",
            "kooche": "",
            "code_posti": "0",
            "vahed": "0",
            "semat": "teacher",
            "sabghe": 3,
            "password": "1",
            "students": [],
            "classes": [],
            "code_meli": "",
            "salary": "",
            "herfeh": "photoshop"
        }

    },
    "admin": {
        "username": "main_admin",
        "name": "kaveh",
        "family": "arabi",
        "password": "admin"
    }
}


semats = ['it' , 'teacher' , 'accountant' , 'finance' , 'technical' , 'guard' , 'janitor']

herfeh = ['python' , 'c#' , 'java' , 'ai' , 'htmlcss' , 'kotlin' , 'swift' , 'mysql' , 'mongodb' , 'icdl', 'typing' , '+network' , 'security', 'data_science' , 'data_analysis', 'photoshop', 'illustrator', 'unity', 'unreal_engine', 'blender',]

courses = {
    "python_advance": {
        "course_type": "programming",
        "course_time": "2:30 until 7",
        "course_date": "1387/1/1",
        "course_price": "50000",
        "teachers": [
            "1 : kaveh-arabi"
        ],
        "students": []
    },
    "course_type": [
        "programming",
        "network",
        "security",
        "ai",
        "design",
        "game"
    ]
}

# with open('course.json' , 'w') as file :
#     json.dump(courses , file , indent=4)

banks = {'627412' : 'Egtesad novin 💳' , '603799' : 'Meli iran 💳'  , '589210' : 'Sepah 💳' , '622106' : 'Parsian 💳' , '502229' : 'Pasargard 💳' , '606373' : 'garz ol hasaneh Mehr iran 💳' , '603770' : 'Keshavarzi 💳' , '610433' : 'Melat 💳'}

teacher_codes = {'kaveh' : 1}

education_calendar = {
'year' : {
    1404 :{
        'month' : {
            3 : {
                'day' : {
                    2 : 'python_advance',
                    3 : 'java'

                }
            }
        }
    }
}

}
with open('calendar.json' , 'w') as file:
    json.dump(education_calendar , file , indent=4)