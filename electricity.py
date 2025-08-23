from tkinter import*
import math
import random
import os
from tkinter import messagebox




class Electricity:
    def __init__(self,root):
        self.root = root
        self.root.title("WELCOME")
        self.root.geometry("1350x700+0+0")
        bg_color = "cyan" 
        T1 = Frame(self.root,width=1350,padx=15,bg=bg_color, bd=15,relief=GROOVE)
        T1.pack(side=TOP)
        self.root.lblT1 = Label(T1,bg=bg_color, width=40,font=('arial',40,'bold'),text="\tWELCOME TO ELECTRIC STORE\t",padx=12)
        self.root.lblT1.grid()
        MENU = LabelFrame(self.root,bd=15,bg=bg_color,width=1350,height=700,relief=GROOVE)
        MENU.pack(fill=X)
        OPT = Label(MENU,font=("arial",40,"bold","underline"),bg=bg_color,text="MENU")
        OPT.place(x=600,y=50)
        BUT=Button(MENU,bd=10,width=20,relief=GROOVE,text="Make Bill",command=self.window,font=("arial",20,"bold"))
        BUT.place(x=500,y=150)
        LIST=Button(MENU,bd=10,width=20,relief=GROOVE,text="LIST",font=("arial",20,"bold"))
        LIST.place(x=500,y=230)
        DEL=Button(MENU,bd=10,width=20,relief=GROOVE,text="DELETE",font=("arial",20,"bold"))
        DEL.place(x=500,y=310)
        EXIT=Button(MENU,bd=10,width=20,relief=GROOVE,text="EXIT",command = self.main_exit,font=("arial",20,"bold"))
        EXIT.place(x=500,y=390)
        

#*******************************FRAME*********************************************#
    def main_exit(self):
        op=messagebox.askyesno("EXIT","Do you really want to exit?")
        if op>0:
            self.root.destroy()

    def window(self):
        self.window = Toplevel(self.root)
        

        bg_color="#074463"
        
        TitleFrame = Frame(self.window,width=1350,padx=15,bg=bg_color, bd=15,relief=RIDGE)
        TitleFrame.pack(side=TOP)

        self.lblTitle = Label(TitleFrame,bg=bg_color,fg="gold", width=40,font=('arial',40,'bold'),text="\tElectric Shop Management Software\t",padx=12)
        self.lblTitle.grid()

#**************************************Variables**********************************#
        self.Switch = IntVar()
        self.Circuits = IntVar()
        self.Bulb = IntVar()
        self.LED = IntVar()
        self.Cable = IntVar()
        self.Capacitor = IntVar()
        self.Battery = IntVar()

        self.Condensor = IntVar()
        self.Charger = IntVar()
        self.Socket = IntVar()
        self.Tubelight = IntVar()
        self.Fan = IntVar()
        self.Invertor = IntVar()
        self.Stabilizer = IntVar()
        
        self.Remote = IntVar()
        self.Barrings = IntVar()
        self.MCB = IntVar()
        self.Nut = IntVar()
        self.Fuse = IntVar()
        self.Tools = IntVar()
        self.Resistor = IntVar()
        
        self.Name = StringVar()
        self.Phone = StringVar()
        self.Bill = StringVar()
        x=random.randint(1000,9999)
        self.Bill.set(str(x))
        self.Search  = StringVar()
        self.Price = StringVar()
        self.Tax = StringVar()

    


        F1 = LabelFrame(self.window,text="Customer Details",bd=8,bg=bg_color,fg="gold",font=("arial",15,"bold"))
        F1.pack(side=TOP)

        Name_lbl = Label(F1,text="Customer Name",bg=bg_color,fg="white",font=("arial",18,"bold")).grid(row=0,column=0,padx=12,pady=5)
        Name_txt = Entry(F1,width=18,textvariable=self.Name,font=("arial",12,"bold"),bd=7,relief=RIDGE).grid(row=0,column=1,padx=12,pady=5)

        Phone_lbl = Label(F1,text="Phone Number",bg=bg_color,fg="white",font=("arial",18,"bold")).grid(row=0,column=2,padx=12,pady=5)
        Phone_txt = Entry(F1,width=18,textvariable=self.Phone,font=("arial",12,"bold"),bd=7,relief=RIDGE).grid(row=0,column=3,padx=12,pady=5)

        Bill_lbl = Label(F1,text="Bill Number",bg=bg_color,fg="white",font=("arial",18,"bold")).grid(row=0,column=4,padx=12,pady=5)
        Bill_txt = Entry(F1,width=18,textvariable=self.Bill,font=("arial",12,"bold"),bd=7,relief=RIDGE).grid(row=0,column=5,padx=12,pady=5)

        Bill_btn = Button(F1,text="Search",width=12,bd=7,font=("arial",12,"bold")).grid(row=0,column=6,padx=14,pady=5)

#************************************BILL MENU************************************#


        Bill_Menu = LabelFrame(self.window,text="Bill Menu",width=1350,height=120,bd=10,bg=bg_color,fg="gold",font=("arial",20,"bold"))
        Bill_Menu.pack(side=BOTTOM,fill=X)

        F5 = Frame(self.window,bd=15,relief=RIDGE)
        F5.place(x=986,y=185,width=380,height=390)

        bill_title = Label(F5,text="Bill Area",font=("arial",18,"bold"),bd=7,relief=RIDGE)
        bill_title.pack(side=TOP,fill=X)

        scrol_y = Scrollbar(F5,orient=VERTICAL)
        self.txtarea = Text(F5,yscrollcommand=scrol_y.set)
        scrol_y.pack(side=RIGHT,fill=Y)
        scrol_y.config(command=self.txtarea.yview)
        self.txtarea.pack(fill=BOTH,expand=1)

        Price_lbl = Label(Bill_Menu,text="Total Accessories Price",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=0,column=0,padx=20,pady=4,sticky='w')
        Price_txt = Entry(Bill_Menu,width=18,textvariable=self.Price,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=0,column=1,padx=10,pady=4)

        Tax_lbl = Label(Bill_Menu,text="Total Tax on Accessories",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=1,column=0,padx=20,pady=4,sticky='w')
        Tax_txt = Entry(Bill_Menu,width=18,textvariable=self.Tax,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=1,column=1,padx=10,pady=4)

        Btn_frme = Frame(Bill_Menu,bd=10,relief=GROOVE)
        Btn_frme.place(x=495,width=850,height=80)

        
                                                                                                                 
         
#************************************FRAME-F2*************************************#


        bg_color = "#074463"

        F2 = LabelFrame(self.window,width=300,height=400,text="Electronic Accessories",bd=8,bg=bg_color,fg="gold",font=("arial",20,"bold"))
        F2.pack(side=LEFT)

        Switch_lbl = Label(F2,text="Switch",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=0,column=0,padx=10,pady=10,sticky='w')
        Switch_txt = Entry(F2,width=10,textvariable=self.Switch,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=0,column=1,padx=10,pady=10)
        
        Circuits_lbl = Label(F2,text="Circuit",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=1,column=0,padx=10,pady=10,sticky='w')
        Circuits_txt = Entry(F2,width=10,textvariable=self.Circuits,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=1,column=1,padx=10,pady=10)
        
        Bulb_lbl = Label(F2,text="Bulb",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=2,column=0,padx=10,pady=10,sticky='w')
        Bulb_txt = Entry(F2,width=10,textvariable=self.Bulb,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=2,column=1,padx=10,pady=10)
        
        LED_lbl = Label(F2,text="LED light",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=3,column=0,padx=10,pady=10,sticky='w')
        LED_txt = Entry(F2,width=10,textvariable=self.LED,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=3,column=1,padx=10,pady=10)
        
        Cable_lbl = Label(F2,text="Cable",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=4,column=0,padx=10,pady=10,sticky='w')
        Cable_txt = Entry(F2,width=10,textvariable=self.Cable,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=4,column=1,padx=10,pady=10)
        
        Capacitor_lbl = Label(F2,text="Capacitor",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=5,column=0,padx=10,pady=10,sticky='w')
        Capacitor_txt = Entry(F2,width=10,textvariable=self.Capacitor,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=5,column=1,padx=10,pady=10)
        
        Battery_lbl = Label(F2,text="Battery",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=6,column=0,padx=10,pady=10,sticky='w')
        Battery_txt = Entry(F2,width=10,textvariable=self.Battery,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=6,column=1,padx=10,pady=10)
        
#***********************************FRAME-F3**************************************#

        F3 = LabelFrame(self.window,text="Electronic Accessories",width=300,height=400,bd=8,bg=bg_color,fg="gold",font=("arial",20,"bold"))
        F3.pack(side=LEFT)

        Condensor_lbl = Label(F3,text="Condensor",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=0,column=0,padx=10,pady=10,sticky='w')
        Condensor_txt = Entry(F3,width=10,textvariable=self.Condensor,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=0,column=1,padx=10,pady=10)
        
        Charger_lbl = Label(F3,text="Charger",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=1,column=0,padx=10,pady=10,sticky='w')
        Charger_txt = Entry(F3,width=10,textvariable=self.Charger,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=1,column=1,padx=10,pady=10)
        
        Socket_lbl = Label(F3,text="Socket",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=2,column=0,padx=10,pady=10,sticky='w')
        Socket_txt = Entry(F3,width=10,textvariable=self.Socket,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=2,column=1,padx=10,pady=10)
        
        Tubelight_lbl = Label(F3,text="Tubelight",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=3,column=0,padx=10,pady=10,sticky='w')
        Tubelight_txt = Entry(F3,width=10,textvariable=self.Tubelight,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=3,column=1,padx=10,pady=10)
        
        Fan_lbl = Label(F3,text="Fan",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=4,column=0,padx=10,pady=10,sticky='w')
        Fan_txt = Entry(F3,width=10,textvariable=self.Fan,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=4,column=1,padx=10,pady=10)
        
        Invertor_lbl = Label(F3,text="Invertor",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=5,column=0,padx=10,pady=10,sticky='w')
        Invertor_txt = Entry(F3,width=10,textvariable=self.Invertor,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=5,column=1,padx=10,pady=10)
        
        Stabilizer_lbl = Label(F3,text="Stabilizer",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=6,column=0,padx=10,pady=10,sticky='w')
        Stabilizer_txt = Entry(F3,width=10,textvariable=self.Stabilizer,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=6,column=1,padx=10,pady=10)
        
#************************************FRAME-F4**************************************#

        F4 = LabelFrame(self.window,text="Electronic Accessories",width=300,height=400,bd=8,bg=bg_color,fg="gold",font=("arial",20,"bold"))
        F4.pack(side=LEFT)

        Remote_lbl = Label(F4,text="Remote",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=0,column=0,padx=10,pady=10,sticky='w')
        Remote_txt = Entry(F4,width=10,textvariable=self.Remote,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=0,column=1,padx=10,pady=10)
        
        Barrings_lbl = Label(F4,text="Barrings",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=1,column=0,padx=10,pady=10,sticky='w')
        Barrings_txt = Entry(F4,width=10,textvariable=self.Barrings,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=1,column=1,padx=10,pady=10)
        
        MCB_lbl = Label(F4,text="MCB",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=2,column=0,padx=10,pady=10,sticky='w')
        MCB_txt = Entry(F4,width=10,textvariable=self.MCB,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=2,column=1,padx=10,pady=10)
        
        Nut_lbl = Label(F4,text="Nut",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=3,column=0,padx=10,pady=10,sticky='w')
        Nut_txt = Entry(F4,width=10,textvariable=self.Nut,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=3,column=1,padx=10,pady=10)
        
        Fuse_lbl = Label(F4,text="Fuse",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=4,column=0,padx=10,pady=10,sticky='w')
        Fuse_txt = Entry(F4,width=10,textvariable=self.Fuse,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=4,column=1,padx=10,pady=10)
        
        Tools_lbl = Label(F4,text="Tool box",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=5,column=0,padx=10,pady=10,sticky='w')
        Tools_txt = Entry(F4,width=10,textvariable=self.Tools,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=5,column=1,padx=10,pady=10)
        
        Resistor_lbl = Label(F4,text="Resistor",bg=bg_color,fg="white",font=("arial",16,"bold")).grid(row=6,column=0,padx=10,pady=10,sticky='w')
        Resistor_txt = Entry(F4,width=10,textvariable=self.Resistor,font=("arial",12,"bold"),bd=5,relief=RIDGE).grid(row=6,column=1,padx=10,pady=10)

        bg_color = "cadet blue"

        Total_btn = Button(Btn_frme,command=self.total,text="TOTAL",bg=bg_color,width=13,bd=10,font=("arial",16,"bold")).grid(row=0,column=0,padx=6)
                                                                                                        

        GBILL_btn = Button(Btn_frme,command=self.Bill_Area,text="Generate Bill",bg=bg_color,width=13,bd=10,font=("arial",16,"bold")).grid(row=0,column=1,padx=6)

        Clear_btn = Button(Btn_frme,text="CLEAR",command=self.clear_data,bg=bg_color,width=13,bd=10,font=("arial",16,"bold")).grid(row=0,column=2,padx=6)

        Exit_btn = Button(Btn_frme,text="EXIT",command=self.exit,bg=bg_color,width=13,bd=10,font=("arial",16,"bold")).grid(row=0,column=3,padx=6)
        self.welcome_bill()
    
     
    
    def total(self):

        self.sw = self.Switch.get()*100
        self.ci = self.Circuits.get()*300
        self.bu = self.Bulb.get()*150
        self.led = self.LED.get()*600
        self.ca = self.Cable.get()*230
        self.cap = self.Capacitor.get()*175
        self.ba = self.Battery.get()*50
        self.co = self.Condensor.get()*200
        self.ch = self.Charger.get()*75
        self.so = self.Socket.get()*125
        self.tu = self.Tubelight.get()*400
        self.fa = self.Fan.get()*550
        self.inv = self.Invertor.get()*1750
        self.st = self.Stabilizer.get()*700
        self.re = self.Remote.get()*95
        self.bar = self.Barrings.get()*255
        self.mcb = self.MCB.get()*350
        self.nut = self.Nut.get()*188
        self.fu = self.Fuse.get()*450
        self.to = self.Tools.get()*1999
        self.res = self.Resistor.get()*840
        self.total_price=float(
                           self.sw+
                           self.ci+ 
                           self.bu+ 
                           self.led+ 
                           self.ca+
                           self.cap+ 
                           self.ba+
                           self.co+ 
                           self.ch+ 
                           self.so+
                           self.tu+
                           self.fa+ 
                           self.inv+ 
                           self.st+
                           self.re+
                           self.bar+ 
                           self.mcb+ 
                           self.nut+ 
                           self.fu+ 
                           self.to+ 
                           self.res 
                           )
        self.Price.set("Rs. "+str(self.total_price))
        self.items_tax = round((self.total_price*0.1),2)
        self.Tax.set("Rs. "+str(self.items_tax))

        self.Amount = float(self.total_price+
                            self.items_tax
                            )


    def welcome_bill(self):
        self.txtarea.delete('1.0',END)
        self.txtarea.insert(END,"\tWELCOME to Electric Store\n")
        self.txtarea.insert(END,f"\n Bill Number : {self.Bill.get()}")
        self.txtarea.insert(END,f"\n Customer Name : {self.Name.get()}")
        self.txtarea.insert(END,f"\n Phone Number : {self.Phone.get()}")
        self.txtarea.insert(END,f"\n ****************************************")
        self.txtarea.insert(END,f"\n Items\t\tQuantity\t\tPrice")
        self.txtarea.insert(END,f"\n ****************************************")

    def Bill_Area(self):
        self.root.withdraw()
        if self.Name.get()=="" or self.Phone.get()=="":
            messagebox.showerror("Error","Customer details are must")
            
        elif self.Price.get()=="Rs. 0.0":
            messagebox.showerror("Error","No items purchased")
        else:
            self.welcome_bill()
            if self.Switch.get()!=0:
                self.txtarea.insert(END,f"\n Switch\t\t{self.Switch.get()}\t\t{self.sw}")
            if self.Circuits.get()!=0:
                self.txtarea.insert(END,f"\n Circuits\t\t{self.Circuits.get()}\t\t{self.ci}")
            if self.Bulb.get()!=0:
                self.txtarea.insert(END,f"\n Bulb\t\t{self.Bulb.get()}\t\t{self.bu}")
            if self.LED.get()!=0:
                self.txtarea.insert(END,f"\n LED\t\t{self.LED.get()}\t\t{self.led}")
            if self.Cable.get()!=0:
                self.txtarea.insert(END,f"\n Cable\t\t{self.Cable.get()}\t\t{self.ca}")
            if self.Capacitor.get()!=0:
                self.txtarea.insert(END,f"\n Capacitor\t\t{self.Capacitor.get()}\t\t{self.cap}")
            if self.Battery.get()!=0:
                self.txtarea.insert(END,f"\n Battery\t\t{self.Battery.get()}\t\t{self.ba}")
            if self.Condensor.get()!=0:
                self.txtarea.insert(END,f"\n Condensor\t\t{self.Condensor.get()}\t\t{self.co}")
            if self.Charger.get()!=0:
                self.txtarea.insert(END,f"\n Charger\t\t{self.Charger.get()}\t\t{self.ch}")
            if self.Socket.get()!=0:
                self.txtarea.insert(END,f"\n Socket\t\t{self.Socket.get()}\t\t{self.so}")
            if self.Tubelight.get()!=0:
                self.txtarea.insert(END,f"\n Tubelight\t\t{self.Tubelight.get()}\t\t{self.tu}")
            if self.Fan.get()!=0:
                self.txtarea.insert(END,f"\n Fan\t\t{self.Fan.get()}\t\t{self.fa}")
            if self.Invertor.get()!=0:
                self.txtarea.insert(END,f"\n Invertor\t\t{self.Invertor.get()}\t\t{self.inv}")
            if self.Stabilizer.get()!=0:
                self.txtarea.insert(END,f"\n Stabilizer\t\t{self.Stabilizer.get()}\t\t{self.st}")
            if self.Remote.get()!=0:
                self.txtarea.insert(END,f"\n Remote\t\t{self.Remote.get()}\t\t{self.re}")
            if self.Barrings.get()!=0:
                self.txtarea.insert(END,f"\n Barrings\t\t{self.Barrings.get()}\t\t{self.bar}")
            if self.MCB.get()!=0:
                self.txtarea.insert(END,f"\n MCB\t\t{self.MCB.get()}\t\t{self.mcb}")
            if self.Nut.get()!=0:
                self.txtarea.insert(END,f"\n Nut\t\t{self.Nut.get()}\t\t{self.nut}")
            if self.Fuse.get()!=0:
                self.txtarea.insert(END,f"\n Fuse\t\t{self.Fuse.get()}\t\t{self.fu}")
            if self.Tools.get()!=0:
                self.txtarea.insert(END,f"\n Tool Box\t\t{self.Tools.get()}\t\t{self.to}")
            if self.Resistor.get()!=0:
                self.txtarea.insert(END,f"\n Resistor\t\t{self.Resistor.get()}\t\t{self.res}")

            if self.Tax.get()!="Rs. 0.0":
                self.txtarea.insert(END,f"\n ****************************************")
                self.txtarea.insert(END,f"\n Items Tax : \t\t\t{self.Tax.get()}")
                self.txtarea.insert(END,f"\n ****************************************")
 
    
            self.txtarea.insert(END,f"\n ****************************************")
            self.txtarea.insert(END,f"\n Total Bill : \t\t\t Rs. {str(self.Amount)}")
            self.txtarea.insert(END,f"\n ****************************************")
            self.save()
            

    
    def save(self):
        op=messagebox.askyesno("Save Bill","Do you want to save the Bill?")
        if op>0:
            self.bill_data=self.txtarea.get('1.0',END)
            f1=open("Customer/"+str(self.Bill.get())+".txt","w")
            f1.write(self.bill_data)
            f1.close()
            messagebox.showinfo("Saved",f"Bill no. : {self.Bill.get()} saved successfully")
        else:
            return

    def find(self):
        present="no"
        for i in os.listdir("Customer/"):
            if i.split('.')[0]==self.Search.get():
                f1=open(f"Customer/{i}","r")
                self.txtarea.delete('1.0',END)
                for d in f1:
                    self.txtarea.insert(END,d)
                f1.close()
                present="yes"
        if present=="no":
            messagebox.showerror("Error","Invalid Bill No.")
        
    def clear_data(self):
        self.root.withdraw()
        op=messagebox.askyesno("CLEAR","Do you really want to clear data?")
        if op>0:

            self.Switch.set(0)
            self.Circuits.set(0)
            self.Bulb.set(0)
            self.LED.set(0)
            self.Cable.set(0)
            self.Capacitor.set(0)
            self.Battery.set(0)

            self.Condensor.set(0)
            self.Charger.set(0)
            self.Socket.set(0)
            self.Tubelight.set(0)
            self.Fan.set(0)
            self.Invertor.set(0)
            self.Stabilizer.set(0)
                
            self.Remote.set(0)
            self.Barrings.set(0)
            self.MCB.set(0)
            self.Nut.set(0)
            self.Fuse.set(0)
            self.Tools.set(0)
            self.Resistor.set(0)
                
            self.Name.set("")
            self.Phone.set("")
            self.Bill.set("")
            x=random.randint(1000,10000)
            self.Bill.set(str(x))
            self.Search.set("")
            self.Price.set("")
            self.Tax.set("")

            self.welcome_bill()
                
    def exit(self):
        self.root.deiconify()
        self.window.destroy()










        
#************************************WIDGET***************************************#



root = Tk()
obj = Electricity(root)
root.mainloop()
