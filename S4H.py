from tkinter import *
import math

window = Tk()
window.title("Interest Calculator")
window.geometry("500x500")

def interest():
        Principle = principle.get()
        Rate = rate.get()
        Time_Period = tp.get()
        n = An.get()
        try:
                amount = (int(Principle))*(1+(int(Rate))/(int(n))**(int(Time_Period*n)))
                si = (Principle*Rate*Time_Period)/100
                ci = amount-Principle
                result.config(text=f"Simple Interest: {si}")
                result1.config(text=f"Compound Interest: {ci}")
        except ValueError:
                print("Wrong")
        
heading = Label(window,text="Principle: ")
principle = Entry(window)
label1 = Label(window,text="Rate:")
rate = Entry(window)
label2 = Label(window,text="Time Period:")
tp = Entry(window)
label3 = Label(window,text="Annual rate:")
An = Entry(window)
#button = Button(text="Calculate",command=interest(int(principle),int(rate),int(tp),int(An)))
button = Button(text="Calculate",command=interest)
result = Label(text="Simple Interest: ")
result1 = Label(text="Compound Interest: ")
heading.pack()
principle.pack()
label1.pack()
rate.pack()
label2.pack()
tp.pack()
label3.pack()
An.pack()
button.pack()
result.pack()
result1.pack()

window.mainloop()
#principle = 1000
#rate = 0.05
#time_period = 10
#n = 4

#print(compound_interest(principle,rate,time_period,n))
#simple_interest works but compound does not