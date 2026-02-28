import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import pymysql

class DriverInterface:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Driver Interface - Taxi Booking System")
        self.root.geometry("1080x600")
        self.current_username = None 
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

        # login page
        self.open_login_page()

        # main loop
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

        booking_button = tk.Button(
            self.sidebar_frame, text="Assigned Bookings", font=("Arial", 14), command=self.open_assigned_bookings_page
        )
        booking_button.pack(pady=(button_spacing, 20), padx=10)

        account_button = tk.Button(
            self.sidebar_frame, text="My Account", font=("Arial", 14), command=self.open_account_page
        )
        account_button.pack(pady=(button_spacing, 20), padx=10)

        history_button = tk.Button(
            self.sidebar_frame, text="Completed Rides", font=("Arial", 14), command=self.open_completed_rides_page
        )
        history_button.pack(pady=(button_spacing, 20), padx=10)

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

        # Register Button
        register_button = tk.Button(
            login_frame, text="Register", font=("Arial", 12), bg="#5170A8", fg="white", 
            command=self.open_register_page
        )
        register_button.grid(row=4, column=0, columnspan=2, pady=5, ipadx=10)

    def login(self, username, password):
        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = "SELECT * FROM drivers WHERE username=%s AND password=%s"
                cursor.execute(sql, (username, password))
                result = cursor.fetchone()

            if result:
                self.current_username = username
                messagebox.showinfo("Login Successful", f"Welcome {username}!")
                self.open_booking_page()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password.")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            connection.close()

    def open_register_page(self):
        """Display the registration page with a clean grid layout."""
        self.clear_content_frame()
        self.content_frame.config(bg="#f5f5f5")

        register_frame = tk.Frame(self.content_frame, bg="#f5f5f5", bd=2, relief=tk.SOLID, padx=20, pady=20)
        register_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Title
        tk.Label(register_frame, text="Register", font=("Arial", 24, "bold"), bg="#f5f5f5", fg="#035183").grid(row=0, column=0, columnspan=2, pady=10)

        # Fields
        labels = ["Username:", "Password:", "Confirm Password:", "Email:", "Phone Number:"]
        entries = []
        for i, label_text in enumerate(labels, start=1):
            tk.Label(register_frame, text=label_text, font=("Arial", 16), bg="#f5f5f5").grid(row=i, column=0, sticky="e", padx=10, pady=5)
            entry = tk.Entry(register_frame, font=("Arial", 14), width=25)
            entry.grid(row=i, column=1, padx=10, pady=5)
            entries.append(entry)

        # Register Button
        register_button = tk.Button(
            register_frame, text="Register", font=("Arial", 14, "bold"), bg="#035183", fg="white",
            command=lambda: self.register_user(entries[0].get(), entries[1].get(), entries[2].get(), entries[3].get(), entries[4].get())
        )
        register_button.grid(row=len(labels) + 1, column=0, columnspan=2, pady=20, ipadx=10)

        # Back to Login Button
        back_button = tk.Button(
            register_frame, text="Back to Login", font=("Arial", 12), bg="#5170A8", fg="white",
            command=self.open_login_page
        )
        back_button.grid(row=len(labels) + 2, column=0, columnspan=2, pady=5, ipadx=10)

    
    def register_user(self, username, password, confirm_password, email, phone_number):
        if not username or not password or not confirm_password or not email or not phone_number:
            messagebox.showerror("Error", "All fields are required!")
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match!")
            return

        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                INSERT INTO drivers (username, password, email, phone_number)
                VALUES (%s, %s, %s, %s)
                """
                cursor.execute(sql, (username, password, email, phone_number))
                connection.commit()

            messagebox.showinfo("Success", "Registration successful!")
            self.open_login_page()

        except pymysql.IntegrityError:
            messagebox.showerror("Error", "Username already exists.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            connection.close()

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

    def open_assigned_bookings_page(self):
        self.clear_content_frame()

        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                SELECT bookings.id, bookings.name, bookings.pickup_location, bookings.dropoff_location,
                    bookings.time, bookings.status, drivers.phone_number 
                FROM bookings 
                JOIN drivers ON bookings.driver_username = drivers.username 
                WHERE bookings.driver_username = %s AND bookings.status = 'assigned'
                """
                cursor.execute(sql, (self.current_username,))
                assigned_bookings = cursor.fetchall()

            if not assigned_bookings:
                messagebox.showinfo("No Assigned Bookings", "You have no assigned bookings.")
                return

            # Create a frame to hold the Treeview and scrollbars
            bookings_frame = tk.Frame(self.content_frame, bg="#f5f5f5", bd=2, relief="solid", padx=10, pady=10)
            bookings_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

            # Columns for the Treeview
            columns = ("ID", "Name", "Pickup", "Dropoff", "Time", "Status", "Phone Number")
            booking_treeview = ttk.Treeview(bookings_frame, columns=columns, show="headings")

            # Define header style
            booking_treeview.tag_configure("header", background="#5170A8", foreground="white", font=("Arial", 12, "bold"))

            # Set column headings and apply styles
            for col in columns:
                booking_treeview.heading(col, text=col, anchor="w")
                booking_treeview.column(col, width=150, anchor="w")

            # Apply header styling to all columns
            for col in columns:
                booking_treeview.heading(col)

            # Scrollbars for vertical and horizontal scrolling
            vertical_scroll = ttk.Scrollbar(bookings_frame, orient="vertical", command=booking_treeview.yview)
            horizontal_scroll = ttk.Scrollbar(bookings_frame, orient="horizontal", command=booking_treeview.xview)
            booking_treeview.configure(yscrollcommand=vertical_scroll.set, xscrollcommand=horizontal_scroll.set)

            # Pack scrollbars
            vertical_scroll.pack(side=tk.RIGHT, fill=tk.Y)
            horizontal_scroll.pack(side=tk.BOTTOM, fill=tk.X)

            # Insert booking data into the Treeview and add alternating row colors
            for i, booking in enumerate(assigned_bookings):
                row_tag = 'odd' if i % 2 == 0 else 'even'
                booking_treeview.insert("", tk.END, values=booking, tags=(row_tag,))

            # Apply row styling for alternating colors
            booking_treeview.tag_configure("odd", background="#f5f5f5")
            booking_treeview.tag_configure("even", background="#e6e6e6")

            booking_treeview.pack(fill=tk.BOTH, expand=True)

            # Button Frame for actions
            button_frame = tk.Frame(self.content_frame, bg="#f5f5f5")
            button_frame.pack(pady=10)

            # Mark Completed Button
            mark_completed_button = tk.Button(
                button_frame, text="Mark as Completed", command=lambda: self.mark_booking_completed(booking_treeview),
                font=("Arial", 16, "bold"), bg="#035183", fg="white", relief="raised", bd=2, padx=10, pady=5
            )
            mark_completed_button.grid(row=0, column=0, padx=10)

            # Refuse Ride Button
            refuse_ride_button = tk.Button(
                button_frame, text="Refuse Ride", command=lambda: self.refuse_ride(booking_treeview),
                font=("Arial", 16, "bold"), bg="#d9534f", fg="white", relief="raised", bd=2, padx=10, pady=5
            )
            refuse_ride_button.grid(row=0, column=1, padx=10)

            # Adjust grid weight for better responsiveness
            self.content_frame.grid_rowconfigure(0, weight=1)
            self.content_frame.grid_columnconfigure(0, weight=1)

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {str(e)}")

        finally:
            connection.close()

    def refuse_ride(self, booking_treeview):
        selected_item = booking_treeview.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a booking to refuse.")
            return

        booking_id = booking_treeview.item(selected_item, "values")[1]  # Get booking ID from selected row
        confirm = messagebox.askyesno("Confirm Refusal", f"Are you sure you want to refuse booking ID {booking_id}?")

        if confirm:
            try:
                connection = pymysql.connect(
                    host="localhost", user="root", password="txt#0190304", database="taxi_booking"
                )
                with connection.cursor() as cursor:
                    sql_update = "UPDATE bookings SET status = 'pending' WHERE id = %s"
                    cursor.execute(sql_update, (booking_id,))
                    connection.commit()

                messagebox.showinfo("Success", f"Booking ID {booking_id} status set to 'pending'.")
                self.open_assigned_bookings_page()  # Refresh the page to show updated status

            except Exception as e:
                messagebox.showerror("Database Error", f"Error: {str(e)}")
            
            finally:
                connection.close()




    def mark_booking_completed(self, booking_treeview):
        selected_item = booking_treeview.selection()
        if not selected_item:
            messagebox.showerror("No Selection", "Please select a booking to mark as completed.")
            return

        booking_id = booking_treeview.item(selected_item)["values"][0]

        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = "UPDATE bookings SET status = 'completed' WHERE id = %s"
                cursor.execute(sql, (booking_id,))
                connection.commit()

            booking_treeview.item(selected_item, values=("Completed",))

            messagebox.showinfo("Booking Completed", f"Booking {booking_id} has been marked as completed.")

        except Exception as e:
            messagebox.showerror("Database Error", f"Error marking booking as completed: {str(e)}")

        finally:
            connection.close()

    def open_completed_rides_page(self):
        if not self.current_username:
            messagebox.showerror("Error", "You must be logged in to access this page.")
            return

        self.clear_content_frame()

        # Create a header for the page
        tk.Label(self.content_frame, text="Completed Rides", font=("Arial", 24, "bold"), bg="#f5f5f5").pack(pady=20)

        try:
            connection = pymysql.connect(
                host="localhost", user="root", password="txt#0190304", database="taxi_booking"
            )
            with connection.cursor() as cursor:
                sql = """
                SELECT username, id, pickup_location, dropoff_location, time
                FROM bookings
                WHERE driver_username=%s AND status='completed'
                """
                cursor.execute(sql, (self.current_username,))
                rides = cursor.fetchall()

            if rides:
                # Create a frame to hold the Treeview and scrollbars
                rides_frame = tk.Frame(self.content_frame, bg="#f5f5f5", bd=2, relief="solid", padx=10, pady=10)
                rides_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

                # Define columns for the Treeview
                columns = ("username", "id", "pickup_location", "dropoff_location", "time")
                ride_list = ttk.Treeview(rides_frame, columns=columns, show='headings')

                # Style columns and headers
                for col in columns:
                    ride_list.heading(col, text=col, anchor='w')
                    ride_list.column(col, width=200, anchor='w')

                # Scrollbars for vertical and horizontal scrolling
                vertical_scroll = ttk.Scrollbar(rides_frame, orient="vertical", command=ride_list.yview)
                horizontal_scroll = ttk.Scrollbar(rides_frame, orient="horizontal", command=ride_list.xview)
                ride_list.configure(yscrollcommand=vertical_scroll.set, xscrollcommand=horizontal_scroll.set)

                # Pack scrollbars
                vertical_scroll.pack(side=tk.RIGHT, fill=tk.Y)
                horizontal_scroll.pack(side=tk.BOTTOM, fill=tk.X)

                # Apply alternating row colors
                ride_list.tag_configure("odd", background="#f5f5f5")
                ride_list.tag_configure("even", background="#e6e6e6")

                # Insert rides data into the Treeview
                for i, ride in enumerate(rides):
                    row_tag = 'odd' if i % 2 == 0 else 'even'
                    ride_list.insert("", tk.END, values=ride, tags=(row_tag,))

                # Pack the Treeview
                ride_list.pack(fill=tk.BOTH, expand=True)

            else:
                messagebox.showinfo("No Completed Rides", "You have no completed rides.")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            connection.close()


    def open_account_page(self):
        if not self.current_username:
            messagebox.showerror("Error", "You must be logged in to access this page.")
            return

        self.clear_content_frame()
       
        try:
            connection = pymysql.connect(
                host="localhost",
                user="root",
                password="txt#0190304",
                database="taxi_booking"
            )

            with connection.cursor() as cursor:
                sql = "SELECT username, email FROM drivers WHERE username=%s"
                cursor.execute(sql, (self.current_username,))
                result = cursor.fetchone()

            if result:
                username, email = result

                # Create a frame for the content
                account_frame = tk.Frame(self.content_frame, bg="#f9f9f9", bd=2, relief="solid", padx=20, pady=20)
                account_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nw")

                # Title
                tk.Label(account_frame, text="Account Information", font=("Arial", 20, "bold"), bg="#f9f9f9").grid(
                    row=0, column=0, columnspan=2, pady=20
                )

                # Username and email display
                tk.Label(account_frame, text=f"Username: {username}", font=("Arial", 15), bg="#f9f9f9").grid(row=1, column=0, columnspan=2, pady=(5, 10))
                tk.Label(account_frame, text=f"Email: {email}", font=("Arial", 15), bg="#f9f9f9").grid(row=2, column=0, columnspan=2, pady=(5, 20))

                # Password Change Form
                tk.Label(account_frame, text="Current Password:", font=("Arial", 15), bg="#f9f9f9").grid(row=3, column=0, sticky="e", pady=(10, 5))
                current_password_entry = tk.Entry(account_frame, show='*', font=("Arial", 12), bg="#f5f5f5", bd=2)
                current_password_entry.grid(row=3, column=1, pady=(10, 5))

                tk.Label(account_frame, text="New Password:", font=("Arial", 15), bg="#f9f9f9").grid(row=4, column=0, sticky="e", pady=(10, 5))
                new_password_entry = tk.Entry(account_frame, show='*', font=("Arial", 12), bg="#f5f5f5", bd=2)
                new_password_entry.grid(row=4, column=1, pady=(10, 5))

                tk.Label(account_frame, text="Confirm New Password:", font=("Arial", 15), bg="#f9f9f9").grid(row=5, column=0, sticky="e", pady=(10, 5))
                confirm_new_password_entry = tk.Entry(account_frame, show='*', font=("Arial", 12), bg="#f5f5f5", bd=2)
                confirm_new_password_entry.grid(row=5, column=1, pady=(10, 5))

                # Change Password Button
                change_button = tk.Button(
                    account_frame,
                    text="Change Password",
                    command=lambda: self.verify_and_change_password(current_password_entry.get(), new_password_entry.get(), confirm_new_password_entry.get()),
                    font=("Arial", 16, "bold"),
                    bg="#035183",
                    fg='white',
                    bd=2,
                    relief="raised"
                )
                change_button.grid(row=6, column=0, columnspan=2, pady=20)

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        
        finally:
            connection.close()

#users

    def verify_and_change_password(self, current_password, new_password, new_confirm):
        if new_password != new_confirm:
            messagebox.showerror("Error", "New passwords do not match.")
            return

        try:
            connection = pymysql.connect(
                host="localhost",
                user="root",
                password="txt#0190304",
                database="taxi_booking"
            )

            with connection.cursor() as cursor:
                sql_verify = "SELECT * FROM drivers WHERE username=%s AND password=%s"
                cursor.execute(sql_verify, (self.current_username, current_password))
                result_verify = cursor.fetchone()

                if not result_verify:
                    messagebox.showerror("Error", "Current password is incorrect.")
                    return

                sql_update = "UPDATE drivers SET password=%s WHERE username=%s"
                cursor.execute(sql_update, (new_password, self.current_username))
                connection.commit()

            messagebox.showinfo("Success", "Password changed successfully!")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            connection.close()

    def clear_content_frame(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    DriverInterface()
