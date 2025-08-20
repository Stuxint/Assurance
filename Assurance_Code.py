#-----------------I MADE AN APP WHICH EVADES PARENTAL CONTROLS!!!---------------------------------
from tkinter import *
from tkinter import PhotoImage
import undetected_chromedriver as uc
from tkinter import messagebox
import threading, os, sys, google.generativeai as genai

#-----------DEFINING FUNCTIONS FOR ELEMENTS IN GUI-------------------
genai.configure(api_key="your api key")
model = genai.GenerativeModel('gemini-2.0-flash')

def open():
    url.config(state=DISABLED)
    global web
    website = url.get()
    if website == '':
        messagebox.showerror("Error", "Website Wasn't Specified!!!")
        url.config(state=NORMAL)
        url.delete(0, END)
    else:
        prompt = f"""
        I will give you a domain name{website}. You will guess the single, most likely full URL associated with that domain. 
        Your response should contain only the complete URL and nothing else. Do not add any extra text, explanations, 
        or formatting. If the domain is for a major company or organization, guess the URL for their main page or a 
        very common resource. If the domain seems generic, guess a common URL path like /blog, /support, or /contact. 
        The response must begin with http:// or https://
        """
        answer = model.generate_content([prompt], stream=False)
        response = answer.text.strip()
        web = uc.Chrome()
        web.get(f'{response}')
        url.config(state=NORMAL)
        url.delete(0, END)

def leave():
    if 'web' in globals():
        if web.service.is_connectable():
            web.quit()
            url.config(state=NORMAL)
            url.delete(0, END)
        else:
            messagebox.showerror("Error", "Browser Hasn't Been Opened Yet.")
    else:
        messagebox.showerror("Error", "Browser Hasn't Been Opened Yet.")
    
def start_task():
    task_thread = threading.Thread(
        target=open,
        arg=(url,),
        daemon=True
    )
    task_thread.start()

def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and for PyInstaller
    """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        # For development, use the current working directory
        base_path = os.path.abspath(".")

    # Construct the full path to the resource
    return os.path.join(base_path, relative_path)


#-----------DEFINING SPECIAL ELEMENTS FOR GUI-------------------
root = Tk()
root.geometry("320x400")
root.configure(background="#121212")
root.resizable(False, False)
root.title("Assurance")

logo_file_path = resource_path('Path to Logo')
logo = PhotoImage(file=logo_file_path)  
# Set the window's icon to the logo
root.iconphoto(False, logo)

#-----------DEFINING ELEMENTS IN GUI-------------------
title = Label(root, text="Please Enter Details:", font=("Arial", 18, 'bold'), fg='white', bg='#121212', justify=CENTER)
title.pack(pady=10)

url_l = Label(root, text="Website's URL: ", font=("Arial", 13, 'bold'), fg='white', bg='#121212', justify=LEFT)
url_l.pack(pady=20)

url = Entry(root, font=("courier", 11), fg='black', bg='white', width=30, justify=CENTER)
url.pack(pady=2)

run = Button(root, text="Open", font=("Courier", 13, 'bold'), fg='#121212', bg='lightgreen', justify=CENTER, width=12, height=1)
run.pack(pady=20)
run.config(command=open)

exit = Button(root, text="Leave", font=("Courier", 13, 'bold'), fg='#121212', bg='red', justify=CENTER, width=12, height=1)
exit.pack()
exit.config(command=leave)

update = Label(root, text='Updates Coming Soon!!!', font=("Arial", 10, 'bold'), fg='white', bg='#121212', justify=CENTER)
update.pack(pady=60)


root.mainloop()