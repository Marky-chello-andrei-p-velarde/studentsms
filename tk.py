from tkinter import *
from tkinter import messagebox, ttk
import os

# HOME WINDOW
def open_home_window(username):
    root.withdraw()

    home_win = Toplevel(root)
    home_win.title("Home Page")
    home_win.geometry("800x650")
    home_win.resizable(False, False)

    def clear_fields():
        entry_sid.delete(0, END)
        entry_name.delete(0, END)
        combo_course.set("")
        combo_year.set("")
        gender_var.set(0)
        scholar_var.set(0)

    def add_student():
        sid = entry_sid.get()
        name = entry_name.get()
        course = combo_course.get()
        year = combo_year.get()
        gender = gender_var.get()
        scholar = scholar_var.get()

        if scholar_var.get() == 1:
            scholar = "Yes"
        
        else:
            scholar = "No"

        if sid == "" or name == "" or course == "" or year =="":
            messagebox.showerror("Error", "All fields are required")
            clear_fields()
            return
        
        if gender == "None":
            messagebox.showerror("Error", "please select a gender")
            return
        
        table_student.insert("", END, values=(sid, name, course, year, gender, scholar))
        messagebox.showinfo("Success", "Student added successfully")
        
        with open("Students.txt" , "a") as file:
            file.write(f"{sid}, {name}, {course}, {year}, {gender}, {scholar}/n")

        clear_fields()

    button_frame = Frame(home_win)
    button_frame.pack(pady=5)

    def update_after_delete(sid_to_delete):
        try:
            with open("students.txt", "r") as file:
                lines = file.readlines()

            with open("students.txt", "w") as file:
                for line in lines:
                    if not line.startswith(sid_to_delete + ","):
                        file.write(line)

        except FileNotFoundError:
            pass

    def edit_student():
        nonlocal editing, selected_item

        # EDIT MODE

        if not editing:
            selected_item = table_student.focus()

        if not selected_item:
            messagebox.showerror("Error", "Select a record to edit.")
            return
        
        values = table_student.item(selected_item, "Values")

        clear_fields()
        entry_sid.insert(0, values[0])
        entry_name.insert(0, values[1])
        combo_course.set(values [2])
        combo_year.set(values[3])
        gender_var.set(values[4])
        scholar_var.set(1 if values[5]=="Yes" else 0)

        #CHANGE STATE
        entry_sid.config(state="readonly")
        add_btn.config(state="disabled")
        delete_btn.config(state="disabled")
        edit_btn.config(text="Update")
        editing = True

    def delete_student():
        selected_item = table_student.focus()

        if not selected_item:
            messagebox.showerror("Error", "Please select a record to delete.")
            return
        
        values = table_student.item(selected_item, "values")
        sid_to_delete = values[0]
        
        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this record?")

        if confirm:
            table_student.delete(selected_item)
            update_after_delete(sid_to_delete)
            messagebox.showinfo("Success", "Student record has been deleted successfuly!")

    editing = False
    selected_item = None

    # delete_btn = Button(button_frame, text="Delete Student", bg="red", fg="white", width=15, command=delete_student)
    # delete_btn.grid(row=0, column=1, padx=10)

    # editing = False
    # selected_item = None

    # def update_after_delete():
    #     pass

    Label(home_win, text="Student Information System",
        font=("Arial", 18, "bold")).pack(pady=10)
    Label(home_win, text=f"Welcome, {username}!",
        font=("Arial", 12, "bold")).pack(pady=10)
        

    form_frame = Frame(home_win)
    form_frame.pack(pady=10)

    Label(form_frame, text="Student ID").grid(row=0, column=0,
                                              padx=5, pady=5)

    entry_sid = Entry(form_frame)
    entry_sid.grid(row=0, column=1)

    Label(form_frame, text="Name").grid(row=1, column=0, padx=5, pady=5)

    entry_name = Entry(form_frame)
    entry_name.grid(row=1, column=1)

    Label(form_frame, text="Course").grid(row=2, column=0,
                                              padx=5, pady=5)

    combo_var = StringVar()
    combo_course = ttk.Combobox(form_frame, textvariable=combo_var,
                                values=["BSIT", "BSCS", "BSCPE"],
                                state="readonly", width=17)
    combo_course.grid(row=2, column=1)

    Label(form_frame, text="Year").grid(row=3, column=0,
                                              padx=5, pady=5)

    year_var = StringVar()
    combo_year = ttk.Combobox(form_frame, textvariable=year_var,
                                values=["1st", "2nd", "3rd"],
                                state="readonly", width=17)
    combo_year.grid(row=3, column=1)

    Label(form_frame, text="Gender").grid(row=4, column=0,
                                              padx=5, pady=5)
    
    gender_var = StringVar(value="none")
    Radiobutton(form_frame, text="Male", variable=gender_var, value="Male").grid(row=4, column=1, sticky="W")
    Radiobutton(form_frame, text="Female", variable=gender_var, value="Female").grid(row=4, column=2, sticky="W")
    
    scholar_var = IntVar()
    Checkbutton(form_frame, text="Scholar", variable=scholar_var).grid(row=5, column=1, sticky="W", pady=5)

    table_frame = Frame(home_win)
    table_frame.pack(pady=10)

    column_tup = ("Student Id", "Name", "Course", "Year", "Gender", "Scholar")

    table_student = ttk.Treeview(table_frame, columns=column_tup, show="headings", height=8)

    for col in column_tup:
        table_student.heading(col, text=col, anchor="center")
        table_student.column(col, width=110, anchor="center")

    table_student.pack()

    button_frame = Frame(home_win)
    button_frame.pack(pady=5)

    add_btn = Button(button_frame, text="Add Student", bg="green", fg="white", width=15, command=add_student).grid(row=0, column=0, padx=10)

    edit_btn = Button(button_frame, text="Edit Student", bg="yellow", fg="white", width=15, command=edit_student).grid(row=0, column=2, padx=10)

    delete_btn = Button(button_frame, text="Delete Student", bg="red", fg="white", width=15, command=delete_student)
    delete_btn.grid(row=0, column=1, padx=10)

    def logout():
        confirm = messagebox.askyesno(
            "Confirm Logout",
            "Are you sure want to logout?")

        if confirm:
            home_win.destroy()
            root.deiconify()
            entry_login_uname.delete(0, END)
            entry_login_pass.delete(0, END)
            entry_login_uname.focus_set()
        
    Button(home_win, text="Logout", width=12,
            bg="red", fg="white", command=logout).pack(pady=20)
        
    def on_closing():
        confirm = messagebox.askyesno(
        "Confirm Logout",
        "Are you sure you want to logout?")
            
        if confirm:
            home_win.destroy()
            root.deiconify()
        
    home_win.protocol("WM_DELETE_", on_closing)


# REGISTRATION WINDOW
def open_register_window():
        reg_win = Toplevel(root)
        reg_win.title("Registration Page")
        reg_win.geometry("400x350")
        reg_win.resizable(False, False)
        reg_win.grab_set()

        Label(reg_win, text="Registration Form",
            font=("Arial", 16, "bold")).pack(pady=10)

        Label(reg_win, text="Username").pack(pady=5)
        entry_reg_uname = Entry(reg_win, width=30)
        entry_reg_uname.pack()

        Label(reg_win, text="Email").pack(pady=5)
        entry_reg_email = Entry(reg_win, width=30)
        entry_reg_email.pack()

        Label(reg_win, text="Password").pack(pady=5)
        entry_reg_pass = Entry(reg_win, width=30, show="*")
        entry_reg_pass.pack()

        Label(reg_win, text="Confirm Password").pack(pady=5)
        entry_reg_cpass = Entry(reg_win, width=30, show="*")
        entry_reg_cpass.pack()

        def register():
            uname = entry_reg_uname.get()
            email = entry_reg_email.get()
            password = entry_reg_pass.get()
            cpass = entry_reg_cpass.get()

            if uname == "" or email == "" or password == "" or cpass == "":
                messagebox.showerror("Error", "All fields are required")
                return

            if password != cpass:
                messagebox.showerror("Error", "Password Doesn't match")
                return

            try:
                with open("user.txt", "r") as file:
                    for line in file:
                        saved_email = line.strip().split(", ")[1]
                        if email == saved_email:
                            messagebox.showerror("Error", "Email already used")
                            return
            except:
                pass

            with open("user.txt", "a") as file:
                file.write(f"{uname}, {email}, {password}\n")

            messagebox.showinfo("Success", "Registration Succesful!")
            reg_win.destroy()

        Button(reg_win, text="Register", width=15, bg="blue",
            fg="white", command=register).pack(pady=20)


# LOGIN FUNCTION
def login():
    uname = entry_login_uname.get()
    password = entry_login_pass.get()

    if uname == "" or password == "":
        messagebox.showerror("Error", "All fields are required.")
        return

    try:
        with open("user.txt", "r") as file:
            for line in file:
                saved_uname = line.strip().split(", ")[0]
                saved_pass = line.strip().split(", ")[2]
                if uname == saved_uname and password == saved_pass:
                    messagebox.showinfo("Success", "Login Succesful!")
                    open_home_window(uname)
                    return
            messagebox.showerror("Error", "Invalid username or password.")
    except:
            messagebox.showerror("Error", "No registered users found.")


# LOGIN WINDOW
root = Tk()
root.title("Login Page")
root.geometry("350x260")
root.resizable(False, False)

Label(root, text="Login Form",
font=("Arial", 16, "bold")).pack(pady=10)

Label(root, text="Username").pack(pady=5)
entry_login_uname = Entry(root, width=30)
entry_login_uname.pack()

Label(root, text="Password").pack(pady=5)
entry_login_pass = Entry(root, width=30, show="*")
entry_login_pass.pack()

Button(root, text="Login", width=15, bg="green",
    fg="white", command=login).pack(pady=10)
Button(root, text="Register", width=15, bg="blue",
    fg="white", command=open_register_window).pack(pady=10)

root.mainloop()