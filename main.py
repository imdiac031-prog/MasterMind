from tkinter import Tk, Label, Button, Entry
import random
from tkinter.ttk import Combobox

window = Tk()
window.title("Master Mind")
window.geometry("400x175")

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)

game_active = False
first_digit = None
second_digit = None
third_digit = None
forth_digit = None
fifth_digit = None
time_left = 60
timer_id = None
tries = 0
max_tries = 5
number = None
user_first_digit = None
user_second_digit = None
user_third_digit = None
user_forth_digit = None
user_fifth_digit = None

def game_inactive():
    global timer_id
    first_digit_Entry.delete(0, "end")
    second_digit_Entry.delete(0, "end")
    third_digit_Entry.delete(0, "end")
    forth_digit_Entry.delete(0, "end")
    fifth_digit_Entry.delete(0, "end")
    first_digit_Entry.config(state="readonly")
    second_digit_Entry.config(state="readonly")
    third_digit_Entry.config(state="readonly")
    forth_digit_Entry.config(state="readonly")
    fifth_digit_Entry.config(state="readonly")
    guess_Button.grid_remove()
    tries_Label.config(text=max_tries)
    tries_Label.config(fg="green")
    timer_Label.config(fg="green")
    if timer_id is not None:
        window.after_cancel(timer_id)
        timer_id = None
    start_Button_clicked()
def level_Combobox_clicked(e):
    global number
    global first_digit
    global second_digit
    global third_digit
    global forth_digit
    global fifth_digit
    global max_tries
    global timer_Label
    global start_Button
    global tries_Label
    global level_Combobox
    match level_Combobox.get():
        case "easy":
            forth_digit_Entry.grid_remove()
            fifth_digit_Entry.grid_remove()
            window.grid_columnconfigure(3, weight=0)
            window.grid_columnconfigure(4, weight=0)
            timer_Label.grid(row=0, column=0,columnspan=1, padx=10, pady=10, sticky="ew")
            start_Button.grid(row=0, column=1,columnspan=1, padx=(0, 10), pady=10, sticky="ew")
            tries_Label.grid(row=0, column=2,columnspan=1, padx=(0, 10), pady=10, sticky="ew")
            level_Combobox.grid(row=1, column=1,columnspan=1, padx=10, pady=10, sticky="ew")
            guess_Button.grid_remove()
            timer_Label.config(text=60)
            timer_Label.config(fg="green")
            max_tries = 5
            tries_Label.config(text= max_tries)
            result_Label.config(text="")

        case "medium":
            fifth_digit_Entry.grid_remove()
            window.grid_columnconfigure(4, weight=0)
            timer_Label.grid(row=0, column=0,columnspan=1, padx=10,pady=10, sticky="ew")
            start_Button.grid(row=0, column=1, columnspan=2, padx=(0,10), pady=10,)
            tries_Label.grid(row=0, column=3,columnspan=1, padx=(0,10), pady=10, sticky="ew")
            level_Combobox.grid(row=1, column=1,columnspan=2, padx=10, pady=(0,10))
            window.grid_columnconfigure(3, weight=1)
            forth_digit_Entry.grid(row=2, column=3, padx=(0,10), pady=(0,10), sticky="ew")
            guess_Button.grid_remove()
            timer_Label.config(text=60)
            timer_Label.config(fg="green")
            max_tries = 7
            tries_Label.config(text= max_tries)
            result_Label.config(text="")

        case "hard":
            timer_Label.config(text= max_tries)
            timer_Label.grid(row=0, column=0, columnspan=2, padx=10, pady=10)
            start_Button.grid(row=0, column=2,columnspan=1, padx=(0,10), pady=10)
            tries_Label.grid(row=0, column=3, columnspan=2, padx=(0,10), pady=10)
            level_Combobox.grid(row=1, column=2,columnspan=1, padx=10, pady=(0,10))
            window.grid_columnconfigure(3, weight=1)
            window.grid_columnconfigure(4, weight=1)
            forth_digit_Entry.grid(row=2, column=3, padx=(0,10), pady=(0,10), sticky="ew")
            fifth_digit_Entry.grid(row=2, column=4, padx=(0,10), pady=(0,10), sticky="ew")
            guess_Button.grid_remove()
            timer_Label.config(text=60)
            timer_Label.config(fg="green")
            max_tries = 10
            tries_Label.config(text= max_tries)
            result_Label.config(text="")

def start_Button_clicked():
    global game_active
    global number
    global first_digit
    global second_digit
    global third_digit
    global forth_digit
    global fifth_digit
    global timer_id
    global time_left
    global tries
    global max_tries

    if start_Button.cget("text") == "start":

        start_Button.config(text="stop")

        tries = 0
        tries_Label.config(text=max_tries)

        time_left = 60
        timer_id = None

        game_active = True
        first_digit_Entry.config(state="normal")
        first_digit_Entry.delete(0, "end")
        first_digit_Entry.config(bg="white")
        second_digit_Entry.config(state="normal")
        second_digit_Entry.delete(0, "end")
        second_digit_Entry.config(bg="white")
        third_digit_Entry.config(state="normal")
        third_digit_Entry.delete(0, "end")
        third_digit_Entry.config(bg="white")
        forth_digit_Entry.config(state="normal")
        forth_digit_Entry.delete(0, "end")
        forth_digit_Entry.config(bg="white")
        fifth_digit_Entry.config(state="normal")
        fifth_digit_Entry.delete(0, "end")
        fifth_digit_Entry.config(bg="white")

        match level_Combobox.get():
            case "easy":
                guess_Button.grid(row=3, column=1, columnspan=1, padx=10, pady=(0, 10), sticky="ew")
            case "medium":
                guess_Button.grid(row=3, column=1, columnspan=2, padx=(0, 10), pady=(0, 10), sticky="ew")
            case "hard":
                guess_Button.grid(row=3, column=2, columnspan=1, padx=10, pady=(0, 10), sticky="ew")

        match level_Combobox.get():
            case "easy":
                number = random.randint(100, 999)
                first_digit = number // 100
                second_digit = (number // 10) % 10
                third_digit = number % 10
            case "medium":
                number = random.randint(1000, 9999)
                first_digit = number // 1000
                second_digit = (number // 100) % 10
                third_digit = (number // 10) % 10
                forth_digit = number % 10
                max_tries = 7
            case "hard":
                number = random.randint(10000, 99999)
                first_digit = number // 10000
                second_digit = (number // 1000) % 10
                third_digit = (number // 100) % 10
                forth_digit = (number // 10) % 10
                fifth_digit = number % 10
                max_tries = 10

        level_Combobox.config(state="disabled")
        guess_Button.config(state="normal")

        if timer_id is not None:
            window.after_cancel(timer_id)
            timer_id = None
        timer()
    elif start_Button.cget("text") == "stop":\

        start_Button.config(text="start")
        level_Combobox.config(state="readonly")
        guess_Button.config(state="disabled")

        window.after_cancel(timer_id)
        timer_id = None




def timer():
    global time_left
    global timer_id
    global game_active
    if time_left > 0 :
        time_left -= 1
        timer_Label.config(text= time_left)
        timer_id = window.after(1000, timer)
    if time_left <= 20:
        timer_Label.config(fg="orange")
    if time_left <= 10:
        timer_Label.config(fg="red")
    if time_left == 0:
        game_active = False
        timer_id = None
        result_Label.config(text="you lost! the number was " + str(number), fg="red")
        start_Button.config(text="start")
        level_Combobox.config(state="readonly")

def guess_Button_clicked():
    global first_digit
    global second_digit
    global third_digit
    global forth_digit
    global fifth_digit
    global user_first_digit
    global user_second_digit
    global user_third_digit
    global user_forth_digit
    global user_fifth_digit
    global max_tries
    global tries
    global game_active
    global timer_id
    tries +=1
    tries_Label.config(text= max_tries - tries)
    if tries > (max_tries /2):
        tries_Label.config(fg="red")

    if first_digit_Entry.get() != "":
        user_first_digit = int(first_digit_Entry.get())
    if second_digit_Entry.get() != "":
        user_second_digit = int(second_digit_Entry.get())
    if third_digit_Entry.get() != "":
        user_third_digit = int(third_digit_Entry.get())
    if forth_digit_Entry.get() != "":
        user_forth_digit = int(forth_digit_Entry.get())
    if fifth_digit_Entry.get() != "":
        user_fifth_digit = int(fifth_digit_Entry.get())

    match level_Combobox.get():
        case "easy":
            if user_first_digit == first_digit:
                user_first_digit = "correct"
            elif user_first_digit == second_digit or user_first_digit == third_digit:
                user_first_digit = "wrong position"
            elif user_first_digit != first_digit or user_first_digit != second_digit or user_first_digit != third_digit:
                user_first_digit = "wrong"
            if user_second_digit == second_digit:
                user_second_digit = "correct"
            elif user_second_digit == first_digit or user_second_digit == third_digit:
                user_second_digit = "wrong position"
            elif user_second_digit != second_digit or user_second_digit != first_digit or user_second_digit != third_digit:
                user_second_digit = "wrong"
            if user_third_digit == third_digit:
                user_third_digit = "correct"
            elif user_third_digit == first_digit or user_third_digit == second_digit:
                user_third_digit = "wrong position"
            elif user_third_digit != third_digit or user_third_digit != first_digit or user_third_digit != second_digit:
                user_third_digit = "wrong"

        case "medium":
            if user_first_digit == first_digit:
                user_first_digit = "correct"
            elif user_first_digit == second_digit or user_first_digit == third_digit or user_first_digit == forth_digit:
                user_first_digit = "wrong position"
            elif user_first_digit != first_digit or user_first_digit != second_digit or user_first_digit != third_digit or user_first_digit != forth_digit:
                user_first_digit = "wrong"
            if user_second_digit == second_digit:
                user_second_digit = "correct"
            elif user_second_digit == first_digit or user_second_digit == third_digit or user_second_digit == forth_digit:
                user_second_digit = "wrong position"
            elif user_second_digit != second_digit or user_second_digit != first_digit or user_second_digit != third_digit or user_second_digit != forth_digit:
                user_second_digit = "wrong"
            if user_third_digit == third_digit:
                user_third_digit = "correct"
            elif user_third_digit == first_digit or user_third_digit == second_digit or user_third_digit == forth_digit:
                user_third_digit = "wrong position"
            elif user_third_digit != third_digit or user_third_digit != first_digit or user_third_digit != second_digit or user_third_digit != forth_digit:
                user_third_digit = "wrong"
            if user_forth_digit == forth_digit:
                user_forth_digit = "correct"
            elif user_forth_digit == first_digit or user_forth_digit == second_digit or user_forth_digit == third_digit:
                user_forth_digit = "wrong position"
            elif user_forth_digit != forth_digit or user_forth_digit != first_digit or user_forth_digit != second_digit or user_forth_digit != third_digit:
                user_forth_digit = "wrong"

        case "hard":
            if user_first_digit == first_digit:
                user_first_digit = "correct"
            elif user_first_digit == second_digit or user_first_digit == third_digit or user_first_digit == forth_digit or user_first_digit == fifth_digit:
                user_first_digit = "wrong position"
            elif user_first_digit != first_digit or user_first_digit != second_digit or user_first_digit != third_digit or user_first_digit != forth_digit or user_first_digit != fifth_digit:
                user_first_digit = "wrong"
            if user_second_digit == second_digit:
                user_second_digit = "correct"
            elif user_second_digit == first_digit or user_second_digit == third_digit or user_second_digit == forth_digit or user_second_digit == fifth_digit:
                user_second_digit = "wrong position"
            elif user_second_digit != second_digit or user_second_digit != first_digit or user_second_digit != third_digit or user_second_digit != forth_digit or user_second_digit != fifth_digit:
                user_second_digit = "wrong"
            if user_third_digit == third_digit:
                user_third_digit = "correct"
            elif user_third_digit == first_digit or user_third_digit == second_digit or user_third_digit == forth_digit or user_third_digit == fifth_digit:
                user_third_digit = "wrong position"
            elif user_third_digit != third_digit or user_third_digit != first_digit or user_third_digit != second_digit or user_third_digit != forth_digit or user_third_digit != fifth_digit:
                user_third_digit = "wrong"
            if user_forth_digit == forth_digit:
                user_forth_digit = "correct"
            elif user_forth_digit == first_digit or user_forth_digit == second_digit or user_forth_digit == third_digit or user_forth_digit == fifth_digit:
                user_forth_digit = "wrong position"
            elif user_forth_digit != forth_digit or user_forth_digit != first_digit or user_forth_digit != second_digit or user_forth_digit != third_digit or user_forth_digit != fifth_digit:
                user_forth_digit = "wrong"
            if user_fifth_digit == fifth_digit:
                user_fifth_digit = "correct"
            elif user_fifth_digit == first_digit or user_fifth_digit == second_digit or user_fifth_digit == third_digit or user_fifth_digit == forth_digit:
                user_fifth_digit = "wrong position"
            elif user_fifth_digit != fifth_digit or user_fifth_digit != first_digit or user_fifth_digit != second_digit or user_fifth_digit != third_digit or user_fifth_digit != forth_digit:
                user_fifth_digit = "wrong"

    match user_first_digit:
        case "correct":
            first_digit_Entry.config(bg="green")
        case "wrong position":
            first_digit_Entry.config(bg="yellow")
        case "wrong":
            first_digit_Entry.config(bg="red")

    match user_second_digit:
        case "correct":
            second_digit_Entry.config(bg="green")
        case "wrong position":
            second_digit_Entry.config(bg="yellow")
        case "wrong":
            second_digit_Entry.config(bg="red")

    match user_third_digit:
        case "correct":
            third_digit_Entry.config(bg="green")
        case "wrong position":
            third_digit_Entry.config(bg="yellow")
        case "wrong":
            third_digit_Entry.config(bg="red")

    match user_forth_digit:
        case "correct":
            forth_digit_Entry.config(bg="green")
        case "wrong position":
            forth_digit_Entry.config(bg="yellow")
        case "wrong":
            forth_digit_Entry.config(bg="red")

    match user_fifth_digit:
        case "correct":
            fifth_digit_Entry.config(bg="green")
        case "wrong position":
            fifth_digit_Entry.config(bg="yellow")
        case "wrong":
            fifth_digit_Entry.config(bg="red")

    if level_Combobox.get() == "easy":
        if user_first_digit == "correct" and user_second_digit == "correct" and user_third_digit == "correct":
            game_active = False
            result_Label.config(text="you won!", fg="green")
            game_inactive()
        elif tries == max_tries:
            game_active = False
            result_Label.config(text= "you lost! the number was " + str(number), fg="red")
            game_inactive()

    elif level_Combobox.get() == "medium":
        if user_first_digit == "correct" and user_second_digit == "correct" and user_third_digit == "correct" and user_forth_digit == "correct":
            game_active = False
            result_Label.config(text="you won!", fg="green")
            game_inactive()
        elif tries == max_tries:
            game_active = False
            result_Label.config(text="you lost! the number was " + str(number), fg="red")
            game_inactive()

    elif level_Combobox.get() == "hard":
        if user_first_digit == "correct" and user_second_digit == "correct" and user_third_digit == "correct" and user_forth_digit == "correct" and user_fifth_digit == "correct":
                game_active = False
                result_Label.config(text="you won!", fg="green")
                game_inactive()
        elif tries == max_tries:
                game_active = False
                result_Label.config(text="you lost! the number was " + str(number), fg="red")
                game_inactive()

timer_Label = Label(window, text=time_left, fg="green")
timer_Label.grid(row=0, column=0, padx= 10, pady= 10, sticky="ew")

start_Button = Button(window, text="start", command= start_Button_clicked, bg="black", fg="white")
start_Button.grid(row=0, column=1, padx= (0,10), pady= 10, sticky="ew")

tries_Label = Label(window, text= max_tries, fg="green")
tries_Label.grid(row=0, column=2, padx=(0,10), pady= 10, sticky="ew")

level_Combobox = Combobox(window, values=("easy", "medium", "hard"), state="readonly")
level_Combobox.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
level_Combobox.bind("<<ComboboxSelected>>", level_Combobox_clicked)
level_Combobox.current(0)

first_digit_Entry = Entry(window, width=20, state="readonly")
first_digit_Entry.grid(row=2, column=0, padx=10,pady=(0,10), sticky="ew")

second_digit_Entry = Entry(window, width=20, state="readonly")
second_digit_Entry.grid(row=2, column=1, padx=(0,10), pady=(0,10), sticky="ew")

third_digit_Entry = Entry(window, width=20, state="readonly")
third_digit_Entry.grid(row=2,column=2,padx=(0,10), pady=(0,10), sticky="ew")

forth_digit_Entry = Entry(window, width=20, state="readonly")

fifth_digit_Entry = Entry(window, width=20, state="readonly")

guess_Button = Button(window, text="guess", command=guess_Button_clicked, bg="black", fg="white")

result_Label = Label(window, text="")
result_Label.grid(row=4, column=0, columnspan=5, padx=10, pady=(0,10), sticky="ew")

window.mainloop()