

class Student:
    def __init__(self,Id,name,usn,branch,mark):
        self.Id=Id
        self.name=name
        self.usn=usn
        self.branch=branch
        self.mark=mark
    
    def Display(self):
        print('='*40)
        print(f"ID : {self.Id}")
        print(f"Name  : {self.name}")
        print(f"USN : {self.usn}")
        print(f"Mark : {self.mark}")
        print('='*40)

class StudentManagementSystem:
    def __init__(self):
        self.student=dict()


    def add_student(self):
        name=input("Enter The Name :")
        usn=input("Enter the USN :")
        mark=input("Enter the Mark")
        for i in self.student:
            if i.usn==usn:
                print(f"student with USN {usn} is already there")
                return
        self.student[usn]=Student(len(self.student)+1,name,usn,"CSE",mark)
        print(f"student {name} added successfully")
    

    def all_student(self):
        if len(self.student)==0:
            print("No student is there")
            return
        for i in self.student:
            self.student[i].Display()
    
    def search_student(self):
        usn=input("Enter the USN to search :")
        if usn in self.student:
            self.student[usn].Display()
        else:
            print(f"student with USN {usn} is not found")
            return
        self.student[usn].Display()
    
    def delete_student(self):
        usn=input("Enter the USN to delete :")
        if usn in self.student:
            del self.student[usn]
            print(f"student with USN {usn} is deleted successfully")
        else:
            print(f"student with USN {usn} is not found")
            return

        self.student[usn].Display()
    
    def update_student(self):
        usn=input("Enter the USN to update :")
        if usn in self.student:
            name=input("Enter The Name :")
            mark=input("Enter the Mark")
            self.student[usn].name=name
            self.student[usn].mark=mark
            print(f"student with USN {usn} is updated successfully")
        else:
            print(f"student with USN {usn} is not found")
            return

        self.student[usn].Display()


    def make_file(self):
        try:
            with open("student.txt","x") as f:
                for i in self.student:
                    f.write(f"================================================================================================")
                    f.write(f"ID : {self.student[i].Id}\n")
                    f.write(f"Name  : {self.student[i].name}\n")    
                    f.write(f"USN : {self.student[i].usn}\n")
                    f.write(f"Branch : {self.student[i].branch}\n")
                    f.write(f"Mark : {self.student[i].mark}\n")
                    f.write(f"================================================================================================\n")
            print("File created successfully")
        except Exception as e:
            print(f"Error in creating file: {e}")
        finally:
            f.close()
            print("File closed successfully")
    
    def read_file(self):
        try:
            with open("student.txt","r") as f:
                print(f.read())
        except Exception as e:
            print(f"Error in reading file: {e}")
        finally:
            f.close()
            print("File closed successfully")
    
    def mark_list(self):
        if len(self.student)==0:
            print("No student is there")
            return
        mark_list=[]
        for i in self.student:
            mark_list.append(int(self.student[i].mark))
        mark_list.sort(reverse=True)
        print("Top 3 students are :")
        for i in range(3):
            for j in self.student:
                if int(self.student[j].mark)==mark_list[i]:
                    self.student[j].Display()
                    break
            print("="*40)

    def exit(self):
        print("Exiting the program...")
        exit()

class Menu:
    
    def __init__(self):
        self.sms=StudentManagementSystem()
    
    def display_menu(self):
        print("="*40)
        print("1. Add Student")
        print("2. All Student")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Update Student")
        print("6. Make File")
        print("7. Read File")
        print("8. Mark List")
        print("9. Exit")
        print("="*40)
    
    def run(self):
        while True:
            self.display_menu()
            choice=input("Enter your choice :")
            if choice=='1':
                self.sms.add_student()
            elif choice=='2':
                self.sms.all_student()
            elif choice=='3':
                self.sms.search_student()
            elif choice=='4':
                self.sms.delete_student()
            elif choice=='5':
                self.sms.update_student()
            elif choice=='6':
                self.sms.make_file()
            elif choice=='7':
                self.sms.read_file()
            elif choice=='8':
                self.sms.mark_list()
            elif choice=='9':
                self.sms.exit()
            else:
                print("Invalid Choice")

if __name__=="__main__":
    menu=Menu()
    menu.run()