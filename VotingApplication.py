import mysql.connector
import tkinter as tk
from tkinter import ttk, messagebox
import re

class VotingSystem:
    def __init__(self):
        # Database configuration - YOUR EXACT DATABASE
        self.db_config = {
            'host': 'localhost',
            'user': 'root',
            'password': 'sidd74321',
            'database': 'voting'
        }
        
        # Colors and themes
        self.colors = {
            'primary': '#2c3e50',
            'secondary': '#3498db',
            'accent': '#e74c3c',
            'success': '#27ae60',
            'warning': '#f39c12',
            'light': '#ecf0f1',
            'dark': '#2c3e50',
            'background': '#f5f7fa'
        }
        
        # Fonts
        self.fonts = {
            'title': ('Arial', 24, 'bold'),
            'heading': ('Arial', 18, 'bold'),
            'normal': ('Arial', 12),
            'small': ('Arial', 10)
        }
        
        self.create_main_window()
    
    def connect_to_database(self):
        """Establish database connection"""
        try:
            return mysql.connector.connect(**self.db_config)
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error connecting to database: {err}")
            return None
    
    def create_main_window(self):
        """Create the main application window"""
        self.root = tk.Tk()
        self.root.title("India Voting System")
        self.root.geometry("1000x600+100+50")
        self.root.configure(bg=self.colors['background'])
        self.root.resizable(False, False)
        
        try:
            self.root.iconbitmap(r"C:\Users\Ashok Pal\Downloads\ee-removebg-preview.ico")
        except:
            pass
        
        self.create_welcome_screen()
        self.root.mainloop()
    
    def create_welcome_screen(self):
        """Create welcome screen"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors['background'])
        main_container.pack(fill='both', expand=True, padx=50, pady=50)
        
        # Header
        header_frame = tk.Frame(main_container, bg=self.colors['primary'])
        header_frame.pack(fill='x', pady=(0, 30))
        
        tk.Label(
            header_frame,
            text="🎓 Election Voting System",
            font=self.fonts['title'],
            fg='white',
            bg=self.colors['primary'],
            pady=20
        ).pack()
        
        tk.Label(
            header_frame,
            text=" Elections 2026",
            font=self.fonts['small'],
            fg=self.colors['light'],
            bg=self.colors['primary']
        ).pack()
        
        # Get statistics
        conn = self.connect_to_database()
        total_voters = 0
        total_votes = 0
        
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM users")
            total_voters = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE voted = 1")
            total_votes = cursor.fetchone()[0]
            
            cursor.close()
            conn.close()
        
        # Content frame
        content_frame = tk.Frame(main_container, bg=self.colors['background'])
        content_frame.pack(fill='both', expand=True)
        
        # Left panel - Info
        left_frame = tk.Frame(content_frame, bg=self.colors['background'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 20))
        
        info_text = f"""
        Welcome to Voting System
        
        Features:
        • People authentication using Phone Number
        • One people - One vote guarantee
        • Real-time vote counting
        • Secure and transparent voting
        
        Statistics:
        Total Registered user : {total_voters}
        Votes Cast So Far: {total_votes}
        
        Instructions:
        1. New user must register first
        2. Login with Phone Number and Password
        3. Vote only once
        4. View live results
        """
        
        tk.Label(
            left_frame,
            text=info_text,
            font=self.fonts['normal'],
            bg=self.colors['background'],
            justify='left',
            padx=20,
            pady=20
        ).pack(fill='both', expand=True)
        
        # Right panel - Buttons
        right_frame = tk.Frame(content_frame, bg=self.colors['background'])
        right_frame.pack(side='right', fill='y', padx=(20, 0))
        
        button_style = {
            'font': self.fonts['heading'],
            'fg': 'white',
            'padx': 40,
            'pady': 15,
            'width': 20,
            'bd': 0,
            'cursor': 'hand2'
        }
        
        tk.Button(
            right_frame,
            text="User Login",
            command=self.show_student_login,
            bg=self.colors['secondary'],
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            right_frame,
            text="New Registration",
            command=self.show_registration,
            bg=self.colors['success'],
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            right_frame,
            text="View Results",
            command=self.show_results,
            bg=self.colors['warning'],
            **button_style
        ).pack(pady=10)
        
        tk.Button(
            right_frame,
            text="Admin Panel",
            command=self.show_admin_login,
            bg=self.colors['accent'],
            **button_style
        ).pack(pady=10)
        
        # Footer
        footer_frame = tk.Frame(main_container, bg=self.colors['dark'])
        footer_frame.pack(fill='x', side='bottom', pady=(30, 0))
        
        tk.Label(
            footer_frame,
            text="© 2024 College Voting System | Computer Science Department",
            font=self.fonts['small'],
            fg='white',
            bg=self.colors['dark'],
            pady=10
        ).pack()
    
    def show_student_login(self):
        """Show  login window"""
        login_window = tk.Toplevel(self.root)
        login_window.title("User Login")
        login_window.geometry("500x400")
        login_window.configure(bg=self.colors['background'])
        login_window.resizable(False, False)
        
        login_window.transient(self.root)
        login_window.grab_set()
        
        # Header
        tk.Label(
            login_window,
            text="User Login",
            font=self.fonts['title'],
            bg=self.colors['primary'],
            fg='white',
            pady=20
        ).pack(fill='x')
        
        # Form container
        form_frame = tk.Frame(login_window, bg=self.colors['background'], padx=40, pady=40)
        form_frame.pack(fill='both', expand=True)
        
        # Phone Number field
        tk.Label(
            form_frame,
            text="Phone Number:",
            font=self.fonts['normal'],
            bg=self.colors['background']
        ).pack(anchor='w', pady=(0, 5))
        
        phone_entry = tk.Entry(
            form_frame,
            font=self.fonts['normal'],
            width=30
        )
        phone_entry.pack(pady=(0, 15))
        phone_entry.focus_set()
        
        # Password field
        tk.Label(
            form_frame,
            text="Password:",
            font=self.fonts['normal'],
            bg=self.colors['background']
        ).pack(anchor='w', pady=(0, 5))
        
        password_entry = tk.Entry(
            form_frame,
            font=self.fonts['normal'],
            width=30,
            show="•"
        )
        password_entry.pack(pady=(0, 20))
        
        # Login button
        def login():
            phone = phone_entry.get().strip()
            password = password_entry.get()
            
            if not phone or not password:
                messagebox.showerror("Error", "Please enter phone number and password!")
                return
            
            conn = self.connect_to_database()
            if conn:
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT username, voted, password FROM users WHERE phonenumber = %s",
                    (phone,)
                )
                result = cursor.fetchone()
                
                if result:
                    username, voted, stored_password = result
                    if password == stored_password:
                        if voted == 1:
                            messagebox.showwarning("Already Voted", 
                                f"Dear {username},\nYou have already cast your vote!")
                        else:
                            messagebox.showinfo("Login Successful", f"Welcome {username}!")
                            login_window.destroy()
                            self.show_voting_booth(phone, username)
                    else:
                        messagebox.showerror("Login Failed", "Invalid password!")
                else:
                    messagebox.showerror("Login Failed", "Phone number not registered!")
                
                cursor.close()
                conn.close()
        
        tk.Button(
            form_frame,
            text="Login",
            command=login,
            font=self.fonts['heading'],
            bg=self.colors['success'],
            fg='white',
            padx=30,
            pady=10,
            cursor='hand2'
        ).pack(pady=10)
        
        # Register link
        tk.Button(
            form_frame,
            text="New User? Register Here",
            command=lambda: [login_window.destroy(), self.show_registration()],
            font=self.fonts['small'],
            bg=self.colors['background'],
            fg=self.colors['secondary'],
            bd=0,
            cursor='hand2'
        ).pack(pady=10)
    
    def show_registration(self):
        """Show student registration form"""
        reg_window = tk.Toplevel(self.root)
        reg_window.title("User Registration")
        reg_window.geometry("500x500")
        reg_window.configure(bg=self.colors['background'])
        reg_window.resizable(False, False)
        
        # Header
        tk.Label(
            reg_window,
            text="User Registration",
            font=self.fonts['title'],
            bg=self.colors['primary'],
            fg='white',
            pady=20
        ).pack(fill='x')
        
        # Form container
        form_frame = tk.Frame(reg_window, bg=self.colors['background'], padx=40, pady=30)
        form_frame.pack(fill='both', expand=True)
        
        # Username field
        tk.Label(
            form_frame,
            text="Full Name:",
            font=self.fonts['normal'],
            bg=self.colors['background']
        ).pack(anchor='w', pady=(0, 5))
        
        name_entry = tk.Entry(
            form_frame,
            font=self.fonts['normal'],
            width=30
        )
        name_entry.pack(pady=(0, 15))
        name_entry.focus_set()
        
        # Phone Number field
        tk.Label(
            form_frame,
            text="Phone Number:",
            font=self.fonts['normal'],
            bg=self.colors['background']
        ).pack(anchor='w', pady=(0, 5))
        
        phone_entry = tk.Entry(
            form_frame,
            font=self.fonts['normal'],
            width=30
        )
        phone_entry.pack(pady=(0, 15))
        
        # Password field
        tk.Label(
            form_frame,
            text="Password:",
            font=self.fonts['normal'],
            bg=self.colors['background']
        ).pack(anchor='w', pady=(0, 5))
        
        password_entry = tk.Entry(
            form_frame,
            font=self.fonts['normal'],
            width=30,
            show="•"
        )
        password_entry.pack(pady=(0, 15))
        
        # Confirm Password field
        tk.Label(
            form_frame,
            text="Confirm Password:",
            font=self.fonts['normal'],
            bg=self.colors['background']
        ).pack(anchor='w', pady=(0, 5))
        
        confirm_entry = tk.Entry(
            form_frame,
            font=self.fonts['normal'],
            width=30,
            show="•"
        )
        confirm_entry.pack(pady=(0, 20))
        
        def register():
            name = name_entry.get().strip()
            phone = phone_entry.get().strip()
            password = password_entry.get()
            confirm = confirm_entry.get()
            
            # Validation
            if not name or not phone or not password:
                messagebox.showerror("Error", "All fields are required!")
                return
            
            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match!")
                return
            
            if len(password) < 6:
                messagebox.showerror("Error", "Password must be at least 6 characters!")
                return
            
            if not phone.isdigit() or len(phone) != 10:
                messagebox.showerror("Error", "Invalid phone number! Must be 10 digits.")
                return
            
            conn = self.connect_to_database()
            if conn:
                cursor = conn.cursor()
                try:
                    # Check if phone already registered
                    cursor.execute("SELECT COUNT(*) FROM users WHERE phonenumber = %s", (phone,))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Error", "Phone number already registered!")
                        return
                    
                    # Check if username already exists
                    cursor.execute("SELECT COUNT(*) FROM users WHERE username = %s", (name,))
                    if cursor.fetchone()[0] > 0:
                        messagebox.showerror("Error", "Username already taken!")
                        return
                    
                    # Insert new user
                    cursor.execute(
                        "INSERT INTO users (username, phonenumber, password) VALUES (%s, %s, %s)",
                        (name, phone, password)
                    )
                    
                    conn.commit()
                    messagebox.showinfo("Success", 
                        "Registration successful!\nYou can now login to vote.")
                    reg_window.destroy()
                    
                except mysql.connector.Error as err:
                    messagebox.showerror("Error", f"Registration failed: {err}")
                finally:
                    cursor.close()
                    conn.close()
        
        tk.Button(
            form_frame,
            text="Register",
            command=register,
            font=self.fonts['heading'],
            bg=self.colors['success'],
            fg='white',
            padx=30,
            pady=10,
            cursor='hand2'
        ).pack(pady=10)
    
    def show_voting_booth(self, phone, username):
        """Show voting booth"""
        voting_window = tk.Toplevel(self.root)
        voting_window.title("Voting Booth")
        voting_window.geometry("700x700")
        voting_window.configure(bg=self.colors['background'])
        voting_window.resizable(False, False)
        
        # Header
        header_frame = tk.Frame(voting_window, bg=self.colors['primary'])
        header_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(
            header_frame,
            text="Cast Your Vote",
            font=self.fonts['title'],
            fg='white',
            bg=self.colors['primary'],
            pady=20
        ).pack()
        
        # Welcome message
        tk.Label(
            voting_window,
            text=f"Welcome, {username}",
            font=self.fonts['heading'],
            bg=self.colors['background']
        ).pack(pady=10)
        
        # Instructions
        tk.Label(
            voting_window,
            text="INSTRUCTIONS: Select a candidate and click VOTE",
            font=self.fonts['normal'],
            bg=self.colors['warning'],
            fg='white',
            pady=10
        ).pack(fill='x', padx=20, pady=10)
        
        # Get parties from database
        conn = self.connect_to_database()
        parties = []
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, party_name FROM parties")
            parties = cursor.fetchall()
            cursor.close()
            conn.close()
        
        selected_party = tk.IntVar()
        
        # Create party buttons
        for party_id, party_name in parties:
            party_frame = tk.Frame(voting_window, bg=self.colors['light'], relief='raised', bd=2)
            party_frame.pack(padx=50, pady=8, fill='x')
            
            tk.Radiobutton(
                party_frame,
                text=party_name,
                variable=selected_party,
                value=party_id,
                font=self.fonts['normal'],
                bg=self.colors['light'],
                indicatoron=0,
                width=30,
                height=2
            ).pack(fill='both', expand=True, padx=10, pady=10)
        
        def cast_vote():
            if not selected_party.get():
                messagebox.showerror("Error", "Please select a candidate to vote!")
                return
            
            confirm = messagebox.askyesno(
                "Confirm Vote",
                "Are you sure you want to cast your vote?\n\nThis action cannot be undone!"
            )
            
            if confirm:
                conn = self.connect_to_database()
                if conn:
                    cursor = conn.cursor()
                    try:
                        # Update party vote count
                        cursor.execute(
                            "UPDATE parties SET vote_count = vote_count + 1 WHERE id = %s",
                            (selected_party.get(),)
                        )
                        
                        # Mark user as voted
                        cursor.execute(
                            "UPDATE users SET voted = 1 WHERE phonenumber = %s",
                            (phone,)
                        )
                        
                        # Insert into votes table if it exists
                        try:
                            cursor.execute("""
                                INSERT INTO votes (user_id, party_id, voted_at) 
                                VALUES (
                                    (SELECT id FROM users WHERE phonenumber = %s),
                                    %s,
                                    NOW()
                                )
                            """, (phone, selected_party.get()))
                        except:
                            pass  # votes table might not exist or have different structure
                        
                        conn.commit()
                        
                        messagebox.showinfo(
                            "Success",
                            "Your vote has been cast successfully!\n\nThank you for voting."
                        )
                        voting_window.destroy()
                        
                    except mysql.connector.Error as err:
                        messagebox.showerror("Error", f"Failed to cast vote: {err}")
                    finally:
                        cursor.close()
                        conn.close()
        
        # Control buttons
        control_frame = tk.Frame(voting_window, bg=self.colors['background'])
        control_frame.pack(fill='x', padx=50, pady=20)
        
        tk.Button(
            control_frame,
            text="VOTE",
            command=cast_vote,
            font=self.fonts['heading'],
            bg=self.colors['success'],
            fg='white',
            padx=40,
            pady=15,
            cursor='hand2'
        ).pack(side='left', padx=10)
        
        tk.Button(
            control_frame,
            text="CANCEL",
            command=voting_window.destroy,
            font=self.fonts['heading'],
            bg=self.colors['accent'],
            fg='white',
            padx=40,
            pady=15,
            cursor='hand2'
        ).pack(side='right', padx=10)
    
    def show_results(self):
        """Show voting results to public"""
        results_window = tk.Toplevel(self.root)
        results_window.title("Live Election Results")
        results_window.geometry("600x500")
        results_window.configure(bg=self.colors['background'])
        results_window.resizable(False, False)
        
        # Header
        tk.Label(
            results_window,
            text="Live Election Results",
            font=self.fonts['title'],
            bg=self.colors['primary'],
            fg='white',
            pady=20
        ).pack(fill='x')
        
        # Get results
        conn = self.connect_to_database()
        if conn:
            cursor = conn.cursor()
            
            # Get party results
            cursor.execute("SELECT party_name, vote_count FROM parties ORDER BY vote_count DESC")
            parties = cursor.fetchall()
            
            # Get statistics
            cursor.execute("SELECT COUNT(*) FROM users")
            total = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE voted = 1")
            voted = cursor.fetchone()[0]
            
            # Display results
            results_frame = tk.Frame(results_window, bg=self.colors['background'], padx=30, pady=30)
            results_frame.pack(fill='both', expand=True)
            
            # Party results
            tk.Label(
                results_frame,
                text="Candidate Results:",
                font=self.fonts['heading'],
                bg=self.colors['background']
            ).pack(anchor='w', pady=(0, 10))
            
            max_votes = 0
            winner = ""
            
            for party_name, votes in parties:
                tk.Label(
                    results_frame,
                    text=f"{party_name}: {votes} votes",
                    font=self.fonts['normal'],
                    bg=self.colors['background']
                ).pack(anchor='w', pady=2)
                
                if votes > max_votes:
                    max_votes = votes
                    winner = party_name
            
            # Winner
            if winner:
                tk.Label(
                    results_frame,
                    text=f"\n🏆 Leading: {winner} 🏆",
                    font=('Arial', 16, 'bold'),
                    fg=self.colors['success'],
                    bg=self.colors['background']
                ).pack(pady=20)
            
            # Statistics
            tk.Label(
                results_frame,
                text=f"\nStatistics:\nTotal Users: {total}\nVotes Cast: {voted}\nTurnout: {(voted/total*100):.1f}%",
                font=self.fonts['normal'],
                bg=self.colors['background'],
                justify='left'
            ).pack(anchor='w', pady=10)
            
            cursor.close()
            conn.close()
    
    def show_admin_login(self):
        """Show admin login"""
        admin_login = tk.Toplevel(self.root)
        admin_login.title("Admin Login")
        admin_login.geometry("400x400")
        admin_login.configure(bg=self.colors['background'])
        admin_login.resizable(False, False)
        
        # Header
        tk.Label(
            admin_login,
            text="Admin Login",
            font=self.fonts['title'],
            bg=self.colors['primary'],
            fg='white',
            pady=20
        ).pack(fill='x')
        
        # Form
        form_frame = tk.Frame(admin_login, bg=self.colors['background'], padx=40, pady=40)
        form_frame.pack(fill='both', expand=True)
        
        tk.Label(form_frame, text="Admin ID:", bg=self.colors['background']).pack(anchor='w')
        admin_id = tk.Entry(form_frame, width=25)
        admin_id.pack(pady=(0, 15))
        
        tk.Label(form_frame, text="Password:", bg=self.colors['background']).pack(anchor='w')
        admin_pass = tk.Entry(form_frame, width=25, show="•")
        admin_pass.pack(pady=(0, 25))
        
        def authenticate():
            # Simple admin check
            if admin_id.get() == "admin" and admin_pass.get() == "admin123":
                admin_login.destroy()
                self.show_admin_dashboard()
            else:
                messagebox.showerror("Error", "Invalid credentials!")
        
        tk.Button(
            form_frame,
            text="Login",
            command=authenticate,
            font=self.fonts['heading'],
            bg=self.colors['secondary'],
            fg='white',
            padx=30,
            pady=8
        ).pack()

    def show_admin_dashboard(self):
        """Show admin dashboard with full control"""
        admin_window = tk.Toplevel(self.root)
        admin_window.title("Admin Dashboard")
        admin_window.geometry("900x700")
        admin_window.configure(bg=self.colors['background'])
        
        # Notebook for tabs
        notebook = ttk.Notebook(admin_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Results
        results_tab = tk.Frame(notebook, bg=self.colors['background'])
        notebook.add(results_tab, text="Election Results")
        
        # Tab 2: Manage Students
        students_tab = tk.Frame(notebook, bg=self.colors['background'])
        notebook.add(students_tab, text="Manage Users")
        
        # Tab 3: Manage Parties
        parties_tab = tk.Frame(notebook, bg=self.colors['background'])
        notebook.add(parties_tab, text="Manage Candidates")
        
        # Load data for each tab
        self.load_results_tab(results_tab)
        self.load_students_tab(students_tab)
        self.load_parties_tab(parties_tab)
    
    def load_results_tab(self, parent):
        """Load results tab content"""
        conn = self.connect_to_database()
        if conn:
            cursor = conn.cursor()
            
            # Get detailed results
            cursor.execute("""
                SELECT party_name, vote_count 
                FROM parties 
                ORDER BY vote_count DESC
            """)
            parties = cursor.fetchall()
            
            # Get voter statistics
            cursor.execute("SELECT COUNT(*) FROM users")
            total = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE voted = 1")
            voted = cursor.fetchone()[0]
            
            # Display
            tk.Label(
                parent,
                text="Detailed Election Results",
                font=self.fonts['heading'],
                bg=self.colors['background']
            ).pack(pady=10)
            
            # Results list
            for i, (party, votes) in enumerate(parties):
                result_frame = tk.Frame(parent, bg=self.colors['light'], relief='raised', bd=1)
                result_frame.pack(fill='x', padx=20, pady=5)
                
                tk.Label(
                    result_frame,
                    text=f"{i+1}. {party}: {votes} votes",
                    font=self.fonts['normal'],
                    bg=self.colors['light']
                ).pack(padx=10, pady=5)
            
            # Statistics
            stats_frame = tk.Frame(parent, bg=self.colors['background'])
            stats_frame.pack(fill='x', padx=20, pady=20)
            
            stats_text = f"""
            Total Registered: {total}
            Voted: {voted}
            Not Voted: {total - voted}
            Turnout: {(voted/total*100):.1f}%
            """
            
            tk.Label(
                stats_frame,
                text=stats_text,
                font=self.fonts['normal'],
                bg=self.colors['background'],
                justify='left'
            ).pack(anchor='w')
            
            cursor.close()
            conn.close()
    
    def load_students_tab(self, parent):
        """Load students management tab"""
        # Create treeview
        columns = ('ID', 'Name', 'Phone', 'Voted')
        tree = ttk.Treeview(parent, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(parent, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y')
        
        # Load student data
        conn = self.connect_to_database()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, username, phonenumber, voted FROM users")
            for row in cursor.fetchall():
                tree.insert('', 'end', values=row)
            cursor.close()
            conn.close()
    
    def load_parties_tab(self, parent):
        """Load parties management tab"""
        # Create treeview for parties
        columns = ('ID', 'Candidate Name', 'Votes')
        tree = ttk.Treeview(parent, columns=columns, show='headings', height=10)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        tree.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Load party data
        conn = self.connect_to_database()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, party_name, vote_count FROM parties")
            for row in cursor.fetchall():
                tree.insert('', 'end', values=row)
            cursor.close()
            conn.close()
        
        # Add new candidate button
        def add_candidate():
            new_window = tk.Toplevel(parent)
            new_window.title("Add New Candidate")
            new_window.geometry("400x200")
            
            tk.Label(new_window, text="Candidate Name:").pack(pady=10)
            name_entry = tk.Entry(new_window, width=30)
            name_entry.pack(pady=5)
            
            def save():
                name = name_entry.get().strip()
                if name:
                    conn = self.connect_to_database()
                    if conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO parties (party_name) VALUES (%s)",
                            (name,)
                        )
                        conn.commit()
                        cursor.close()
                        conn.close()
                        messagebox.showinfo("Success", "Candidate added!")
                        new_window.destroy()
                        # Refresh
                        for item in tree.get_children():
                            tree.delete(item)
                        self.load_parties_tab(parent)
            
            tk.Button(new_window, text="Add", command=save).pack(pady=20)
        
        tk.Button(
            parent,
            text="Add New Candidate",
            command=add_candidate,
            bg=self.colors['success'],
            fg='white',
            padx=20,
            pady=10
        ).pack(pady=10)

# Run the application
if __name__ == "__main__":
    app = VotingSystem()
