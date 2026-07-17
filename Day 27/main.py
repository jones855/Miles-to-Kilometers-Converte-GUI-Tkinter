from tkinter import *

def miles_to_km():
    mile =float(miles.get())
    km =round(mile * 1.60934)
    km_result.config(text=f"{km}")

window = Tk()
window.title("Miles to Kilometers Converter")
window.config(padx=20, pady=20)


miles = Entry(width=7)
miles.grid(row=0, column=1)


miles_l =Label( text="Miles")
miles_l.grid(row=0, column=2)

is_equal =Label( text="Equal")
is_equal.grid(row=1, column=0)

km_result = Label( text="0")
km_result.grid(row=1, column=1)

kilometers = Label( text="Km")
kilometers.grid(row=1, column=2)


cal =Button(text="calculate", command=miles_to_km)
cal.grid(row=2, column=1)



















window.mainloop()
