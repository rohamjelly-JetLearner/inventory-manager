from tkinter import *


root=Tk()
root.geometry('300x300')
entry_frame=Frame(root)
entry_frame.place(x=150,y=0)
label_frame=Frame(root)
label_frame.place(x=0,y=0)
button_frame=Frame(root)
button_frame.pack(side='bottom')
prodname=Label(label_frame,text='PRODUCT NAME:',padx=20)
prodname.pack()
prodid=Label(label_frame,text='PRODUCT ID:',padx=20)
priceusd=Label(label_frame,text='PRICE:',padx=20)
amount=Label(label_frame,text='QUANTITY:',padx=20)
p_name=Entry(entry_frame)
p_id=Entry(entry_frame)
price=Entry(entry_frame)
quantity=Entry(entry_frame)
prodid.pack()
priceusd.pack()
amount.pack()
p_name.pack()
p_id.pack()
price.pack()
quantity.pack()
add_item=Button(button_frame,text='ADD ITEM')
delete_item=Button(button_frame,text='DELETE')
clear=Button(button_frame,text='CLEAR')
updadd=Button(button_frame,text='UPDATE/ADD')
add_item.pack(side='right')
delete_item.pack(side='right')
clear.pack(side='right')
updadd.pack(side='right')
listbox=Listbox(root)
listbox.place(x=100,y=100)











root.mainloop()