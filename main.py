# ITS A PROJECT WITH DEALS WITH MANAGEMENT OF THE RECORDS OF STUDENTS WITH THE HELP OF PYTHON AND SQL.....
import mysql.connector
mydb=mysql.connector.connect(host='localhost',user='root',passwd='white444',database='day_1')
mycursor=mydb.cursor()
mycursor.execute('create table students(RNO INT(10) not null primary key, NAME VARCHAR(25) , age int(3) , course varchar(25));')
def input_in():
    rol=int(input('enter the roll number of the student :'))
    nm=input('enter the name of the student :')
    ag=int(input('enter the age of the student :'))
    crs=input('enter the course the student has selected :')
    rec=(rol,nm,ag,crs)
    query='insert into students (RNO,NAME,AGE,COURSE) values(%s,%s,%s,%s)'
    mycursor.execute(query,rec)
    mydb.commit()
    print('added')
def view():
    mycursor.execute('select * from students;')
    for i in mycursor.fetchall():
        print(i)
def del_1():
    delr=int(input('énter the student roll number whose record you want to delete :'))
    mycursor.execute('select* from students where rno=%s',(delr,))
    record=mycursor.fetchone()
    if record is None:
        print('SORRY NO RECORD Found..')
        return
    mycursor.execute('delete from students where rno=%s',(delr,))
    print('record is deleted..')
    mydb.commit()
def update():
    rn=int(input('enter the roll number whose record you want to update :'))
    mycursor.execute('select* from students where rno=%s',(rn,))
    record=mycursor.fetchone()
    if record is None:
        print('SORRY NO RECORD Found..')
        return
    while True:
        print('FOR UPDATING ROLL NUMBER PRESS :...R')
        print('FOR UPDATING NAME PRESS :...N')
        print('FOR UPDATING AGE PRESS :...A')
        print('FOR UPDATING COURSE PRESS :...C')
        ch=input('enter the key for the above funtions :')
        if ch in 'rR':
            delr=int(input('enter the new roll number :'))
            mycursor.execute('update students set rno=%s where rno=%s',(delr,rn))
        elif ch in 'nN':
            no=input('enter the new name :')
            mycursor.execute('update students set name=%s where rno=%s',(no,rn))
        elif ch in 'aA':
            ago=int(input('enter the new age :'))
            mycursor.execute('update students set age=%s where rno=%s',(ago,rn))
        elif ch in 'cC':
            cro=input('enter the new course :')
            mycursor.execute('update students set course=%s where rno=%s',(cro,rn))
        else:
            print('you have pressed invalid key !')
        print('updated !!')
        mydb.commit()
        d=input('want to update the same record more..? {Y/N}:')
        if d in 'nN':
            break
def search():
    found=0
    R=int(input('enter the roll number whose record you have to search :')) #record is searched via roll number...
    mycursor.execute('select * from students where rno =%s',(R,))
    for i in mycursor.fetchall():
        print(i)
        found=1
    if found==0:
        print('record not found ....')
while True:
    print('1.) input record')
    print('2.) view the records')
    print('3.) to delete a rec ')
    print('4.) to update record through roll no.')
    print('5.) to search a record by roll no. ')
    print('6.) to exit... ')
    ch=int(input('enter your choice :'))
    if ch ==1:
        input_in()
    elif ch==2:
        view()
    elif ch==3:
        del_1()
    elif ch==4:
        update()
    elif ch==5:
        search()
    elif ch==6:
        mycursor.execute('drop table students;')
        print('!....THANK YOU FOR VISITING US ....!')
        mydb.commit()
        break
    else:
        print('invalid choice ...!')
mydb.close()
