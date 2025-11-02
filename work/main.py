from tkinter import *
from PIL import Image, ImageTk
window = Tk()

window.geometry('400x340')
window.title('Login-Signup[SYSTEME]')
window.resizable(False,False)

############################ fonction #################

def on1(event=None):
    btn_login.config(background='black',foreground='white')

def lv1(event=None):
     btn_login.config(background='white',foreground='black')



def on2(event=None):
    btn_signup.config(background='black',foreground='white')

def lv2(event=None):
     btn_signup.config(background='white',foreground='black')

def hide(event=None):
     window.geometry('400x340')


def log(even=None):
     window.geometry('630x340')
     b1=Button(window,
               text='<',
               height=21,
               bd=0,
               relief=SOLID,
               bg='white',
               cursor='hand2',
               command=hide
               )
     b1.place(x=610,y=6)

     F1=Frame(window,bg='white',bd=0,relief=SOLID)
     F1.place(x=400,y=5,width=205,height=330)
     
     l=Label(F1,text='Login System',fg='#AB46D2',bg='white',font=('times for roman',12))
     l.place(x=10,y=10)

     l1=Label(F1,text='Username :',fg='black',font=('times for roman',12))
     l1.place(x=10,y=50)
     e1=Entry(F1,fg='black',font=('times for roman',12))
     e1.place(x=10,y=80)

     l2=Label(F1,text='Email :',fg='black',font=('times for roman',12))
     l2.place(x=10,y=110)
     e2=Entry(F1,fg='black',font=('times for roman',12))
     e2.place(x=10,y=140)

     l3=Label(F1,text='Password :',fg='black',font=('times for roman',12))
     l3.place(x=10,y=170)
     e3=Entry(F1,fg='black',font=('times for roman',12))
     e3.place(x=10,y=200)

     B1=Button(F1,text='login',bg='white',font=('times for roman',12),width=19)
     B1.place(x=10,y=235)

     B2=Button(F1,text='signup',bg='white',font=('times for roman',12),width=19)
     B2.place(x=10,y=275)




def sin(even=None):
     window.geometry('630x340')
     b1=Button(window,
               text='<',
               height=21,
               bd=0,
               relief=SOLID,
               bg='white',
               cursor='hand2',
               command=hide
               )
     b1.place(x=610,y=6)

     F1=Frame(window,bg='white',bd=0,relief=SOLID)
     F1.place(x=400,y=5,width=205,height=330)
     
     l=Label(F1,text='Signup System',fg='#AB46D2',bg='white',font=('times for roman',12))
     l.place(x=10,y=10)

     l1=Label(F1,text='Username :',fg='black',font=('times for roman',12))
     l1.place(x=10,y=50)
     e1=Entry(F1,fg='black',font=('times for roman',12))
     e1.place(x=10,y=80)

     l2=Label(F1,text='Password-1 :',fg='black',font=('times for roman',12))
     l2.place(x=10,y=110)
     e2=Entry(F1,fg='black',font=('times for roman',12))
     e2.place(x=10,y=140)

     l3=Label(F1,text='Password-2 :',fg='black',font=('times for roman',12))
     l3.place(x=10,y=170)
     e3=Entry(F1,fg='black',font=('times for roman',12))
     e3.place(x=10,y=200)

     B1=Button(F1,text='login',bg='white',font=('times for roman',12),width=19)
     B1.place(x=10,y=235)

     B2=Button(F1,text='signup',bg='white',font=('times for roman',12),width=19)
     B2.place(x=10,y=275)



###################  button image ################
original1 = Image.open('images/logo.png')
resized1 = original1.resize((270, 200))
logo = ImageTk.PhotoImage(resized1)

original2 = Image.open('images/login.png')
resized2 = original2.resize((90, 70))
login = ImageTk.PhotoImage(resized2)

original3 = Image.open('images/signup.png')
resized3 = original3.resize((90, 70))
signup = ImageTk.PhotoImage(resized3)

original4 = Image.open('images/close.png')
resized4 = original4.resize((50, 50))
close = ImageTk.PhotoImage(resized4)

log_lab=Label(window,image=logo)
log_lab.place(x=90,y=10)
######################################### BUTTONS ########################

btn_login=Button(window,
                text='Login',
                fg='black',
                width='125',
                bg='white',
                cursor='hand2',
                bd=1,
                relief=SOLID,
                image=login,
                compound=TOP,
                command=log
                 )
btn_login.place(x=70,y=233)

btn_signup=Button(window,
                text='Signup',
                fg='black',
                width='125',
                bg='white',
                cursor='hand2',
                bd=1,
                relief=SOLID,
                image=signup,
                compound=TOP,
                command=sin
                 )
btn_signup.place(x=210,y=233)

btn_login.bind('<Enter>',on1)
btn_login.bind('<Leave>',lv1)

btn_signup.bind('<Enter>',on2)
btn_signup.bind('<Leave>',lv2)

window.bind('<Control-v>',hide)






window.mainloop()