import tkinter as tk

def on_click(event):
    text= event.widget.cget("text")

    if text == "=":
        try:
            result= str(eval(entry.get()))
            entry.delete(0,tk.END)
            entry.insert(0,result)
        except:
            entry.delete(0,tk.END)
            entry.insert(0,"error")

    elif text=="C":
        entry.delete(0,tk.END)
        
    else:
        entry.insert(tk.END,text)
root=tk.Tk()
root.title("Simple calculator")


entry=tk.Entry(root,font=("Arial",24),justify="right")
entry.pack(padx=10,pady=10,fill="both")


buttons= [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', 'C', '=', '+']
]

for row in buttons:
    frame=tk.Frame(root)
    frame.pack()
    for label in row:
        btn=tk.Button(frame,text=label,font=("Arial",20),width=4,height=2)
        btn.pack(side=tk.LEFT,padx=5,pady=5)
        btn.bind("<Button-1>",on_click)
root.mainloop()
