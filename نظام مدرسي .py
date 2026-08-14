
from optparse import Values
from tkinter import font
from turtle import color
from unittest import result
from flet import *
import sqlite3

###########قواعد البيانات########
conn = sqlite3.connect("studata.db",check_same_thread=False)
cursor = conn.cursor()
cursor.execute(""" CREATE TABLE IF NOT EXISTS  studentd (                                                            
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stdname Text,
    stdmail Text,
    stdphone Text,
    stdaddress Text,
    stdquran INTEGER,
    stdislamic INTEGER,
    stdarabic INTEGER,
    stdmathmatic INTEGER,
    stdenglish INTEGER,
    stdscience INTEGER


)""")
conn.commit()
############بدايه تشغسل التطبيق ##########
def school(page:Page):
#اعدادات العرض للهاتف
    page.title= "Amr al_Hammadi"
    page.scroll="auto"
    page.window.top= 1
    page.window.left = 960
    page.window.width=390
    page.window.height=740
    page.bgcolor= 'whait'
    page.theme_mode=ThemeMode.LIGHT

   
    #########تفعيل زر اضافه طالب جديد والعد يبدا من0 للمسجيلن#######
    tab_name = 'studentd'
    query = f'SELECT COUNT(*) FROM {tab_name}'
    cursor.execute(query)
    result = cursor.fetchone()
    row_count = result[0]




 ################داله قواعد البيانات#########
    def add(e):
        cursor.execute("INSERT INTO studentd (stdname,stdmail,stdphone,stdaddress,stdquran,stdislamic,stdarabic,stdmathmatic,stdenglish,stdscience) VALUES(?,?,?,?,?,?,?,?,?,?)",(sname.value,smail.value,sphone.value,saddress.value,quran.value,islamic.value,arabic.value,mathmatic.value,english.value,science.value))
        conn.commit()
    def show(e):
        page.clean()
        c = conn.cursor()
        c.execute("SELECT * FROM studentd ")
        users =c.fetchall()
        print(users)
        
        if not users =="":
            keys=['id','stdname','stdmail','stdphone','stdaddress','stdquran','stdislamic','stdarabic','stdmathmatic','stdenglish','stdscience']
            result=[dict(zip(keys ,values))for values in users]
            for x in result:

                ##########حساب المعدل####
                q = x['stdquran']
                i = x['stdislamic']
                a = x['stdarabic']
                m =x['stdmathmatic']
                e =x['stdenglish']
                s = x['stdscience']
                res= q +i + a+ m + e +s

                if res < 50 :

                    ab=Text('bad',size=20,color='Red')
                
                if res >50 <60:
                    ab=Text('good',size=20,color='Red')
                if res >60 <80:
                    ab=Text('very good',size=20,color='Red')
                if res >80:
                    ab=Text('exelant',size=20,color='Red')




                page.add(
                    Card(
                        color='blue',
                        content=Container(
                            content=Column([
                                ListTile(
                                    leading=Icon(icons.PERSON),
                                    title=Text("Name:  "+x['stdname'],color='white'),
                                    subtitle = Text('student Email :  '+x['stdmail'],color='black')
                                ),
                                Row({
                                    Text('student_Phone :  '+x['stdmail']),
                                    Text('student_adress :  ' +x['stdaddress'])
                                },alignment=MainAxisAlignment.CENTER),
                                Row({
                                    Text('Quran: '+str(x['stdquran'])),
                                    Text('Islamic: '+ str(x['stdislamic'])),
                                    Text('Arabic: '+ str(x['stdarabic']))
                                },alignment=MainAxisAlignment.START),
                                Row({
                                    Text('Math : '+str(x['stdmathmatic'])),
                                    Text('English: '+ str(x['stdenglish'])),
                                    Text('science: '+ str(x['stdscience']))
                                },alignment=MainAxisAlignment.START),
                                Row({
                                    ab
                                    
                                },alignment=MainAxisAlignment.CENTER)

                            ])
                        )
                    )
                )
                page.update()


#########الحفول######
    sname = TextField(label='اسم الطالب',icon=icons.PERSON,rtl=True,height=30)
    smail = TextField(label='البريد الالكتروني',icon=icons.MAIL,rtl=True,height=30)
    sphone = TextField(label='رقم الهاتف',icon=icons.PHONE,rtl=True,height=30) 
    saddress = TextField(label='العنوان',icon=icons.LOCATION_CITY,rtl=True,height=30)

#######علامات الطالب######
    marktext = Text("علامات الطالب-Marks Student",text_align='center',weight='bold')

    quran = TextField(label=" القران ",width=110,rtl=True,height=30)
    islamic = TextField(label="  الاسلاميه",width=110,rtl=True,height=30)
    arabic = TextField(label="  العربيه",width=110,rtl=True,height=30)
    mathmatic = TextField(label=" الرياضيات",width=110,rtl=True,height=30)
    english = TextField(label="  الانجليزيه",width=110,rtl=True,height=30)
    science = TextField(label=" علوم",width=110,rtl=True,height=30)


    ######################اضافه الازرار#######

    addbutten = ElevatedButton(
        "اضافه طالب جديد",
        style=ButtonStyle(bgcolor='blue',color='black',padding=15),
        on_click=add
    )
    showbutten = ElevatedButton(
         "  عرض كل الطلاب",
        style=ButtonStyle(bgcolor='blue',color='black',padding=15),
        on_click=show
    )
    #اضافه صوره للتطبيق 
    page.add(
        #اعدادات السطور
        Row({
            Image(src="school.gif.JPG",width=360)

            },alignment=MainAxisAlignment.CENTER),
        Row({
            Text("نظام عمرو الحمادي",size=30,font_family="IBM plex sans Arabic",color='blue')
            },alignment=MainAxisAlignment.CENTER),

        Row({
            Text("عدد الطلاب المسجلين:",size=20,font_family="IBM plex sans Arabic",color='black'),
            Text(row_count ,size=20,font_family="IBM plex sans Arabic",color='black')
            },alignment=MainAxisAlignment.CENTER,rtl=True),

        sname,
        smail,
        sphone,
        saddress,
        Row({
            marktext
            

        },alignment=MainAxisAlignment.CENTER,rtl=True),
        Row({
            quran,islamic,arabic

        },alignment=MainAxisAlignment.CENTER,rtl=True),
         Row({
            mathmatic,english,science

        },alignment=MainAxisAlignment.CENTER,rtl=True),

        Row({
            addbutten , showbutten
        },alignment=MainAxisAlignment.CENTER,rtl=True),

    )


    page.update()
app(school)