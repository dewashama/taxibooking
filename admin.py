import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import pymysql

class AdminInterface:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Admin Interface - Taxi Booking System")
        self.root.geometry("1080x600")
        self.current_username = None  # Store current username after login
        self.setup_ui()

    def setup_ui(self):
        # Sidebar
        self.sidebar_frame = tk.Frame(self.root, bg="#035183", width=150)
        self.sidebar_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.add_sidebar_buttons()

        # Banner
        self.banner_frame = tk.Frame(self.root, bg="#035183", height=100)
        self.banner_frame.pack(fill=tk.X, side=tk.TOP)
        self.add_banner()

        # Content Frame
        self.content_frame = tk.Frame(self.root)
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, pady=(50, 0))

        # Start with login page
        self.open_login_page()

        # Start the main loop
        self.root.mainloop()

    def add_sidebar_buttons(self):
        spacer = tk.Frame(self.sidebar_frame, bg="#035183", height=120)
        spacer.pack()

        button_spacing = 15

        # Sidebar Buttons
        book_button = tk.Button(
            self.sidebar_frame, text="Book a ride", font=("Arial", 14), command=self.open_booking_page
        )
        book_button.pack(pady=(button_spacing, 20), padx=10)

        view_booking_button = tk.Button(
            self.sidebar_frame, text="Manage Bookings", font=("Arial", 14), command=self.open_view_booking_page
        )
        view_booking_button.pack(pady=(button_spacing, 20), padx=10)

        driver_button = tk.Button(
            self.sidebar_frame, text="Assigned trips", font=("Arial", 14), command=self.open_assigned_trips_page
        )
        driver_button.pack(pady=(button_spacing, 20), padx=10)

    def add_banner(self):
        try:
            image = Image.open("C:/Users/Lenovo/Desktop/Taxi booking system/Y.png")
            photo = ImageTk.PhotoImage(image)
            image_label = tk.Label(self.banner_frame, image=photo, bg="#035183")
            image_label.pack(side=tk.LEFT, padx=10)
            image_label.image = photo
        except Exception as e:
            print("Error loading banner image:", e)

    def open_login_page(self):
        """Display the login page with an improved UI."""
        self.clear_content_frame()

        # Set a background color for the login frame
        self.content_frame.config(bg="#f5f5f5")

        # Create a frame to center the login form
        login_frame = tk.Frame(self.content_frame, bg="#f5f5f5", bd=2, relief=tk.SOLID, padx=20, pady=20)
        login_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Title
        tk.Label(login_frame, text="Login", font=("Arial", 24, "bold"), bg="#f5f5f5", fg="#035183").grid(row=0, column=0, columnspan=2, pady=10)

        # Username
        tk.Label(login_frame, text="Username:", font=("Arial", 16), bg="#f5f5f5").grid(row=1, column=0, sticky="e", pady=10, padx=10)
        username_entry = tk.Entry(login_frame, font=("Arial", 14), width=25)
        username_entry.grid(row=1, column=1, pady=10, padx=10)

        # Password
        tk.Label(login_frame, text="Password:", font=("Arial", 16), bg="#f5f5f5").grid(row=2, column=0, sticky="e", pady=10, padx=10)
        password_entry = tk.Entry(login_frame, show='*', font=("Arial", 14), width=25)
        password_entry.grid(row=2, column=1, pady=10, padx=10)

        # Login Button
        login_button = tk.Button(
            login_frame, text="Login", font=("Arial", 14, "bold"), bg="#035183", fg="white", 
            command=lambda: self.login(username_entry.get(), password_entry.get())
        )
        login_button.grid(row=3, column=0, columnspan=2, pady=20, ipadx=10)

    def login(self, username, password):
        # Hardcoded admin accounts for login
        admin_accounts = {
            "admin1": "password1",
            "admin2": "password2",
            "admin3": "password3"
        }

        # Check if the username and password match any of the predefined admin accounts
        if username in admin_accounts and admin_accounts[username] == password:
            self.current_username = username  # Set the current_username when login is successful
            messagebox.showinfo("Login Successful", f"Welcome {username}!")
            self.open_view_booking_page()  # Load assigned bookings page after successful login
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def open_booking_page(self):
        self.clear_content_frame()

        # Main Frame for Booking Form
        booking_frame = tk.Frame(
            self.content_frame, bd=2, relief=tk.GROOVE, padx=20, pady=20, bg="#f9f9f9"
        )
        booking_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # Form Title
        title_label = tk.Label(
            booking_frame, text="Book Your Taxi", font=("Arial", 18, "bold"), bg="#f9f9f9"
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        labels = ["Name:", "Pickup Location:", "Dropoff Location:", "Time:", "Booking Date:"]
        entries = []

        self.time_period = tk.StringVar(value="AM")  # Default AM/PM toggle

        # Create Form Fields
        for i, label_text in enumerate(labels, start=1):
            # Label styling
            tk.Label(
                booking_frame, text=label_text, font=("Arial", 12), bg="#f9f9f9"
            ).grid(row=i, column=0, padx=10, pady=10, sticky="e")
            
            # Entry styling (darker background, subtle border)
            entry = tk.Entry(
                booking_frame, 
                font=("Arial", 12), 
                width=30, 
                relief=tk.FLAT, 
                bd=2, 
                bg="#dddddd", 
                highlightthickness=1,
                highlightbackground="#aaaaaa", 
                highlightcolor="#888888"  
            )
            entry.grid(row=i, column=1, padx=10, pady=10, sticky="w")
            entries.append(entry)

        # Time Entry with AM/PM Toggle
        time_frame = tk.Frame(booking_frame, bg="#f9f9f9")
        time_frame.grid(row=4, column=1, padx=10, pady=10, sticky="w")

        time_entry = tk.Entry(time_frame, font=("Arial", 12), width=15, relief=tk.FLAT, bd=2, bg="#dddddd",highlightbackground="#aaaaaa",highlightcolor="#888888")
        time_entry.grid(row=0, column=0, padx=(0, 10))
        entries[3] = time_entry  # Replace old time entry field

        am_pm_button = tk.Button(
            time_frame,
            textvariable=self.time_period,
            font=("Arial", 10, "bold"),
            bg="#4CAF50",
            fg="white",
            width=5,
            relief=tk.RAISED,
            command=self.toggle_am_pm
        )
        am_pm_button.grid(row=0, column=1)

        # Submit Booking Button
        submit_button = tk.Button(
            booking_frame,
            text="Submit Booking",
            font=("Arial", 12, "bold"),
            bg="#0078D7",
            fg="white",
            padx=10, pady=5,
            command=lambda: self.submit_booking(
                entries[0].get(),  # Name
                entries[1].get(),  # Pickup Location
                entries[2].get(),  # Dropoff Location
                entries[3].get() + " " + self.time_period.get(),  # Time with AM/PM
                entries[4].get()  # Booking Date
            )
        )
        submit_button.grid(row=len(labels) + 1, column=0, columnspan=2, pady=(20, 0))

        # Latest Booking Section with updated UI elements
        # Latest Booking Section with updated UI to match the overall design
        latest_frame = tk.Frame(
            self.content_frame, bg="#E4E6E8", bd=2, relief=tk.RIDGE, padx=65, pady=75
        )
        latest_frame.grid(row=0, column=1, padx=20, pady=20, sticky="ne")

        # Title Label - Bold with updated font and color
        tk.Label(
            latest_frame, text="Latest Booking", font=("Arial", 14, "bold"), bg="#f0f0f0", justify="center", anchor="n"
        ).pack(pady=10)

        # Check login state
        if not self.current_username:
            tk.Label(
                latest_frame,
                text="Please log in to view bookings.",
                font=("Arial", 12),
                bg="#f0f0f0",
                fg="gray"
            ).pack(pady=20)
            return

        # Fetch and Display Latest Booking
        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                SELECT id, name, pickup_location, dropoff_location, time, booking_date
                FROM bookings
                WHERE username=%s
                ORDER BY id DESC LIMIT 1
                """
                cursor.execute(sql, (self.current_username,))
                latest_booking = cursor.fetchone()

            if latest_booking:
                booking_id, name, pickup, dropoff, time, date = latest_booking
                details = f"Name: {name}\nPickup: {pickup}\nDropoff: {dropoff}\nTime: {time}\nDate: {date}"
                tk.Label(
                    latest_frame, text=details, justify="left", bg="#F8F9F9", fg="Black", font=("Arial", 12),
                ).pack(pady=20,padx=20)

                # Update Booking Button - Matching the modern UI style (darker background and border)
                update_button = tk.Button(
                    latest_frame,
                    text="Update Booking",
                    font=("Arial", 10, "bold"),
                    bg="#035183",  # Matching your darker blue style
                    fg="white",
                    relief=tk.RAISED,
                    bd=2,  # Button border
                    command=lambda: self.update_booking_form(booking_id, name, pickup, dropoff, time, date),
                )
                update_button.pack(pady=5)

                # Cancel Booking Button - Consistent red color for cancel action
                cancel_button = tk.Button(
                    latest_frame,
                    text="Cancel Booking",
                    font=("Arial", 10, "bold"),
                    bg="#d9534f",  # Matching darker red
                    fg="white",
                    relief=tk.RAISED,
                    bd=2,  # Button border
                    command=lambda: self.cancel_booking(booking_id),
                )
                cancel_button.pack(pady=5)
            else:
                tk.Label(
                    latest_frame, text="No recent bookings found.", font=("Arial", 12), bg="#f0f0f0", fg="gray"
                ).pack(pady=20)

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            connection.close()

    def update_booking_form(self, booking_id, name, pickup, dropoff, time, date):

            # Create a container frame for the form
            form_frame = tk.Frame(self.content_frame, bg="#f9f9f9", bd=2, relief="solid", padx=20, pady=10)
            form_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nw")

            # Form Title
            tk.Label(form_frame, text="Update Booking", font=("Arial", 20, "bold"), bg="#f9f9f9").grid(
                row=0, column=0, columnspan=2, pady=20
            )

            labels = ["Name:", "Pickup Location:", "Dropoff Location:", "Time:", "Booking Date:"]
            current_values = [name, pickup, dropoff, time, date]
            entries = []

            # AM/PM Toggle Initialization for Time Field
            self.time_period = tk.StringVar(value="AM" if "AM" in time else "PM")  # Set initial AM/PM based on time

            # Create form labels and entry fields inside the form frame
            for i, (label_text, value) in enumerate(zip(labels, current_values)):
                tk.Label(form_frame, text=label_text, font=("Arial", 12), bg="#f9f9f9").grid(
                    row=i + 1, column=0, padx=10, pady=10, sticky="e"
                )
                entry = tk.Entry(form_frame, font=("Arial", 12), bg="#f5f5f5", bd=2)
                entry.insert(0, value)
                entry.grid(row=i + 1, column=1, padx=10, pady=10, sticky="w")
                entries.append(entry)

            # Time Entry with AM/PM Toggle inside form frame
            time_frame = tk.Frame(form_frame, bg="#f9f9f9")
            time_frame.grid(row=4, column=1, padx=10, pady=10, sticky="w")

            time_entry = tk.Entry(time_frame, font=("Arial", 12), bg="#f5f5f5", bd=2, width=12)
            time_entry.insert(0, time)
            time_entry.grid(row=0, column=0, padx=5)

            am_pm_button = tk.Button(
                time_frame, 
                textvariable=self.time_period, 
                command=self.toggle_am_pm, 
                width=5, 
                font=("Arial", 12, "bold"), 
                bg="#035183", 
                fg="white"
            )
            am_pm_button.grid(row=0, column=1, padx=5)

            # Submit Button inside form frame
            submit_button = tk.Button(
                form_frame,
                text="Submit Updates",
                command=lambda: self.save_updated_booking(
                    booking_id,
                    entries[0].get(),  # Name
                    entries[1].get(),  # Pickup Location
                    entries[2].get(),  # Dropoff Location
                    time_entry.get() + " " + self.time_period.get(),  # Time with AM/PM
                    entries[4].get()   # Booking Date
                ),
                font=("Arial", 14, "bold"),
                bg="#035183",
                fg="white",
                bd=2,
                relief="raised"
            )
            submit_button.grid(row=len(labels) + 1, column=0, columnspan=2, pady=20)

            # Back Button (Optional, for canceling the update or going back to the previous page)
            back_button = tk.Button(
                form_frame,
                text="Back to Bookings",
                command=self.open_booking_page,  # You can define this method to navigate back
                font=("Arial", 12),
                bg="#dc3545",
                fg="white",
                bd=2
            )
            back_button.grid(row=len(labels) + 2, column=0, columnspan=2, pady=10)


    def toggle_am_pm(self):
        # Toggle between AM and PM
        self.time_period.set("PM" if self.time_period.get() == "AM" else "AM")



    def submit_booking(self, name, pickup, dropoff, time, date):
                if not self.current_username:
                    messagebox.showerror("Error", "You must be logged in to make a booking.")
                    return

                if not name or not pickup or not dropoff or not time or not date:
                    messagebox.showerror("Error", "All fields are required!")
                    return

                try:
                    connection = pymysql.connect(
                        host="localhost", user="root", password="txt#0190304", database="taxi_booking"
                    )
                    with connection.cursor() as cursor:
                        # Modified SQL to include 'username' column
                        sql = """
                        INSERT INTO bookings (username, name, pickup_location, dropoff_location, time, booking_date)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """
                        # Pass logged-in user's username and entered name
                        cursor.execute(sql, (self.current_username, name, pickup, dropoff, time, date))
                        connection.commit()

                    messagebox.showinfo("Success", "Booking submitted successfully!")
                    self.open_booking_page()

                except Exception as e:
                    messagebox.showerror("Error", str(e))
                finally:
                    connection.close()





    def toggle_am_pm(self):
        # Toggle between AM and PM
        self.time_period.set("PM" if self.time_period.get() == "AM" else "AM")


    def save_updated_booking(self, booking_id, name, pickup, dropoff, time, date):
        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                UPDATE bookings
                SET name=%s,username=%s, pickup_location=%s, dropoff_location=%s, time=%s, booking_date=%s
                WHERE id=%s
                """
                cursor.execute(sql, (name,self.current_username, pickup, dropoff, time, date, booking_id))
                connection.commit()

            messagebox.showinfo("Success", "Booking updated successfully!")
            self.open_booking_page()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            connection.close()

    def cancel_booking(self, booking_id):
        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = "DELETE FROM bookings WHERE id=%s"
                cursor.execute(sql, (booking_id,))
                connection.commit()

            messagebox.showinfo("Success", "Booking canceled successfully!")
            self.open_booking_page()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            connection.close()

    def open_view_booking_page(self):
        self.clear_content_frame()

        # Header Label for "Pending Bookings"
        header_label = tk.Label(self.content_frame, text="Pending Bookings", font=("Arial", 24, "bold"), bg="#f5f5f5")
        header_label.pack(pady=(20, 10))

        # Frame for holding Treeview and Scrollbars
        treeview_frame = tk.Frame(self.content_frame, bg="#f5f5f5", bd=2, relief="solid")
        treeview_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))

        # Treeview for displaying bookings
        columns = ("ID", "Name", "Pickup", "Dropoff", "Time", "Status")
        self.booking_list = ttk.Treeview(treeview_frame, columns=columns, show='headings', selectmode="browse")

        # Treeview column headings
        for col in columns:
            self.booking_list.heading(col, text=col)
            self.booking_list.column(col, anchor="center", width=150)

        # Apply alternating row colors
        self.booking_list.tag_configure("odd", background="#f5f5f5")
        self.booking_list.tag_configure("even", background="#e6e6e6")

        # Scrollbars for the Treeview
        vertical_scroll = ttk.Scrollbar(treeview_frame, orient="vertical", command=self.booking_list.yview)
        self.booking_list.configure(yscrollcommand=vertical_scroll.set)

        horizontal_scroll = ttk.Scrollbar(treeview_frame, orient="horizontal", command=self.booking_list.xview)
        self.booking_list.configure(xscrollcommand=horizontal_scroll.set)

        # Pack Treeview and Scrollbars
        self.booking_list.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        vertical_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        horizontal_scroll.pack(side=tk.BOTTOM, fill=tk.X)

        # Button Frame for "Assign Driver" and "Cancel Booking"
        button_frame = tk.Frame(self.content_frame, bg="#f5f5f5")
        button_frame.pack(pady=10)

        self.assign_driver_button = tk.Button(
            button_frame, text="Assign Driver", command=self.assign_driver, bg="#035183", fg="white", font=("Arial", 12, "bold"),
            relief="raised", bd=2, padx=10, pady=5
        )
        self.assign_driver_button.grid(row=0, column=0, padx=10)

        self.cancel_booking_button = tk.Button(
            button_frame, text="Cancel Booking", command=self.cancel_booking, bg="#d9534f", fg="white", font=("Arial", 12, "bold"),
            relief="raised", bd=2, padx=10, pady=5
        )
        self.cancel_booking_button.grid(row=0, column=1, padx=10)

        # Load bookings from the database
        self.load_bookings()

    def load_bookings(self):
        # Clear existing entries
        for row in self.booking_list.get_children():
            self.booking_list.delete(row)

        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                SELECT b.id, b.name, b.pickup_location, b.dropoff_location, b.time, b.status
                FROM bookings b
                WHERE b.status = 'pending'
                """
                cursor.execute(sql)
                bookings = cursor.fetchall()

            # Insert bookings into the Treeview with alternating row colors
            for i, booking in enumerate(bookings):
                row_tag = "odd" if i % 2 == 0 else "even"
                self.booking_list.insert("", tk.END, values=booking, tags=(row_tag,))

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            connection.close()


    def assign_driver(self):
        selected_item = self.booking_list.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a booking to assign a driver.")
            return

        booking_id = self.booking_list.item(selected_item, 'values')[0]
        driver_username = self.get_driver_selection()

        if driver_username:
            try:
                connection = pymysql.connect(
                    host="localhost", user="root", password="txt#0190304", database="taxi_booking"
                )
                with connection.cursor() as cursor:
                    sql = "UPDATE bookings SET driver_username=%s, status='assigned' WHERE id=%s"
                    cursor.execute(sql, (driver_username, booking_id))
                    connection.commit()

                messagebox.showinfo("Success", f"Driver {driver_username} assigned to booking ID {booking_id}.")
                self.load_bookings()  # Refresh the booking list

            except Exception as e:
                messagebox.showerror("Database Error", str(e))
            finally:
                connection.close()


    def cancel_booking(self):
        selected_item = self.booking_list.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a booking to cancel.")
            return

        booking_id = self.booking_list.item(selected_item, 'values')[0]
        confirm = messagebox.askyesno("Confirm Cancellation", f"Are you sure you want to cancel booking ID {booking_id}?")

        if confirm:
            try:
                connection = pymysql.connect(
                    host="localhost", user="root", password="txt#0190304", database="taxi_booking"
                )
                with connection.cursor() as cursor:
                    sql = "UPDATE bookings SET status='cancelled' WHERE id=%s"
                    cursor.execute(sql, (booking_id,))
                    connection.commit()

                messagebox.showinfo("Success", f"Booking ID {booking_id} has been cancelled.")
                self.load_bookings()  # Refresh the booking list

            except Exception as e:
                messagebox.showerror("Database Error", str(e))
            finally:
                connection.close()

    def get_driver_selection(self):
        # This function should return the selected driver from a list of drivers
        drivers = self.fetch_drivers()

        # Create a new window for driver selection
        driver_selection_window = tk.Toplevel(self.root)
        driver_selection_window.title("Select Driver")

        tk.Label(driver_selection_window, text="Select a Driver:", font=("Arial", 14), bg="#f5f5f5").pack(pady=10)

        # StringVar to hold the selected driver's name
        driver_var = tk.StringVar(value=drivers[0] if drivers else None)

        # Frame for radio buttons
        radio_frame = tk.Frame(driver_selection_window, bg="#f5f5f5")
        radio_frame.pack(pady=10)

        # Create a radio button for each driver
        for driver in drivers:
            tk.Radiobutton(
                radio_frame,
                text=driver,
                variable=driver_var,
                value=driver,
                font=("Arial", 12),
                bg="#f5f5f5",
                anchor="w",
                width=25
            ).pack(fill=tk.X, padx=10, pady=5)

        # Confirmation button to confirm selection
        confirm_button = tk.Button(
            driver_selection_window,
            text="Confirm",
            font=("Arial", 14, "bold"),
            bg="#035183",
            fg="white",
            command=lambda: driver_selection_window.destroy()  # Close window on confirm
        )
        confirm_button.pack(pady=20)

        # Wait for the window to close before returning the selected driver
        driver_selection_window.wait_window(driver_selection_window)

        # Return the selected driver or None if no driver was selected
        return driver_var.get() if driver_var.get() else None


    def fetch_drivers(self):
        # Fetch available drivers from the database
        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                # WHERE status='available'
                cursor.execute("SELECT username FROM drivers ")
                drivers = [driver[0] for driver in cursor.fetchall()]
            return drivers
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            return []


    def open_assigned_trips_page(self):
        self.clear_content_frame()

        # Header Label for "Assigned Trips"
        header_label = tk.Label(self.content_frame, text="Assigned Trips", font=("Arial", 24, "bold"), bg="#f5f5f5")
        header_label.pack(pady=(20, 10))

        # Frame for holding Treeview and Scrollbars
        trips_frame = tk.Frame(self.content_frame, bg="#f5f5f5", bd=2, relief="solid")
        trips_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))

        # Treeview to display assigned trips
        columns = ("ID", "Name", "Pickup", "Dropoff", "Time", "Driver", "Status")
        self.assigned_trips_list = ttk.Treeview(trips_frame, columns=columns, show="headings")

        # Define column headers
        for col in columns:
            self.assigned_trips_list.heading(col, text=col)
            self.assigned_trips_list.column(col, anchor="center", width=150)

        # Apply alternating row colors
        self.assigned_trips_list.tag_configure("odd", background="#f5f5f5")
        self.assigned_trips_list.tag_configure("even", background="#e6e6e6")

        # Create vertical scrollbar
        vertical_scroll = ttk.Scrollbar(trips_frame, orient="vertical", command=self.assigned_trips_list.yview)
        self.assigned_trips_list.configure(yscrollcommand=vertical_scroll.set)

        # Create horizontal scrollbar
        horizontal_scroll = ttk.Scrollbar(trips_frame, orient="horizontal", command=self.assigned_trips_list.xview)
        self.assigned_trips_list.configure(xscrollcommand=horizontal_scroll.set)

        # Pack Treeview and scrollbars
        self.assigned_trips_list.pack(fill=tk.BOTH, expand=True)
        vertical_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        horizontal_scroll.pack(side=tk.BOTTOM, fill=tk.X)

        # Load assigned trips from the database
        self.load_assigned_trips()

    def load_assigned_trips(self):
        # Clear existing entries
        for row in self.assigned_trips_list.get_children():
            self.assigned_trips_list.delete(row)

        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                SELECT b.id, b.name, b.pickup_location, b.dropoff_location, b.time, b.driver_username, b.status
                FROM bookings b
                WHERE b.status IN ('assigned', 'completed', 'cancelled')
                """
                cursor.execute(sql)
                assigned_trips = cursor.fetchall()

            # Insert assigned trips into the Treeview with alternating row colors
            for i, trip in enumerate(assigned_trips):
                row_tag = "odd" if i % 2 == 0 else "even"
                self.assigned_trips_list.insert("", tk.END, values=trip, tags=(row_tag,))

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            connection.close()



    def clear_content_frame(self):
        # Clear existing content in the frame
        for widget in self.content_frame.winfo_children():
            widget.destroy()
if __name__ == "__main__":
    app = AdminInterface()