from idlelib.macosx import hideTkConsole
from tkinter import *
from tkinter.messagebox import *
import math as m



import exception

#some useful variables
font=('verdana',22,'bold underline')


#important functions
def clear():
    ex=textField.get()
    ex=ex[0:len(ex)-1]
    textField.delete(0, END)
    textField.insert(0, ex)
def all_clear():
    textField.delete(0, END)
def click_btn_function(event, Exception=None):
    print("btn clicked")
    b=event.widget
    text=b['text']
    print(text)

    if text=='=':
        try :
            ex = textField.get()
            anser=eval(ex)
            textField.delete(0, END)
            textField.insert(0,  anser)
        except Exception as e:
            print("Error..",e)
            showerror("Error..",e)
        return


    textField.insert(END,text)

#creating a window
window=Tk()
window.title('My Calculator')
window.geometry('490x640')



#picture label
pic=PhotoImage(file='image/calci.png')
headingLabel=Label(window,image=pic)
headingLabel.pack(side=TOP,pady=10)



#heading label
heading=Label(window,text='My Calculator',font=font)
heading.pack(side=TOP)


#textfiled
textField=Entry(window,font=font,justify=CENTER)
textField.pack(side=TOP,pady=10,fill=X,padx=10)

#buttons
buttonFrame=Frame(window)
buttonFrame.pack(side=TOP)

#adding button
temp = 1
for i in range(0,3):
    for j in range(0,3):
        btn=Button(buttonFrame,text=str(temp),font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')

        btn.grid(row=i,column=j,padx=5,pady=5)
        temp=temp+1
        btn.bind('<Button-1>',click_btn_function)

zeroBTN=Button(buttonFrame,text="0",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
zeroBTN.grid(row=3,column=0,padx=3,pady=3)

dotBTN=Button(buttonFrame,text=".",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
dotBTN.grid(row=3,column=1,padx=3,pady=3)

equalBTN=Button(buttonFrame,text="=",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
equalBTN.grid(row=3,column=2,padx=3,pady=3)



pluslBTN=Button(buttonFrame,text="+",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
pluslBTN.grid(row=0,column=3,padx=3,pady=3)

minuslBTN=Button(buttonFrame,text="-",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
minuslBTN.grid(row=1,column=3,padx=3,pady=3)

multlBTN=Button(buttonFrame,text="*",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
multlBTN.grid(row=2,column=3,padx=3,pady=3)

divideBTN=Button(buttonFrame,text="/",font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
divideBTN.grid(row=3,column=3,padx=3,pady=3)


clrBTN=Button(buttonFrame,text="<--",font=font,width=11,relief='ridge',activebackground='orange',activeforeground='white',command=clear)
clrBTN.grid(row=4,column=0,padx=3,pady=3,columnspan=2)



allclrBTN=Button(buttonFrame,text="AC",font=font,width=11,relief='ridge',activebackground='orange',activeforeground='white',command=all_clear)
allclrBTN.grid(row=4,column=2,padx=3,pady=3,columnspan=2)

#binding all btns
pluslBTN.bind('<Button-1>',click_btn_function)
minuslBTN.bind('<Button-1>',click_btn_function)
multlBTN.bind('<Button-1>',click_btn_function)
divideBTN.bind('<Button-1>',click_btn_function)
zeroBTN.bind('<Button-1>',click_btn_function)
dotBTN.bind('<Button-1>',click_btn_function)
equalBTN.bind('<Button-1>',click_btn_function)


################################################################## functions for normal calculator end
#functions for scientific calculator begins
scFrame=Frame(window)

sqrBTN=Button(scFrame,text='SQRT',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
sqrBTN.grid(row=0,column=0,padx=3,pady=3)


powBTN=Button(scFrame,text='Pow',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
powBTN.grid(row=0,column=1,padx=3,pady=3)

factBTN=Button(scFrame,text='Fact',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
factBTN.grid(row=0,column=2,padx=3,pady=3)

radBTN=Button(scFrame,text='toRad',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
radBTN.grid(row=0,column=3,padx=3,pady=3)

degBTN=Button(scFrame,text='toDeg',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
degBTN.grid(row=0,column=4,padx=3,pady=3)

signBTN=Button(scFrame,text='sign'
                            '',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
signBTN.grid(row=0,column=5,padx=3,pady=3)

cosBTN=Button(scFrame,text='cos',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
cosBTN.grid(row=0,column=6,padx=3,pady=3)

tanBTN=Button(scFrame,text='tan ',font=font,width=5,relief='ridge',activebackground='orange',activeforeground='white')
tanBTN.grid(row=0,column=7,padx=3,pady=3)










normalcalc = True
def calculate_sc(event):
   print('btn..')
   btn=event.widget
   text=btn['text']
   print(text)
   ex=textField.get()
   answer=''

   if text=='toDeg':
       print("cal degree")
       answer=str(m.degrees(float(ex)))
   elif text=='toRad':
        print('radian')
        answer=str(m.radians(float(ex)))
   elif text=='Fact':
        print("cal factoria")
        answer=str(m.factorial(int(ex)))

   elif text=='sign':
        print("cal sin")
        answer=str(m.sin(m.radians(int(ex))))

   elif text=='cos':
        print("cal cos")
        answer = str(m.cos(m.radians(int(ex))))

   elif text=='tan':
        print("cal tan")
        answer=str(m.tan(m.radians(int(ex))))


   elif text=='sqrt':
        print('sqrt')
        answer = str(m.sqrt(m.radians(int(ex))))







   elif text=='pow':
        print('pow')
        base,pow=ex.split(',')
        print(base)
        print(pow)
        answer=m.pow(int(base),int(pow))

   textField.delete(0,END)
   textField.insert(0,answer)

def sc_click():
    global normalcalc
if  normalcalc:
     #sc....
    buttonFrame.pack_forget()
    #add sc frame
    scFrame.pack(side=TOP)
    buttonFrame.pack(side=TOP)

    print("show sc")
    normalcalc=False
else:
    print('show normal')
    scFrame.pack(side=TOP)
    window.geometry('490x640')
    normalcalc = True



#end functions
#binding sc buttons
sqrBTN.bind('<Button-1>',calculate_sc)
powBTN.bind('<Button-1>',calculate_sc)
factBTN.bind('<Button-1>',calculate_sc)
radBTN.bind('<Button-1>',calculate_sc)
degBTN.bind('<Button-1>',calculate_sc)
signBTN.bind('<Button-1>',calculate_sc)
cosBTN.bind('<Button-1>',calculate_sc)
tanBTN.bind('<Button-1>',calculate_sc)


fontMenu = ('',15)
menubar=Menu(window,font=fontMenu)
fileMenu=Menu(menubar,font=fontMenu)

mode = Menu(menubar,font=fontMenu,tearoff=0)
mode.add_checkbutton(label="scientific Calculator",command=sc_click)

menubar.add_cascade(label="Mode",menu=mode)


window.config(menu=menubar)




















window.mainloop()






















