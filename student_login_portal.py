
sub={}
marks={}
total=0
def login():
    id=str(input("enter you id : "))
    pwd=int(input("enter the password : "))
    if id=="harsha" and pwd==994524:
        print("you have succesfully login the portal: ")
    else :
        print("login failed : please enter the login id and pws correctly")
        exit(0)
        
def enter_the_marks():
    n=int(input("enter the number  of subjects : "))
    for i in range(n) :
        subject=str(input("enter the name of the subject :  "))
        mark=int(input("enter the marks : "))
        sub[i]=subject
        marks[i]=mark
    return n 
def calculate():
    total=0
    for i in marks:
        total = total + marks[i]
    print(f" the total score is {total}")
    return total

def grade(result,n):
    avg = result/n
    print("the average marks is : ",avg)
    rating=""
    if avg < 60 :
        rating="C"
        return rating
    elif 60 < avg <=70 :
        rating="C+"
        return rating
    elif 70 < avg <=75:
        rating="B"
        return rating
    elif 75 < avg <= 80:
        rating = "B+"
        return rating
    elif 80 < avg <= 85:
        rating="A"
        return rating
    elif 85 < avg <= 90:
        rating="A+"
        return rating
    elif 90 < avg <= 95 :
        rating="A++"
        return rating
    else :
        print("the student have avg of more than 95, so he is in distinction")
        exit(0)
print("welcome to th student protal : ")
login()
no_of_subjects=enter_the_marks()
result=calculate()
alpa_indication=grade(result,no_of_subjects)
print("the grade of the student is ",alpa_indication)


        