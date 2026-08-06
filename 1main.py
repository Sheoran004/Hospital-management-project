from tkinter import*
from tkinter import ttk
import random
import datetime
import time 
from tkinter import messagebox
import mysql.connector
class Hospital:
    def __init__(self,root):
        self.root=root
        root.title("Hospital Management System")
        root.geometry("1540x800+0+0")
        
root=Tk()
obj=Hospital(root) 
root.title("Hospital Management System")
root.geometry=("1530x800")
label=Label(root,bd=20,relief=SUNKEN,font=("arial",50,"bold",),text="Hospital management System",fg="red",bg="white")
label.pack(side=TOP,fill=X)
Dataframe=Frame(root,bd=20,relief=SUNKEN)
Dataframe.place(x=0,y=130,width=1530,height=400)
DataframeLeft=LabelFrame(Dataframe,bd=10,relief=SUNKEN,font=("arial",12,"bold"),padx=10,text="Patient Information")
DataframeLeft.place(x=0,y=5,width=980,height=350)
DataframeRight=LabelFrame(Dataframe,bd=10,relief=SUNKEN,font=("arial",12,"bold"),text="Prescription",padx=10)
DataframeRight.place(x=990,y=5,width=460,height=350)
Buttonframe=Frame(root,bd=20,relief=SUNKEN)
Buttonframe.place(x=0,y=530,width=1530,height=70)
detailsframe=Frame(root,bd=20,relief=SUNKEN)
detailsframe.place(x=0,y=600,width=1530,height=190)

labeltablet=Label(DataframeLeft,text="Names OF Tablets:",font=("arial",12,"bold"),padx=2,pady=6)
labeltablet.grid(row=0,column=0,sticky=W)
comnametablet=ttk.Combobox(DataframeLeft,font=("arial",12,"bold"),state="readonly",width=33)
comnametablet["value"]=("Paracetamol","Corna Vaccine","Nice","Orasore","crocin","amoxicillin","Amlodipine")
comnametablet.current(0)
comnametablet.grid(row=0,column=1)
labelref=Label(DataframeLeft,text="Refrence NO:",font=("arial",12,"bold"),padx=2)
labelref.grid(row=1,column=0,sticky=W)
txtref=Entry(DataframeLeft,font=("arial",13,"bold"),width=35)
txtref.grid(row=1,column=1)
labeldose=Label(DataframeLeft,text="Dose:",font=("arial",12,"bold"),padx=2,pady=4)
labeldose.grid(row=2,column=0,sticky=W)
txtdose=Entry(DataframeLeft,font=("arial",13,"bold"),width=35)
txtdose.grid(row=2,column=1)
labeltablets=Label(DataframeLeft,text="No OF Tablets:",font=("arial",12,"bold"),padx=2,pady=6)
labeltablets.grid(row=3,column=0,sticky=W)
txttablets=Entry(DataframeLeft,font=("arial",13,"bold"),width=35)
txttablets.grid(row=3,column=1)
labellot=Label(DataframeLeft,text="LOT:",font=("arial",12,"bold"),padx=2,pady=6)
labellot.grid(row=4,column=0,sticky=W)
txtlot=Entry(DataframeLeft,font=("arial",13,"bold"),width=35)
txtlot.grid(row=4,column=1)
root.mainloop()  