def script():
      import mysql.connector as sql
      conn=sql.connect(host='localhost',user='sakshaat',passwd='8sakshaat8',database='sakshaat_student_record_db')
      if conn.is_connected():
            print('=======================================================================\nConnected sucessfully\n=======================================================================')
      else :
      	error=int(input("Error"))
      conn.autocommit=True
      c1=conn.cursor()
      c1.execute("create database if not exists sakshaat_student_record_db")
      c1.execute("use sakshaat_student_record_db")
      c1.execute("create table if not exists record_table(roll char(5) primary key,c_name varchar(25),c_no varchar(25),c_adrs varchar(30),maths int(10),science int(10),english int(10),cse int(10))")
      c1.execute("create table if not exists user_data(user varchar(50) primary key, password varchar(25) )")
      c1=conn.cursor()
      def script2():
          print("=======================================================================\n                  Student Records")
          print("=======================================================================                               ")
          print("1. CALCULATE GRADE")
          print("                          ")
          print("2. UPDATE MARKS")
          print("                            ")
          print("3. CREATE NEW ENTRY")
          print("\n4. SHOW MARKS\n=======================================================================\n")
          v_choice=int(input("ENTER THE CHOICE : "))
          print("\n=======================================================================\n")
          if v_choice==1 :
                roll=input("=======================================================================\n\nROLL NO. : ")
                c1.execute("select * from record_table where roll='"+roll+"'")
                data=c1.fetchall()
                avg=(int(data[0][4])+int(data[0][5])+int(data[0][6])+int(data[0][7]))/4
                print("\nAverage is ",avg)
                print("\nGrade is : ")
                if avg>90 :
                    print("A")
                elif avg>80:
                    print("B")
                elif avg>70:
                    print("C")
                elif avg>60:
                    print("D")
                else:
                    print("Fail")
          elif v_choice==2:
                roll=input("=======================================================================\nROLL NO. : ")
                maths=input("MATHS MARKS : ")
                science=input("SCIENCE MARKS : ")
                english=input("ENGLISH MARKS : ")
                cse=input("CSE MARKS : ")
                c1.execute("update record_table set maths="+maths+",science="+science+",english="+english+",cse="+cse+" where roll ="+roll)
                print("UPDATED SUCCESSFULLY\n=======================================================================\n")
          elif v_choice==3:
                roll=input("=======================================================================\nROLL NO. : ")
                name=input("NAME : ")
                no=input("PH. NUMBER : ")
                email=input("EMAIL : ")
                maths=input("MATHS : ")
                science=input("SCIENCE : ")
                english=input("ENGLISH : ")
                cse=input("CSE : ")
                c1.execute("insert into record_table values('"+roll+"','"+name+"','"+no+"','"+email+"','"+maths+"','"+science+"','"+english+"','"+cse+"')")
                print("UPDATED SUCCESSFULLY\n=======================================================================\n")
          elif v_choice==4:
                roll=input("=======================================================================\nROLL NO. : ")
                c1.execute("select * from record_table where roll='"+roll+"'")
                data=c1.fetchall()
                print('')
                print("NAME : ",data[0][1])
                print("NUMBER : ",data[0][2])
                print("EMAIL : ",data[0][3])
                print("MATHS : ",data[0][4])
                print("SCIENCE : ",data[0][5])
                print("ENGLISH : ",data[0][6])
                print("CSE : ",data[0][7])
                print("=======================================================================")
      choice2=int(input('=======================================================================\n1. Log-in\n2. Sign-up\n=======================================================================\n'))
      if choice2==1 :
          user=input("\nEnter user: ")
          passwd=input("Enter password: ")
          c1.execute("select * from user_data where user='"+user+"'")
          pas=c1.fetchall()
          if passwd==pas[0][1] :
            script2()
          else:
              print(' Wrong Password ')
      elif choice2==2 :
          user=input("Create Username : ")
          passwd=input("Create Password : ")
          c1.execute("insert into user_data values ('"+user+"','"+passwd+"')")
          print('Account Created')
          script2()
      restart = input("Press Y to restart or N: ")
      if restart=='yes' or restart=='y' or restart=='Y':
          print('')
          script()
      elif restart=='N' or restart=='no' or restart=='n':
          print("Closing")
script()
