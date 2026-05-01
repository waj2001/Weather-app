from tkinter import *
import requests

import json

df =Tk()

df.title("weather ststus")

# df.maxsize(width=800,height=400)
# df.minsize(width=400,height=200)

label1 = Label(df,text="*****WEATHER_FORCASTING_APP*****",bg="purple",fg="white")
label1.place(x=575,y=230)

photo = PhotoImage(file="C:/Users/HP/OneDrive/Desktop/photo/weather logo.png")
label2 = Label(df,image=photo)
label2.pack()

photo1 = PhotoImage(file="C:/Users/HP/OneDrive/Desktop/photo/cloud img2.png")
label21 = Label(df,image=photo1)
label21.place(x=50,y=50)

photo2 = PhotoImage(file="C:/Users/HP/OneDrive/Desktop/cloud img.png")
label22 = Label(df,image=photo2)
label22.place(x=860,y=30)



v= StringVar()

def find():
    city = v.get()
    url ="https://api.weatherapi.com/v1/current.json?key=257f82792084463c995180243250302&q="+ city
    df =requests.get(url)
    data = json.loads(df.content)
    label31.config(text=str(data["current"]["temp_c"]))
    label41.config(text=data["current"]["temp_f"])
    label51.config(text=data["current"]["humidity"])
    
    # print("Temprature in celcius= ", data["current"]["temp_c"])
    # print("Temprature in Fernhite= ", data["current"]["temp_f"])
    # print("Temprature in humidity= ", data["current"]["humidity"])


entr = Entry(df,font=("calibri",30),bg="brown",fg="white",textvariable=v)
entr.place(x=475,y=255)

btn = Button(df,text="submit",bg="red",fg="white",command=find)
btn.place(x=650,y=310)

label3 = Label(df,text="Temprature in Calicius :--",bg="purple",fg="white")
label3.place(x=475,y=350)

label31 = Label(df,text="Get Value ",bg="purple",fg="white")
label31.place(x=685,y=350)

label4 = Label(df,text="Temprature in Fernehite :-- ",bg="purple",fg="white")
label4.place(x=475,y=390)

label41 = Label(df,text="Get Value ",bg="purple",fg="white")
label41.place(x=685,y=390)

label5 = Label(df,text="Humidity :--",bg="purple",fg="white")
label5.place(x=475,y=430)

label51 = Label(df,text="Get Value ",bg="purple",fg="white")
label51.place(x=685,y=430)


label6 = Label(df,text="Developed by ==> ***Wazid Ali***",bg="brown",fg="white")
label6.place(x=900,y=570)

label61 = Label(df,text="Phone No. ==> +91-9812051276",bg="brown",fg="white")
label61.place(x=900,y=600)

label62 = Label(df,text="Gmail ==> Wazid5702@gmail.com",bg="brown",fg="white")
label62.place(x=900,y=630)


df.mainloop()