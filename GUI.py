"""
Hospital Management System - Tkinter GUI
A simple GUI wrapper for the existing console-based hospital management system.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from Admin import Admin
from Doctor import Doctor
from Patient import Patient


class HospitalGUI:
    """Main GUI Application for Hospital Management System"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("800x600")
        
        # Data storage
        self.admin = None
        self.doctors = []
        self.patients = []
        self.discharged_patients = []
        
        # Load data first
        self.load_data()
        
        # Show login screen
        self.show_login()

    def load_data(self):
        """Load all data from txt files"""
        # Load doctors
        try:
            with open('data/Doctor.txt', 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 7:
                        self.doctors.append(Doctor(parts[0], parts[1], parts[2], int(parts[3]), parts[4], parts[5], parts[6]))
                    elif len(parts) >= 3:
                        self.doctors.append(Doctor(parts[0], parts[1], parts[2]))
        except FileNotFoundError:
            self.doctors = []
        
        # Load patients
        try:
            with open('data/Patient.txt', 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 5:
                        pat = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                        if len(parts) >= 6 and parts[5] != 'None':
                            pat.link(parts[5])
                        if len(parts) >= 7:
                            pat.set_illness_type(parts[6])
                        self.patients.append(pat)
        except FileNotFoundError:
            self.patients = []
        
        # Load discharged patients
        try:
            with open('data/Discharged_Patient.txt', 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 5:
                        pat = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                        if len(parts) >= 6 and parts[5] != 'None':
                            pat.link(parts[5])
                        self.discharged_patients.append(pat)
        except FileNotFoundError:
            self.discharged_patients = []
        
        # Load admin
        try:
            with open('data/Admin.txt', 'r') as f:
                line = f.readline().strip()
                parts = line.split(',')
                if len(parts) >= 3:
                    self.admin = Admin(parts[0], parts[1], parts[2])
        except FileNotFoundError:
            self.admin = Admin('admin', '123', 'B1 1AB')
        
        if self.admin is None:
            self.admin = Admin('admin', '123', 'B1 1AB')
    
    def save_data(self):
        """Save all data to txt files"""
        # Save doctors
        try:
            with open('data/Doctor.txt', 'w') as f:
                for doc in self.doctors:
                    f.write(f"{doc.get_first_name()},{doc.get_surname()},{doc.get_speciality()},{doc.get_age()},{doc.get_mobile()},{doc.get_postcode()},{doc.get_address()}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving doctors: {e}")
        
        # Save patients
        try:
            with open('data/Patient.txt', 'w') as f:
                for pat in self.patients:
                    f.write(f"{pat.get_first_name()},{pat.get_surname()},{pat.get_age()},{pat.get_mobile()},{pat.get_postcode()},{pat.get_doctor()},{pat.get_illness_type()}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving patients: {e}")
        
        # Save discharged patients
        try:
            with open('data/Discharged_Patient.txt', 'w') as f:
                for pat in self.discharged_patients:
                    f.write(f"{pat.get_first_name()},{pat.get_surname()},{pat.get_age()},{pat.get_mobile()},{pat.get_postcode()},{pat.get_doctor()}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving discharged patients: {e}")
        
        # Save admin
        try:
            with open('data/Admin.txt', 'w') as f:
                f.write(f"{self.admin.get_username()},{self.admin.get_password()},{self.admin.get_address()}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving admin: {e}")
        
        messagebox.showinfo("Success", "Data saved successfully!")
    
    def clear_window(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    # ==================== LOGIN ====================
    def show_login(self):
        """Display login screen"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="50")
        frame.pack(expand=True)
        
        ttk.Label(frame, text="Hospital Management System", font=('Arial', 18, 'bold')).pack(pady=20)
        ttk.Label(frame, text="Admin Login", font=('Arial', 14)).pack(pady=10)
        
        ttk.Label(frame, text="Username:").pack(pady=5)
        self.username_entry = ttk.Entry(frame, width=30)
        self.username_entry.pack(pady=5)
        
        ttk.Label(frame, text="Password:").pack(pady=5)
        self.password_entry = ttk.Entry(frame, width=30, show="*")
        self.password_entry.pack(pady=5)
        
        ttk.Button(frame, text="Login", command=self.do_login).pack(pady=20)
    
    def do_login(self):
        """Handle login attempt"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username == self.admin.get_username() and password == self.admin.get_password():
            self.show_main_menu()
        else:
            messagebox.showerror("Error", "Incorrect username or password!")
    
    # ==================== MAIN MENU ====================
    def show_main_menu(self):
        """Display main menu"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="30")
        frame.pack(expand=True)
        
        ttk.Label(frame, text="Admin Menu", font=('Arial', 18, 'bold')).pack(pady=20)
        
        buttons = [
            ("Doctor Management", self.show_doctor_management),
            ("View Patients", self.show_patients),
            ("Discharge Patient", self.show_discharge),
            ("View Discharged Patients", self.show_discharged_patients),
            ("Assign Doctor to Patient", self.show_assign_doctor),
            ("Relocate Patient", self.show_relocate),
            ("Management Report", self.show_report),
            ("Group Patients by Family", self.show_family_groups),
            ("Update Admin Details", self.show_admin_settings),
            ("Logout", self.show_login),
        ]
        
        for text, command in buttons:
            ttk.Button(frame, text=text, command=command, width=30).pack(pady=5)
    
    # ==================== DOCTOR MANAGEMENT ====================
    def show_doctor_management(self):
        """Show doctor management screen"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Doctor Management", font=('Arial', 16, 'bold')).pack(pady=10)
        
        # Buttons frame
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Register Doctor", command=self.show_register_doctor).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update Doctor", command=self.show_update_doctor).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete Doctor", command=self.delete_doctor).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Back", command=self.show_main_menu).pack(side=tk.LEFT, padx=5)
        
        # Doctors list with all fields
        columns = ('ID', 'Name', 'Age', 'Phone', 'Postcode', 'Speciality', 'Assigned Patient', 'Address')
        self.doctor_tree = ttk.Treeview(frame, columns=columns, show='headings', height=15)
        
        self.doctor_tree.heading('ID', text='ID')
        self.doctor_tree.heading('Name', text='Name')
        self.doctor_tree.heading('Age', text='Age')
        self.doctor_tree.heading('Phone', text='Phone')
        self.doctor_tree.heading('Postcode', text='Postcode')
        self.doctor_tree.heading('Speciality', text='Speciality')
        self.doctor_tree.heading('Assigned Patient', text='Assigned Patient')
        self.doctor_tree.heading('Address', text='Address')
        
        self.doctor_tree.column('ID', width=40)
        self.doctor_tree.column('Name', width=120)
        self.doctor_tree.column('Age', width=40)
        self.doctor_tree.column('Phone', width=100)
        self.doctor_tree.column('Postcode', width=70)
        self.doctor_tree.column('Speciality', width=110)
        self.doctor_tree.column('Assigned Patient', width=120)
        self.doctor_tree.column('Address', width=150)
        
        # Add horizontal scrollbar
        scrollbar = ttk.Scrollbar(frame, orient=tk.HORIZONTAL, command=self.doctor_tree.xview)
        self.doctor_tree.configure(xscrollcommand=scrollbar.set)
        
        self.doctor_tree.pack(fill=tk.BOTH, expand=True, pady=10)
        scrollbar.pack(fill=tk.X)
        self.refresh_doctor_list()
    
    def refresh_doctor_list(self):
        """Refresh the doctor treeview"""
        for item in self.doctor_tree.get_children():
            self.doctor_tree.delete(item)
        
        for i, doc in enumerate(self.doctors):
            patients = doc.get_patients()
            assigned_patient = patients[0].full_name() if len(patients) > 0 else 'None'
            self.doctor_tree.insert('', tk.END, values=(
                i+1, doc.full_name(), doc.get_age(), doc.get_mobile(),
                doc.get_postcode(), doc.get_speciality(), assigned_patient, doc.get_address()
            ))
    
    def show_register_doctor(self):
        """Show register doctor dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Register Doctor")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (500 // 2)
        dialog.geometry(f"400x500+{x}+{y}")
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="First Name:").pack(pady=2)
        first_name_entry = ttk.Entry(frame, width=30)
        first_name_entry.pack(pady=2)
        first_name_entry.focus()
        
        ttk.Label(frame, text="Surname:").pack(pady=2)
        surname_entry = ttk.Entry(frame, width=30)
        surname_entry.pack(pady=2)
        
        ttk.Label(frame, text="Speciality:").pack(pady=2)
        speciality_entry = ttk.Entry(frame, width=30)
        speciality_entry.pack(pady=2)
        
        ttk.Label(frame, text="Age:").pack(pady=2)
        age_entry = ttk.Entry(frame, width=30)
        age_entry.pack(pady=2)
        
        ttk.Label(frame, text="Mobile Number:").pack(pady=2)
        mobile_entry = ttk.Entry(frame, width=30)
        mobile_entry.pack(pady=2)
        
        ttk.Label(frame, text="Postcode:").pack(pady=2)
        postcode_entry = ttk.Entry(frame, width=30)
        postcode_entry.pack(pady=2)
        
        ttk.Label(frame, text="Address:").pack(pady=2)
        address_entry = ttk.Entry(frame, width=30)
        address_entry.pack(pady=2)
        
        def register():
            first_name = first_name_entry.get().strip()
            surname = surname_entry.get().strip()
            speciality = speciality_entry.get().strip()
            age_str = age_entry.get().strip()
            mobile = mobile_entry.get().strip()
            postcode = postcode_entry.get().strip()
            address = address_entry.get().strip()
            
            if not first_name or not surname or not speciality:
                messagebox.showerror("Error", "First name, surname and speciality are required!")
                return
            
            try:
                age = int(age_str) if age_str else 0
            except ValueError:
                messagebox.showerror("Error", "Age must be a number!")
                return
            
            # Check if name already exists
            for doc in self.doctors:
                if first_name == doc.get_first_name() and surname == doc.get_surname():
                    messagebox.showerror("Error", "Doctor with this name already exists!")
                    return
            
            self.doctors.append(Doctor(first_name, surname, speciality, age, mobile, postcode, address))
            messagebox.showinfo("Success", "Doctor registered successfully!")
            dialog.destroy()
            self.refresh_doctor_list()
        
        # Button frame for better visibility
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Confirm", command=register, width=12).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=dialog.destroy, width=12).pack(side=tk.LEFT, padx=5)
    
    def show_update_doctor(self):
        """Show update doctor dialog"""
        selection = self.doctor_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a doctor to update!")
            return
        
        item = self.doctor_tree.item(selection[0])
        doctor_id = item['values'][0] - 1
        doctor = self.doctors[doctor_id]
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Update Doctor")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (500 // 2)
        dialog.geometry(f"400x500+{x}+{y}")
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="First Name:").pack(pady=2)
        first_name_entry = ttk.Entry(frame, width=30)
        first_name_entry.insert(0, doctor.get_first_name())
        first_name_entry.pack(pady=2)
        first_name_entry.focus()
        
        ttk.Label(frame, text="Surname:").pack(pady=2)
        surname_entry = ttk.Entry(frame, width=30)
        surname_entry.insert(0, doctor.get_surname())
        surname_entry.pack(pady=2)
        
        ttk.Label(frame, text="Speciality:").pack(pady=2)
        speciality_entry = ttk.Entry(frame, width=30)
        speciality_entry.insert(0, doctor.get_speciality())
        speciality_entry.pack(pady=2)
        
        ttk.Label(frame, text="Age:").pack(pady=2)
        age_entry = ttk.Entry(frame, width=30)
        age_entry.insert(0, str(doctor.get_age()))
        age_entry.pack(pady=2)
        
        ttk.Label(frame, text="Mobile Number:").pack(pady=2)
        mobile_entry = ttk.Entry(frame, width=30)
        mobile_entry.insert(0, doctor.get_mobile())
        mobile_entry.pack(pady=2)
        
        ttk.Label(frame, text="Postcode:").pack(pady=2)
        postcode_entry = ttk.Entry(frame, width=30)
        postcode_entry.insert(0, doctor.get_postcode())
        postcode_entry.pack(pady=2)
        
        ttk.Label(frame, text="Address:").pack(pady=2)
        address_entry = ttk.Entry(frame, width=30)
        address_entry.insert(0, doctor.get_address())
        address_entry.pack(pady=2)
        
        def update():
            doctor.set_first_name(first_name_entry.get().strip())
            doctor.set_surname(surname_entry.get().strip())
            doctor.set_speciality(speciality_entry.get().strip())
            try:
                doctor.set_age(int(age_entry.get().strip()) if age_entry.get().strip() else 0)
            except ValueError:
                doctor.set_age(0)
            doctor.set_mobile(mobile_entry.get().strip())
            doctor.set_postcode(postcode_entry.get().strip())
            doctor.set_address(address_entry.get().strip())
            messagebox.showinfo("Success", "Doctor updated successfully!")
            dialog.destroy()
            self.refresh_doctor_list()
        
        # Button frame for better visibility
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Confirm", command=update, width=12).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=dialog.destroy, width=12).pack(side=tk.LEFT, padx=5)
    
    def delete_doctor(self):
        """Delete selected doctor"""
        selection = self.doctor_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a doctor to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this doctor?"):
            item = self.doctor_tree.item(selection[0])
            doctor_id = item['values'][0] - 1
            del self.doctors[doctor_id]
            messagebox.showinfo("Success", "Doctor deleted successfully!")
            self.refresh_doctor_list()
    
    # ==================== PATIENT MANAGEMENT ====================
    def show_patients(self):
        """Show patients list"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Patients", font=('Arial', 16, 'bold')).pack(pady=10)
        
        ttk.Button(frame, text="Back to Menu", command=self.show_main_menu).pack(pady=5)
        
        columns = ('ID', 'Full Name', 'Age', 'Mobile', 'Postcode', 'Symptoms', 'Assigned Doctor')
        self.patient_tree = ttk.Treeview(frame, columns=columns, show='headings', height=15)
        
        self.patient_tree.heading('ID', text='ID')
        self.patient_tree.heading('Full Name', text='Full Name')
        self.patient_tree.heading('Age', text='Age')
        self.patient_tree.heading('Mobile', text='Mobile')
        self.patient_tree.heading('Postcode', text='Postcode')
        self.patient_tree.heading('Symptoms', text='Symptoms')
        self.patient_tree.heading('Assigned Doctor', text='Assigned Doctor')
        
        self.patient_tree.column('ID', width=40)
        self.patient_tree.column('Full Name', width=120)
        self.patient_tree.column('Age', width=40)
        self.patient_tree.column('Mobile', width=100)
        self.patient_tree.column('Postcode', width=70)
        self.patient_tree.column('Symptoms', width=150)
        self.patient_tree.column('Assigned Doctor', width=120)
        
        self.patient_tree.pack(fill=tk.BOTH, expand=True, pady=10)
        
        for i, pat in enumerate(self.patients):
            self.patient_tree.insert('', tk.END, values=(
                i+1, pat.full_name(), pat.get_age(), pat.get_mobile(), 
                pat.get_postcode(), pat.get_illness_type(), pat.get_doctor()
            ))
    
    def show_discharge(self):
        """Show discharge patient screen"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Discharge Patient", font=('Arial', 16, 'bold')).pack(pady=10)
        
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Discharge Selected", command=self.do_discharge).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Back", command=self.show_main_menu).pack(side=tk.LEFT, padx=5)
        
        columns = ('ID', 'Full Name', 'Doctor', 'Age', 'Mobile', 'Postcode')
        self.discharge_tree = ttk.Treeview(frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.discharge_tree.heading(col, text=col)
        
        self.discharge_tree.column('ID', width=50)
        self.discharge_tree.column('Full Name', width=150)
        self.discharge_tree.column('Doctor', width=150)
        self.discharge_tree.column('Age', width=50)
        self.discharge_tree.column('Mobile', width=120)
        self.discharge_tree.column('Postcode', width=80)
        
        self.discharge_tree.pack(fill=tk.BOTH, expand=True, pady=10)
        
        for i, pat in enumerate(self.patients):
            self.discharge_tree.insert('', tk.END, values=(
                i+1, pat.full_name(), pat.get_doctor(),
                pat.get_age(), pat.get_mobile(), pat.get_postcode()
            ))
    
    def do_discharge(self):
        """Discharge selected patient"""
        selection = self.discharge_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a patient to discharge!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to discharge this patient?"):
            item = self.discharge_tree.item(selection[0])
            patient_id = item['values'][0] - 1
            discharged = self.patients.pop(patient_id)
            self.discharged_patients.append(discharged)
            messagebox.showinfo("Success", "Patient discharged successfully!")
            self.show_discharge()
    
    def show_discharged_patients(self):
        """Show discharged patients list"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Discharged Patients", font=('Arial', 16, 'bold')).pack(pady=10)
        
        ttk.Button(frame, text="Back to Menu", command=self.show_main_menu).pack(pady=5)
        
        columns = ('ID', 'Full Name', 'Doctor', 'Age', 'Mobile', 'Postcode')
        tree = ttk.Treeview(frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
        
        tree.column('ID', width=50)
        tree.column('Full Name', width=150)
        tree.column('Doctor', width=150)
        tree.column('Age', width=50)
        tree.column('Mobile', width=120)
        tree.column('Postcode', width=80)
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
        
        for i, pat in enumerate(self.discharged_patients):
            tree.insert('', tk.END, values=(
                i+1, pat.full_name(), pat.get_doctor(),
                pat.get_age(), pat.get_mobile(), pat.get_postcode()
            ))
    
    # ==================== ASSIGN DOCTOR ====================
    def show_assign_doctor(self):
        """Show assign doctor screen"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Assign Doctor to Patient", font=('Arial', 16, 'bold')).pack(pady=10)
        
        # Patients section
        ttk.Label(frame, text="Select Patient:", font=('Arial', 12)).pack(pady=5)
        
        pat_columns = ('ID', 'Full Name', 'Current Doctor')
        self.assign_patient_tree = ttk.Treeview(frame, columns=pat_columns, show='headings', height=6)
        
        for col in pat_columns:
            self.assign_patient_tree.heading(col, text=col)
            self.assign_patient_tree.column(col, width=200)
        
        self.assign_patient_tree.pack(fill=tk.X, pady=5)
        
        for i, pat in enumerate(self.patients):
            self.assign_patient_tree.insert('', tk.END, values=(i+1, pat.full_name(), pat.get_doctor()))
        
        # Doctors section
        ttk.Label(frame, text="Select Doctor:", font=('Arial', 12)).pack(pady=5)
        
        doc_columns = ('ID', 'Full Name', 'Speciality')
        self.assign_doctor_tree = ttk.Treeview(frame, columns=doc_columns, show='headings', height=6)
        
        for col in doc_columns:
            self.assign_doctor_tree.heading(col, text=col)
            self.assign_doctor_tree.column(col, width=200)
        
        self.assign_doctor_tree.pack(fill=tk.X, pady=5)
        
        for i, doc in enumerate(self.doctors):
            self.assign_doctor_tree.insert('', tk.END, values=(i+1, doc.full_name(), doc.get_speciality()))
        
        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Assign", command=self.do_assign).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Back", command=self.show_main_menu).pack(side=tk.LEFT, padx=5)
    
    def do_assign(self):
        """Perform assignment"""
        pat_selection = self.assign_patient_tree.selection()
        doc_selection = self.assign_doctor_tree.selection()
        
        if not pat_selection or not doc_selection:
            messagebox.showwarning("Warning", "Please select both a patient and a doctor!")
            return
        
        pat_item = self.assign_patient_tree.item(pat_selection[0])
        doc_item = self.assign_doctor_tree.item(doc_selection[0])
        
        patient_id = pat_item['values'][0] - 1
        doctor_id = doc_item['values'][0] - 1
        
        patient = self.patients[patient_id]
        doctor = self.doctors[doctor_id]
        
        patient.link(doctor)
        doctor.add_patient(patient)
        
        messagebox.showinfo("Success", f"{patient.full_name()} is now assigned to Dr. {doctor.full_name()}")
        self.show_assign_doctor()
    
    # ==================== RELOCATE PATIENT ====================
    def show_relocate(self):
        """Show relocate patient screen (same as assign)"""
        self.show_assign_doctor()
    
    # ==================== MANAGEMENT REPORT ====================
    def show_report(self):
        """Show management report"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Management Report", font=('Arial', 16, 'bold')).pack(pady=10)
        
        ttk.Button(frame, text="Back to Menu", command=self.show_main_menu).pack(pady=5)
        
        # Report text
        report_text = tk.Text(frame, wrap=tk.WORD, height=25, width=80)
        report_text.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Generate report
        report = "=" * 50 + "\n"
        report += "         MANAGEMENT REPORT\n"
        report += "=" * 50 + "\n\n"
        
        report += f"1. Total number of doctors: {len(self.doctors)}\n"
        report += f"2. Total number of patients: {len(self.patients)}\n\n"
        
        report += "3. Patients per Doctor:\n"
        report += "-" * 40 + "\n"
        for doctor in self.doctors:
            count = 0
            for patient in self.patients:
                if patient.get_doctor() == doctor.full_name():
                    count += 1
            report += f"   Dr. {doctor.full_name()}: {count} patient(s)\n"
        
        report += "\n4. Patients by Illness Type:\n"
        report += "-" * 40 + "\n"
        illness_counts = {}
        for patient in self.patients:
            illness = patient.get_illness_type()
            illness_counts[illness] = illness_counts.get(illness, 0) + 1
        for illness, count in illness_counts.items():
            report += f"   {illness}: {count} patient(s)\n"
        
        report += "\n" + "=" * 50
        
        report_text.insert(tk.END, report)
        report_text.config(state=tk.DISABLED)
    
    # ==================== FAMILY GROUPS ====================
    def show_family_groups(self):
        """Show patients grouped by family"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Patients Grouped by Family", font=('Arial', 16, 'bold')).pack(pady=10)
        
        ttk.Button(frame, text="Back to Menu", command=self.show_main_menu).pack(pady=5)
        
        # Report text
        report_text = tk.Text(frame, wrap=tk.WORD, height=25, width=80)
        report_text.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Group by family
        families = {}
        for patient in self.patients:
            full_name = patient.full_name()
            name_parts = full_name.split()
            surname = name_parts[-1] if name_parts else "Unknown"
            
            if surname not in families:
                families[surname] = []
            families[surname].append(patient)
        
        # Generate report
        report = ""
        for surname in sorted(families.keys()):
            report += f"\n{surname} Family:\n"
            for patient in families[surname]:
                report += f"  - {patient.full_name()}\n"
        
        report_text.insert(tk.END, report)
        report_text.config(state=tk.DISABLED)
    
    # ==================== ADMIN SETTINGS ====================
    def show_admin_settings(self):
        """Show admin settings screen"""
        self.clear_window()
        
        frame = ttk.Frame(self.root, padding="30")
        frame.pack(expand=True)
        
        ttk.Label(frame, text="Update Admin Details", font=('Arial', 16, 'bold')).pack(pady=10)
        
        ttk.Label(frame, text="Username:").pack(pady=5)
        username_entry = ttk.Entry(frame, width=30)
        username_entry.insert(0, self.admin.get_username())
        username_entry.pack(pady=5)
        
        ttk.Label(frame, text="Password:").pack(pady=5)
        password_entry = ttk.Entry(frame, width=30)
        password_entry.insert(0, self.admin.get_password())
        password_entry.pack(pady=5)
        
        ttk.Label(frame, text="Address:").pack(pady=5)
        address_entry = ttk.Entry(frame, width=30)
        address_entry.insert(0, self.admin.get_address())
        address_entry.pack(pady=5)
        
        def update_admin():
            # Create new admin with updated details
            self.admin = Admin(
                username_entry.get().strip(),
                password_entry.get().strip(),
                address_entry.get().strip()
            )
            messagebox.showinfo("Success", "Admin details updated!")
            self.show_main_menu()
        
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="Update", command=update_admin).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Back", command=self.show_main_menu).pack(side=tk.LEFT, padx=5)


def main():
    """Main function to run the GUI application"""
    root = tk.Tk()
    app = HospitalGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()





