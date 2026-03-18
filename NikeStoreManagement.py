from tkinter import *
from tkinter import messagebox as m
from tkinter import filedialog
from tkinter.simpledialog import askstring
from PIL import ImageTk, Image
import json
from tkinter import ttk
import mysql.connector  
from datetime import *
import time


con = mysql.connector.connect(host = 'localhost',
                 username = 'root',
                 password = '16nov007',
                 database = 'nike')

cur = con.cursor()
cur.execute('Create table If Not Exists people(Name varchar(35),pass varchar(35))')
cur.execute('Create table If Not Exists Sales(date date primary key ,shoe_name varchar(10),Cost int,executive varchar(35))')
cur.execute('Create table If Not Exists Shoes(Shoe_id int primary key ,shoe_name varchar(10),Colour varchar(10),Price int,Stock int,Size int)')


try:
    sales = {}
    cur.execute("select * from sales")
    r = cur.fetchall()
    for i in r:
        l = list(i)
        l.pop(0)
        sales[i[0]] = l[:]
    print(sales)
except:
    sales = {}

try:
    shoes = {}
    cur.execute("select * from shoes")
    r = cur.fetchall()
    for i in r:
        l = list(i)
        l.pop(0)
        shoes[i[0]] = l[:]
    print(shoes)
except:
    shoes = {}

try:
    aval_shoe = {}
    cur.execute('select * from shoes where stock>0')
    r = cur.fetchall()
    for i in r :
        l = list(i)
        l.pop(0)
        aval_shoe[i[0]] = l[:]
    print(aval_shoe)
except:
    aval_shoe = {}        


try:
    with open("people.txt") as f:
        data = f.read()
        #if data != 0: 
    login = json.loads(data)
except:
    login = {}

def all():
    win1 = Tk()
    win1.title("Home")
    win1.geometry("800x600+250+60")
    win1.configure(background="black")
    win1.resizable(False, False)

    f1 = Frame(win1)
    f1.pack()

    img = ImageTk.PhotoImage(Image.open("image.png"))

    label = Label(f1, image=img)
    label.pack()

    f2 = Frame(win1, width=100, height=50)
    f2.place(x=350, y=50)

    L1 = Label(f2, text="Welcome!", bg="black", fg="White", font=('', 30))
    L1.pack()

    def sign():
        win1.destroy()
        win = Tk()
        win.title("Sign Up")
        win.geometry("800x600+250+60")
        win.configure(background="black")
        win.resizable(False, False)

        f1 = Frame(win)
        f1.pack()

        img = ImageTk.PhotoImage(Image.open("image.png"))

        label = Label(f1, image=img)
        label.pack()

        f2 = Frame(win, width=100, height=50)
        f2.place(x=350, y=50)

        L1 = Label(f2, text="Sign Up", bg="black", fg="White", font=('', 30))
        L1.pack()

        def ret():
            win.destroy()
            all(0)        

        namez = Label(win, text = "Username: ",fg = 'blue', width = '10')
        namez.place(x = 325, y = 198.5)

        namep = Entry(win, fg = 'black', width = '20')
        namep.place(x = 405, y = 200)

        passz = Label(win, text = "Password: ",fg = 'blue', width = '10')
        passz.place(x = 325, y = 248.5)

        passp = Entry(win,show='*', fg='black', width = '20')
        passp.place(x = 405, y = 250)

        img1 = PhotoImage(file='icons8-back-arrow-24.png')

        b = Button(win,image=img1,command=ret)
        b.place(x = 1,y= 0)

        def sub():
            name = str(namep.get())
            pass1 = str(passp.get())

            if name =='' :
                box = m.showwarning("Warning","Enter a valid username")
            elif pass1 =='':
                box = m.showwarning("Warning ","Don't leave the password box empty.Re-enter password")  
            else:
                if name not in login:
                    box = m.showwarning("Registered","Your account is being registered")
                

                    bix = m.showinfo("","Account has been created")

                    login[name] = pass1
                                
                    with open("people.txt",'w')as f:
                        json.dump(login,f)
                    win.destroy()
                    all()
                else:
                    m.showerror("Error","Account with name already exists!")


        subbn = Button(win, text="Submit", width=10, command=sub)
        subbn.place(x=360, y=325)

        win.mainloop()
    def fn():
        win1.destroy()
        win2 = Tk()
        win2.title("Login")
        win2.geometry("800x600+250+60")
        win2.resizable(False, False)

        bg = ImageTk.PhotoImage(file="red_jordan.jpg")

        canvas = Canvas(win2, width=400, height=300)
        canvas.pack(fill="both", expand=True)

        canvas.create_image(0, 0, image=bg, anchor="nw")

        canvas.create_text(400, 90, text="YOUR ACCOUNT FOR EVERYTHING",fill="white",font=(
            "Times New Roman bold", 24))

        canvas.create_text(230, 210, text="Username",fill="white",
                        font=("Times New Roman bold", 20))

        canvas.create_text(230, 310, text="Password",fill="white",
                        font=("Times New Roman bold", 20))

        Ue = Entry(win2, width=40)
        Ue.place(x=300, y=205)

        Pwe = Entry(win2,show='*', width=40)
        Pwe.place(x=300, y=305)

        def ret():
            win2.destroy()
            all()
        
        
        def sign1():
            win2.destroy()
            win = Tk()
            win.title("Sign Up")
            win.geometry("800x600+250+60")
            win.configure(background="black")
            win.resizable(False, False)

            f1 = Frame(win)
            f1.pack()

            img = ImageTk.PhotoImage(Image.open("image.png"))

            label = Label(f1, image=img)
            label.pack()

            f2 = Frame(win, width=100, height=50)
            f2.place(x=350, y=50)

            L1 = Label(f2, text="Sign Up", bg="black", fg="White", font=('', 30))
            L1.pack()
                            
            def ret():
                win.destroy()
                all()        

            namez = Label(win, text = "Username: ",fg = 'blue', width = '10')
            namez.place(x = 325, y = 198.5)

            namep = Entry(win, fg = 'black', width = '20')
            namep.place(x = 405, y = 200)

            passz = Label(win, text = "Password: ",fg = 'blue', width = '10')
            passz.place(x = 325, y = 248.5)

            passp = Entry(win,show='*', fg='black', width = '20')
            passp.place(x = 405, y = 250)

            img1 = PhotoImage(file='icons8-back-arrow-24.png')

            b = Button(win,image=img1,command=ret)
            b.place(x = 1,y= 0)

            def sub():
                name = str(namep.get())
                pass1 = str(passp.get())

                if name =='':
                    box = m.showwarning("Warning","Enter a valid username")
                elif pass1 =='':
                    box = m.showwarning("Warning ","Don't leave the password box empty.Re-enter password")  
                else:
                    if name not in login:
                        box = m.showwarning("Registered","Your account is being registered")                    

                        bix = m.showinfo("","Account has been created")

                        login[name] = pass1
                                    
                        with open("people.txt",'w')as f:
                            json.dump(login,f)
                        win.destroy()
                        all()
                    else:
                        m.showerror("Error","Account with name already exists!")


            subbn = Button(win, text="Submit", width=10, command=sub)
            subbn.place(x=360, y=325)

            win.mainloop()

                
        def main():
            x = Ue.get()
            y = Pwe.get()

            if x in login:
                val = login[x]
                if y == val:
                    def home():
                        win2.destroy()
                        win3 = Tk()
                        win3.title("Home Page")
                        win3.geometry("800x600+250+60")
                        win3.resizable(False, False)
                        win3.configure(bg="black")

                        bg1 = ImageTk.PhotoImage(file="nikestore.jpeg")

                        canvas = Canvas(win3, width=400, height=300)
                        canvas.create_image(200, 100, image=bg1, anchor="nw")
                        canvas.pack(fill="both", expand=True)
                    

                        f5 = Frame(win3, highlightthickness=2, highlightbackground='red')
                        f5.place(x=20, y=100)                     


                        def display():
                            win3.withdraw()
                            root = Tk()
                            root.title('Display Items')
                            root.geometry("800x600+250+60")

                            
                            style = ttk.Style()
                            
                            style.theme_use('default')
                            
                            style.configure("Treeview",
                                background="#D3D3D3",
                                foreground="black",
                                rowheight=25,
                                fieldbackground="#D3D3D3")
                            
                            style.map('Treeview',
                                background=[('selected', "#347083")])
                            
                            tree_frame = Frame(root)
                            tree_frame.pack(pady=10)

                        
                            tree_scroll = Scrollbar(tree_frame)
                            tree_scroll.pack(side=RIGHT, fill=Y)

                            
                            my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                            my_tree.pack()

                            
                            tree_scroll.config(command=my_tree.yview)

                            
                            my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                            
                            my_tree.column("#0", width=0, stretch=NO)
                            my_tree.column("#1", anchor=W, width=140)
                            my_tree.column("#2", anchor=W, width=140)
                            my_tree.column("#3", anchor=CENTER, width=100)
                            my_tree.column("#4", anchor=CENTER, width=140)
                            my_tree.column("#5", anchor=CENTER, width=140)
                            my_tree.column("#6", anchor=CENTER, width=140)


                            
                            my_tree.heading("#0", text="", anchor=W)
                            my_tree.heading("#1", text="Shoe ID", anchor=W)
                            my_tree.heading("#2", text="Shoe Name", anchor=W)
                            my_tree.heading("#3", text="Colour", anchor=CENTER)
                            my_tree.heading("#4", text="Price", anchor=CENTER)
                            my_tree.heading("#5", text="Stock Availability", anchor=CENTER)
                            my_tree.heading("#6", text="Size", anchor=CENTER)

                            data = []
                            for i in shoes:
                                l = list(shoes[i])
                                l.insert(0,i)
                                data.append(l)
                            

                            
                            my_tree.tag_configure('oddrow', background="white")
                            my_tree.tag_configure('evenrow', background="lightblue") 

                            
                            global count
                            count = 0

                            for record in data:
                                if count % 2 == 0:
                                    my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                else:
                                    my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                # increment counter
                                count += 1
                            
                            def xyz():
                                root.destroy()
                                win3.deiconify()
                                
                            button_frame = LabelFrame(root)
                            button_frame.pack(fill="x", expand="yes", padx=20)

                            b = Button(button_frame,text = "Back",command=xyz)
                            b.grid(row=0, column=0, padx=10, pady=10)

                            root.mainloop()  
                        

                        def add_item():
                            def evry():
                                win3.withdraw()
                                root = Tk()
                                root.title('Add Details')
                                root.geometry("800x600+250+60")
                                
                                style = ttk.Style()
                                
                                style.theme_use('default')

                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                                
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)

                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)
                                my_tree.column("#5", anchor=CENTER, width=140)
                                my_tree.column("#6", anchor=CENTER, width=140)

                                def ret():
                                    root.destroy()
                                    win3.deiconify()

                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Shoe ID", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Colour", anchor=CENTER)
                                my_tree.heading("#4", text="Price", anchor=CENTER)
                                my_tree.heading("#5", text="Stock Availability", anchor=CENTER)
                                my_tree.heading("#6", text="Size", anchor=CENTER)

                                data = []
                                for i in shoes: 
                                    l = list(shoes[i])
                                    l.insert(0,i)
                                    data.append(l)
                                
                                    
                                
                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                
                                global count
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    
                                    count += 1

                                
                                df = LabelFrame(root, text="Record")
                                df.pack(fill="x", expand="yes", padx=20)

                                Sid = Label(df, text="Shoe ID")
                                Sid.grid(row=0, column=0, padx=10, pady=10)
                                Side = Entry(df)
                                Side.grid(row=0, column=1, padx=10, pady=10)

                                bb = Label(df, text="Shoe Name")
                                bb.grid(row=0, column=2, padx=10, pady=10)
                                b = Entry(df)
                                b.grid(row=0, column=3, padx=10, pady=10)

                                ss = Label(df, text="Stock Availability")
                                ss.grid(row=1, column=2, padx=10, pady=10)
                                s =Entry(df)
                                s.grid(row=1, column=3, padx=10, pady=10)

                                cc = Label(df, text="Colour")
                                cc.grid(row=0, column=4, padx=10, pady=10)
                                c = Entry(df)
                                c.grid(row=0, column=5, padx=10, pady=10)

                                dd = Label(df, text="Price")
                                dd.grid(row=1, column=0, padx=10, pady=10)
                                d = Entry(df)
                                d.grid(row=1, column=1, padx=10, pady=10)
                                
                                ff = Label(df, text="Size")
                                ff.grid(row=1, column=4, padx=10, pady=10)
                                Sze = Entry(df)
                                Sze.grid(row=1, column=5, padx=10, pady=10)

                                

                                def xyz():
                                    root.destroy()
                                    win3.deiconify()

                                
                                def clear_entries():
                                    
                                    Side.delete(0, END)
                                    b.delete(0, END)
                                    c.delete(0, END)
                                    d.delete(0, END)
                                    s.delete(0,END)
                                    Sze.delete(0, END)                                    

                                
                                def select_record(x):
                                    
                                    Side.delete(0, END)
                                    b.delete(0, END)
                                    c.delete(0, END)
                                    s.delete(0,END)
                                    d.delete(0, END)
                                    Sze.delete(0, END)
                                    

                                    
                                    selected = my_tree.focus()
                                    
                                    values = my_tree.item(selected, 'values')

                                    
                                    Side.insert(0, values[0])
                                    b.insert(0, values[1])
                                    c.insert(0, values[2])
                                    d.insert(0, values[3])
                                    s.insert(0,values[4])
                                    Sze.insert(0, values[5])
                                    
                            
                                def add_record():
                                    l = []
                                    l.insert(0,b.get())
                                    l.insert(1,c.get())
                                    l.insert(2,d.get())
                                    l.insert(3,s.get())
                                    l.insert(4,Sze.get())
                                    shoes[Side.get()] = l
                                    query = "Insert into shoes Values(%s,%s,%s,%s,%s,%s)"
                                    value=(Side.get(),b.get(),c.get(),int(d.get()),int(s.get()),int(Sze.get()))
                                    cur.execute(query,value)
                                    
                                    con.commit()

                                    root.destroy()
                                    evry()
                                            
                                #img1 = PhotoImage(file='icons8-back-arrow-24.png')

                            
                                
                                button_frame = LabelFrame(root, text="Commands")
                                button_frame.pack(fill="x", expand="yes", padx=20)


                                update_button = Button(button_frame, text="Add Record", command=add_record)
                                update_button.grid(row=0, column=10,padx=10,pady=10)

                                ret_button = Button(button_frame,text = "Back",command=xyz)
                                ret_button.grid(row=0, column=7, padx=10, pady=10)

                                select_record_button = Button(button_frame, text="Clear Data", command=clear_entries)
                                select_record_button.grid(row=0, column=17, padx=10, pady=10)
                                root.mainloop()
                            evry()

                        def mod():
                            def evry():
                                win3.withdraw()
                                root = Tk()
                                root.title('Modify Details')
                                root.geometry("800x600+250+60")

                                
                                style = ttk.Style()

                                
                                style.theme_use('default')

                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                                
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)

                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)
                                my_tree.column("#5", anchor=CENTER, width=140)
                                my_tree.column("#6", anchor=CENTER, width=140)

                                def ret():
                                    root.destroy()
                                    win3.deiconify()

                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Shoe ID", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Colour", anchor=CENTER)
                                my_tree.heading("#4", text="Price", anchor=CENTER)
                                my_tree.heading("#5", text="Stock Availability", anchor=CENTER)
                                my_tree.heading("#6", text="Size", anchor=CENTER)

                                data = []
                                for i in shoes:
                                    if (shoes[i][3] == "YES") or (shoes[i][3] == "yes"):
                                        l = list(shoes[i])
                                        l.insert(0,i)
                                        data.append(l)

                                
                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                
                                global count
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    
                                    count += 1


                                
                                df = LabelFrame(root, text="Record")
                                df.pack(fill="x", expand="yes", padx=20)

                                aa = Label(df, text="Shoe ID")
                                aa.grid(row=0, column=0, padx=10, pady=10)
                                a = Entry(df)
                                a.grid(row=0, column=1, padx=10, pady=10)

                                bb = Label(df, text="Shoe Name")
                                bb.grid(row=0, column=2, padx=10, pady=10)
                                b = Entry(df)
                                b.grid(row=0, column=3, padx=10, pady=10)

                                cc = Label(df, text="Colour")
                                cc.grid(row=0, column=4, padx=10, pady=10)
                                c = Entry(df)
                                c.grid(row=0, column=5, padx=10, pady=10)

                                dd = Label(df, text="Price")
                                dd.grid(row=1, column=0, padx=10, pady=10)
                                d = Entry(df)
                                d.grid(row=1, column=1, padx=10, pady=10)

                                ee = Label(df, text="Stock Availability")
                                ee.grid(row=1, column=2, padx=10, pady=10)
                                e = Entry(df)
                                e.grid(row=1, column=3, padx=10, pady=10)

                                ff = Label(df, text="Size")
                                ff.grid(row=1, column=4, padx=10, pady=10)
                                z = Entry(df)
                                z.grid(row=1, column=5, padx=10, pady=10)
                

                                
                                def clear_entries():
                                    
                                    a.delete(0, END)
                                    b.delete(0, END)
                                    c.delete(0, END)
                                    d.delete(0, END)
                                    e.delete(0, END)
                                    z.delete(0, END)
                                
                                def update_record():
                                    x = m.askyesno("","Want to proceed with entered details?")
                                    selected = my_tree.focus()
                                    lst = []
                                    lst.append(b.get())
                                    lst.append(c.get())
                                    lst.append(d.get())
                                    lst.append(e.get())
                                    lst.append(z.get())
                                    my_tree.item(selected, text="", values=(lst))
                                    for i in shoes:
                                        if i == a.get():
                                            if x == YES:
                                                if lst[0] == '':
                                                    del lst[0]
                                                    lst.insert(0,shoes[i][0])
                                                if lst[1] == '':
                                                    del lst[1]
                                                    lst.insert(1,shoes[i][1])
                                                if lst[2] == '':
                                                    del lst[2]
                                                    lst.insert(2,shoes[i][2])
                                                if lst[3] == '':
                                                    del lst[3]
                                                    lst.insert(3,shoes[i][3])
                                                if lst[4] == '':
                                                    del lst[4]
                                                    lst.insert(4,shoes[i][4])
                                                shoes[i] = lst
                                                break
                                                

                                    with open("Shoes.txt",'w')as f:
                                        json.dump(shoes,f)
                                    root.destroy()
                                            
                                    evry()
                                
                                button_frame = LabelFrame(root, text="Commands")
                                button_frame.pack(fill="x", expand="yes", padx=20)

                                update_button = Button(button_frame, text="Update Record", command=update_record)
                                update_button.grid(row=0, column=0, padx=10, pady=10)

                                ret_button = Button(button_frame,text = "Back",command=ret)
                                ret_button.grid(row=0, column=10,padx=10,pady=10)


                                select_record_button = Button(button_frame, text="Clear Entry Boxes", command=clear_entries)
                                select_record_button.grid(row=0, column=7, padx=10, pady=10)
                                root.mainloop()
                            evry()
                    
                        def aval():
                            win3.withdraw()
                            root = Tk()
                            root.title('Available Items')
                            
            
                            style = ttk.Style()
                            
                            style.theme_use('default')

                            
                            style.configure("Treeview",
                                background="#D3D3D3",
                                foreground="black",
                                rowheight=5,
                                fieldbackground="#D3D3D3")

                            
                            style.map('Treeview',
                                background=[('selected', "#347083")])

                            
                            tree_frame = Frame(root)
                            tree_frame.pack(pady=10)

                        
                            tree_scroll = Scrollbar(tree_frame)
                            tree_scroll.pack(side=RIGHT, fill=Y)

                            
                            my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                            my_tree.pack()

                            
                            tree_scroll.config(command=my_tree.yview)

                            
                            my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                            
                            my_tree.column("#0", width=0, stretch=NO)
                            my_tree.column("#1", anchor=W, width=140)
                            my_tree.column("#2", anchor=W, width=140)
                            my_tree.column("#3", anchor=CENTER, width=100)
                            my_tree.column("#4", anchor=CENTER, width=140)
                            my_tree.column("#5", anchor=CENTER, width=140)
                            my_tree.column("#6", anchor=CENTER, width=140)


                            
                            my_tree.heading("#0", text="", anchor=W)
                            my_tree.heading("#1", text="Shoe ID", anchor=W)
                            my_tree.heading("#2", text="Shoe Name", anchor=W)
                            my_tree.heading("#3", text="Colour", anchor=CENTER)
                            my_tree.heading("#4", text="Price", anchor=CENTER)
                            my_tree.heading("#5", text="Stock Availability", anchor=CENTER)
                            my_tree.heading("#6", text="Size", anchor=CENTER)

                            data = []
                            for i in aval_shoe:
                                l = list(aval_shoe[i])
                                l.insert(0,i)
                                data.append(l)


                            
                            my_tree.tag_configure('oddrow', background="white")
                            my_tree.tag_configure('evenrow', background="lightblue")

                            
                            global count
                            count = 0

                            for record in data:
                                if count % 2 == 0:
                                    my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                else:
                                    my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                # increment counter
                                count += 1
                            
                            def xyz():
                                root.destroy()
                                win3.deiconify()
                                
                            button_frame = LabelFrame(root)
                            button_frame.pack(fill="x", expand="yes", padx=0)

                            b = Button(button_frame,text = "Back",command=xyz)
                            b.grid(row=0, column=10, padx=10, pady=10)


                            root.mainloop()              

                        def purchase():
                            def evry():
                                win3.withdraw()
                                root = Tk()
                                root.title('Sell Item')
                                root.geometry("800x600+250+60")

                                
                                style = ttk.Style()

                                
                                style.theme_use('default')

                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                                
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)
                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)
                                my_tree.column("#5", anchor=CENTER, width=140)
                                my_tree.column("#6", anchor=CENTER, width=140)

                                def ret():
                                    root.destroy()
                                    win3.deiconify()

                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Shoe ID", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Colour", anchor=CENTER)
                                my_tree.heading("#4", text="Price", anchor=CENTER)
                                my_tree.heading("#5", text="Stock Availability", anchor=CENTER)
                                my_tree.heading("#6", text="Size", anchor=CENTER)


                                data = []
                                for i in shoes:
                                    l = list(shoes[i])
                                    l.insert(0,i)
                                    data.append(l)
                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                
                                
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    
                                    count += 1

            

                                def Purchase_record():
                                    name = askstring('Name', 'Enter executive name')

                                    cart = []
                                    x = my_tree.selection()[0]
                                    l = []
                                    for i in shoes:
                                        l.append(shoes[i])
                                        for f in range(0,len(l)):
                                            if str(f) == x:
                                                if shoes[i] == l[f]:
                                                    if (shoes[i][3] == 0) or (shoes[i][3] == 0):
                                                        m.showerror("Error","Item currently Not available!")
                                                        root.destroy()
                                                        evry()
                                                    else:
                                                        cart.append(shoes[i])
                                                        cart_price = shoes[i][2]
                                    s = "The Total is" + " " + str(cart_price)
                                    m.showinfo("Price",s)
                                    o = m.askyesnocancel("","Want to proceed with the transaction?")
                                    if o == YES:
                                        wink = Tk()
                                        wink.eval('tk::PlaceWindow . center')
                                        def step():
                                            root.withdraw()
                                            for x in range(5):
                                                my_progress['value'] += 20
                                                wink.update_idletasks()
                                                time.sleep(1.5)
                                                if my_progress['value'] > 97:
                                                    wink.destroy()
                                                    m.showinfo("","Transaction was succesful")
                                                    s = str(cart_price) + " " + "Recieved"
                                                    m.showinfo("",s)

                                            for u in cart:
                                                for i in shoes:
                                                    if shoes[i] == u:
                                                        shoes[i][3] = shoes[i][3] - 1
                                                        q = 'insert into sales values(%s,%s,%s,%s)'
                                                        v = (str(datetime.now()),shoes[i][0],shoes[i][2],name)
                                                        cur.execute(q,v)

                                                        con.commit
                                            if str(date.today()) not in sales:
                                                    sales[str(datetime.now())] = cart

                                            else:
                                                l = sales[str(datetime.now())]
                                                for i in  cart:
                                                    l.append(i)

                                            with open("Sales.txt",'w')as f:
                                                json.dump(sales,f)

                                            
                                            root.destroy()
                                            win3.deiconify()


                                        my_progress = ttk.Progressbar(wink, orient=HORIZONTAL,
                                                                mode = 'determinate')
                                        my_progress.pack()

                                        b = Button(wink,text="Authorize",command=step)
                                        b.pack()
                                                
                                            
                                            
                                    
                                
                                button_frame = LabelFrame(root, text="Commands")
                                button_frame.pack(fill="x", expand="yes", padx=20)

                                update_button = Button(button_frame, text="Sell Item", command=Purchase_record)
                                update_button.grid(row=0, column=0, padx=10, pady=10)

                                ret_button = Button(button_frame,text = "Back",command=ret)
                                ret_button.grid(row=0, column=10,padx=10,pady=10)

                                

                                root.mainloop()
                            evry()

                        def delete():
                            win3.withdraw()
                            def evry():
                                root = Tk()
                                root.title('Delete Items')
                                root.geometry("800x600+250+60")

                                
                                style = ttk.Style()

                                
                                style.theme_use('default')

                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                                
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)

                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)
                                my_tree.column("#5", anchor=CENTER, width=140)
                                my_tree.column("#6", anchor=CENTER, width=140)



                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Shoe ID", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Colour", anchor=CENTER)
                                my_tree.heading("#4", text="Price", anchor=CENTER)
                                my_tree.heading("#5", text="Stock Availability", anchor=CENTER)
                                my_tree.heading("#6", text="Size", anchor=CENTER)

                                data = []
                                for i in shoes:
                                    if (shoes[i][3] == "YES") or (shoes[i][3] == "yes"):
                                        l = list(shoes[i])
                                        l.insert(0,i)
                                        data.append(l)
                                    


                                # Create Striped Row Tags
                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                
                                
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    
                                    count += 1
                                df = LabelFrame(root, text="Record")
                                df.pack(fill="x", expand="yes", padx=20)

                                ff = Label(df, text="Shoe_id")
                                ff.grid(row=1, column=4, padx=10, pady=10)
                                S = Entry(df)
                                S.grid(row=1, column=5, padx=10, pady=10)

                                def remove_one():
                                    query='Delete from shoes where shoe_id=%s'
                                    value = (S,)
                                    cur.execute(query,value)
                                    con.commit()
                                        

                                def ret():
                                    root.destroy()
                                    win3.deiconify()
                                purchase
            
                                
                                button_frame = LabelFrame(root, text="Commands")
                                button_frame.pack(fill="x", expand="yes", padx=20)

                                img1 = PhotoImage(file='icons8-back-arrow-24.png')


                                
                                remove_one_button = Button(button_frame, text="Delete Selected", command=remove_one)
                                remove_one_button.grid(row=0, column=0, padx=10, pady=10)



                                ret_button = Button(button_frame,text = "Back",command=ret)
                                ret_button.grid(row=0,column=3,padx=10,pady=10,)

                                
                                root.mainloop()
                            evry()

                        def exec_sales():
                            def evry():
                                win3.withdraw()
                                name3 = askstring("Name","Enter Executive name : ")
                                root = Tk()
                                root.title('Executive\'s sale')                                

                                
                                style = ttk.Style()

                                
                                style.theme_use('default')
                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                            
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)

                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)

                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Date", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Price", anchor=CENTER)
                                my_tree.heading("#4", text="Exec Name", anchor=CENTER)



                                data = []
                                for i in sales:
                                    for j in sales[i]:
                                        if len(j) == 0:
                                                m.showerror("Error","No records of Sales!")
                                                evry()
                                        elif j[-1] == name3:
                                            lst = []
                                            lst.append(j[0])
                                            lst.append(j[2])
                                            lst.append(j[-1])
                                            lst.insert(0,i)
                                            data.append(lst)
                                            
                                        
                                        else:
                                            m.showerror("Error","Name of the executive does not exist")

                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                            
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    
                                    count += 1

                                def xyz():
                                    root.destroy()
                                    win3.deiconify()

                                button_frame = LabelFrame(root)
                                button_frame.pack(fill="x", expand="yes", padx=20)

                                b = Button(button_frame,text = "Back",command=xyz)
                                b.grid(row=0, column=0, padx=10, pady=10)

                                root.mainloop()
                            evry()

                        
                            
                        def date_of_sales():
                            def evry():
                                win3.withdraw()
                                date = askstring("Date","Enter Date : ")
                                root = Tk()
                                root.title('Sales Of A Date')
                                

                                
                                style = ttk.Style()

                                
                                style.theme_use('default')

                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                            
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)

                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)
                                


                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Date", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Price", anchor=CENTER)
                                my_tree.heading("#4", text="Exec Name", anchor=CENTER)
                                
                                data = []
                                for i in sales:
                                    if date == i:
                                        for j in sales[i]:
                                            if len(j) == 0:
                                                m.showerror("Error","No records of Sales!")
                                                root.destroy()
                                                win3.deiconify()
                                            else:
                                                lst = []
                                                lst.append(j[0])
                                                lst.append(j[2])
                                                lst.append(j[-1])
                                                lst.insert(0,i)
                                                data.append(lst)
                                        
                                    else:
                                        m.showerror("Error","Sales of the Date does not exist!")
                                        root.destroy()
                                        win3.deiconify()

                            
                                def xyz():
                                    root.destroy()
                                    win3.deiconify()

                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                
                                
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    count += 1

                                button_frame = LabelFrame(root)
                                button_frame.pack(fill="x", expand="yes", padx=20)

                                b = Button(button_frame,text = "Back",command=xyz)
                                b.grid(row=0, column=0, padx=10, pady=10)
                                
                                root.mainloop()  
                            evry()

                        def sold():
                            def evry():
                                win3.withdraw()
                                root = Tk()
                                root.title('Sold Items')
                                

                                
                                style = ttk.Style()

                                
                                style.theme_use('default')

                                
                                style.configure("Treeview",
                                    background="#D3D3D3",
                                    foreground="black",
                                    rowheight=25,
                                    fieldbackground="#D3D3D3")

                                
                                style.map('Treeview',
                                    background=[('selected', "#347083")])

                                
                                tree_frame = Frame(root)
                                tree_frame.pack(pady=10)

                            
                                tree_scroll = Scrollbar(tree_frame)
                                tree_scroll.pack(side=RIGHT, fill=Y)

                                
                                my_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, selectmode="extended")
                                my_tree.pack()

                                
                                tree_scroll.config(command=my_tree.yview)

                                
                                my_tree['columns'] = ("shoe ID", "Shoe Name", "Colour", "Price", "Stock Availability", "Size")

                                
                                my_tree.column("#0", width=0, stretch=NO)
                                my_tree.column("#1", anchor=W, width=140)
                                my_tree.column("#2", anchor=W, width=140)
                                my_tree.column("#3", anchor=CENTER, width=100)
                                my_tree.column("#4", anchor=CENTER, width=140)
                                



                                
                                my_tree.heading("#0", text="", anchor=W)
                                my_tree.heading("#1", text="Date", anchor=W)
                                my_tree.heading("#2", text="Shoe Name", anchor=W)
                                my_tree.heading("#3", text="Price", anchor=CENTER)
                                my_tree.heading("#4", text="Exec Name", anchor=CENTER)
                                
                                data = []
                                for i in sales:
                                    for j in sales[i]:
                                            if len(j) == 0:
                                                m.showerror("Error","No records of Sales!")
                                                evry()
                                            else:
                                                lst = []
                                                lst.append(j[0])
                                                lst.append(j[2])
                                                lst.append(j[-1])
                                                lst.insert(0,i)
                                                data.append(lst)
                                        
                                    

                                
                                def xyz():
                                    root.destroy()
                                    win3.deiconify()
                                    
                                my_tree.tag_configure('oddrow', background="white")
                                my_tree.tag_configure('evenrow', background="lightblue")

                                
                                
                                count = 0

                                for record in data:
                                    if count % 2 == 0:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('evenrow',))
                                    else:
                                        my_tree.insert(parent='', index='end', iid=count, text='', values=(record), tags=('oddrow',))
                                    count += 1

                                button_frame = LabelFrame(root)
                                button_frame.pack(fill="x", expand="yes", padx=20)

                                b = Button(button_frame,text = "Back",command=xyz)
                                b.grid(row=0, column=0, padx=10, pady=10)

                                root.mainloop()
                            evry()

                        
                        def ext():
                            win3.destroy()

                        head = Label(text="Nike Store Management", fg="blue",
                                    font=("Times Roman New", 50))
                        head.place(x=50, y=10)

                        bb1 = Button(f5, text="Add New Item ", height=2,
                                width=25, font=('Trebuchet MS,bold', 8), command=add_item)
                        bb1.pack()
                        bb2 = Button(f5, text="Display all Items ", height=2,
                                width=25, font=('Trebuchet MS', 8), command=display)
                        bb2.pack()
                        bb3 = Button(f5, text="Display available Items ",
                                height=2, width=25, font=('Trebuchet MS', 8),command=aval)
                        bb3.pack()
                        bb4 = Button(f5, text="Display sold Item ", height=2,
                                width=25, font=('Trebuchet MS', 8),command=sold)
                        bb4.pack()
                        bb5 = Button(f5, text="Sales done by an executive ",
                                height=2, width=25, font=('Trebuchet MS', 8),command=exec_sales)
                        bb5.pack()
                        bb6 = Button(f5, text="Sell Item ", height=2,
                                width=25, font=('Trebuchet MS', 8),command=purchase)
                        bb6.pack()
                        bb7 = Button(f5, text="Delete an Item ", height=2,
                                width=25, font=('Trebuchet MS', 8),command=delete)
                        bb7.pack()
                        bb8 = Button(f5, text="Modify item details ",
                                height=2, width=25, font=('Trebuchet MS', 8),command=mod)
                        bb8.pack()
                        bb9 = Button(f5, text="Sales of a date ", height=2,
                                width=25, font=('Trebuchet MS', 8),command=date_of_sales)
                        bb9.pack()
                        bb10 = Button(f5, text="Exit ", width=25, height=2,
                                command=ext, font=('Trebuchet MS', 8))
                        bb10.pack()
                        
                        
                        win3.mainloop()
                    home()
                    
                else:
                    m.showerror("Error!","Account Not Found")
                    
            elif Ue.get()=='':

                m.showwarning("","Enter Valid Username")   
                x = m.askyesno("","Want to create a new account ?") 
                if x == YES :                          
                    sign1()

            elif Pwe.get()=='':

                m.showwarning("","Enter Valid Password") 
                x = m.askyesno("","Want to create a new account ?") 
                if x == YES :                          
                    sign1()  
            else:             

                x = m.askyesno("","Want to create a new account ?") 
                if x == YES :                          
                    sign1()
        
        def ret():
                win2.destroy()
                all()        

        bb1 = Button(win2, text="Login", width=10, command=main)
        bb1.place(x=350, y=400)     
        img1 = PhotoImage(file='icons8-back-arrow-24.png')

        b = Button(win2,image=img1,command=ret)
        b.place(x = 1,y= 0)

        win2.mainloop()

    b1 = Button(win1, text="Login", width=10, command=fn)
    b1.place(x=400, y=400)

    b2 = Button(win1, text="Sign Up", width=10, command=sign)
    b2.place(x=400, y=430)
    


    win1.mainloop()
all()      