#pip install pillow
from tkinter import *
from tkinter import messagebox  #popup messages
from PIL import Image, ImageTk  #Used to open and display images.
#Display images in Tkinter applications
# -------------------------------
# Setting up Main Window
# -------------------------------
root = Tk()
root.title("Denomination Counter")
root.configure(bg="light blue") #Without configure().The window would use the default background color provided by your operating system, usually gray.
root.geometry("650x400")

# -------------------------------
# Adding Image and Labels in Main Window
# -------------------------------
upload = Image.open("app_img.png")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)  #PhotoImage() converts the image into a format Tkinter can display.

label = Label(root, image=image, bg="light blue")
label.place(x=180, y=20)    #The image is displayed using a Label.

label1 = Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg="light blue"
)
label1.place(relx=0.5, y=340, anchor=CENTER)    #This creates a text label and places it near the bottom center of the window.relative x=0.5 → Places the widget at 50% of window width.

# -------------------------------
# Function to open messagebox
# -------------------------------
def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    )
    if MsgBox == "ok":
        topwin()

# -------------------------------
# Adding Button in Main Window
# -------------------------------
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="brown",
    fg="white"
)
button1.place(x=260, y=360)

# -------------------------------
# Function for opening new/top window
# -------------------------------
def topwin():
    top = Toplevel()    #creates a child window without closing the main window.
    top.title("Denominations Calculator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")   #width x height + x_position + y_position

    label = Label(top, text="Enter total amount", bg="light grey")
    entry = Entry(top)

    lbl = Label(
        top,
        text="Here are number of notes for each denomination",
        bg="light grey"
    )

    l1 = Label(top, text="2000", bg="light grey")   #These labels represent currency note values
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    # -------------------------------
    # Calculation Function
    # -------------------------------
    def calculator():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000   #quotient
            amount %= 2000  #remainder

            note500 = amount // 500
            amount %= 500

            note100 = amount // 100

            t1.delete(0, END)   #Removes old values before displaying new ones.
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))   #Inserts the calculated values into the output boxes.x
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

    btn = Button(
        top,
        text="Calculate",
        command=calculator,
        bg="brown",
        fg="white"
    )

    # -------------------------------
    # Placing Widgets
    # -------------------------------
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)

    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

# -------------------------------
# Start Main Loop
# -------------------------------
root.mainloop()
