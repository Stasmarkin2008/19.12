from tkinter import *
from tkinter import messagebox
from sqlalchemy import create_engine, Select
from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column, Session

engine=create_engine('sqlite:///base.db')

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__='Users'
    id:Mapped[int]=mapped_column(primary_key=True)
    fio:Mapped[str]
    login:Mapped[str]
    password:Mapped[str]
    roleid:Mapped[str]

class Product(Base):
    __tablename__ = 'Products'
    id: Mapped[int] = mapped_column(primary_key=True)
    artikl: Mapped[str]
    name: Mapped[str]
    price: Mapped[float]
    postavid: Mapped[int]
    prouzvodid: Mapped[int]
    categoryid: Mapped[int]
    scidck: Mapped[int]
    quantity: Mapped[int]
    opisan: Mapped[str]
    img: Mapped[str]

class Postav(Base):
    __tablename__='Postavs'
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]

class Category(Base):
    __tablename__ = 'Categorys'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

class Prouzvod(Base):
    __tablename__ = 'Prouzvods'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


def aftoriz():
    logins=login.get()
    passwords=password.get()
    with Session(engine)  as session:
        user=session.scalars(Select(User).where(User.login==logins, 
                            User.password==passwords)).first()
    if user is None:
        messagebox.showerror('Ошибка', "Неверный логин пароль")
    else:
        root.title('Каталог')
        loginsFrame.pack_forget()
        card()

def gost():
    root.title('Каталог')
    loginsFrame.pack_forget()
    card()
    


def card():
    for c in cardFrame.winfo_children():
        c.destroy()
    with Session(engine) as session:
            product=session.scalars(Select(Product)).all()

    for p in product:
        with Session(engine)  as session:
            postav = session.get(Postav, p.postavid)
            categ = session.get(Category, p.categoryid)
            proz = session.get(Prouzvod, p.prouzvodid)
        onecardframe = Frame(cardFrame, bd=1, relief='solid')
        onecardframe.pack(fill='x', pady=10)
        Label(onecardframe, text=f'артикул {p.artikl} имя {p.name} цена {p.price} осталось {p.quantity}').pack(fill='x', pady=5)
        Label(onecardframe, text=f'поставшик {postav.name} категория {categ.name} производитель {proz.name}').pack(fill='x', pady=5)
        Button(onecardframe, text='добавить').pack()
    cardFrame.pack(side='left' ,anchor='nw', padx=10, pady=10)
    glavFrame.pack(fill=BOTH, expand=True)
    root.update_idletasks()

root=Tk()
root.title('Вход')
root.geometry('600x400')

loginsFrame=Frame(root)
Label(loginsFrame, text='Логин').pack(pady=10)
login=Entry(loginsFrame)
login.pack(pady=10)
Label(loginsFrame, text='Пароль').pack(pady=10)
password=Entry(loginsFrame)
password.pack(pady=10)
loginsFrame.pack(pady=10)
Button(loginsFrame, text='войти', command=aftoriz).pack()
Button(loginsFrame, text='войти как гость', command=gost).pack()

glavFrame=Frame(root)
cardFrame=Frame(glavFrame)

root.mainloop()