from tkinter import ttk
from tkinter import *
import sqlite3
import datetime
from datetime import timedelta
connection = sqlite3.connect('mydb.db')
cursor = connection.cursor()

def read_meal():
    MinDate=datetime.datetime.now()
    MaxDate=datetime.datetime.now()+timedelta(days=1, hours=0)
    
    def click_reload():
        global MinDate, MaxDate
        MinDate=datetime.datetime.strptime(txtDatemin.get(), '%Y-%m-%d')
        MaxDate=datetime.datetime.strptime(txtDatemax.get(), '%Y-%m-%d')
        fill_table()
        
    def fill_table():
        global MinDate, MaxDate
        for i in tree.get_children():        
            tree.delete(i)
        with connection:
            cursor.execute('SELECT * FROM Meal WHERE Date > ? AND Date < ?', (MinDate, MaxDate,))
            res=cursor.fetchall()
        BSum=0
        GSum=0        
        USum=0
        KSum=0
        UDozeSum=0
        for row in res:        
            tree.insert("", END, value=row)
            BSum+=float(row[10])
            GSum+=float(row[11])
            USum+=float(row[12])
            KSum+=float(row[13])
            UDozeSum+=float(row[17])
        lblBSum['text']='Белков: '+str(round(BSum, 2))
        lblGSum['text']='Жиров: '+str(round(GSum, 2))
        lblUSum['text']='Углеводов: '+str(round(USum, 2))
        lblKSum['text']='Ккалл.: '+str(round(KSum, 2))
        lblDozeSum['text']='Инсулина: '+str(round(UDozeSum, 2))

    selected=''
    def delete_item():
        global selected
        with connection:
            cursor.execute('DELETE FROM Meal WHERE id = ?', (selected[0],))
            connection.commit()
        fill_table()
        
    def item_selected(event):
        global selected
        selected=0
        for selected_item in tree.selection():
            item=tree.item(selected_item)
            selected=item["values"]            
        
    report = Tk()
    report.title("Отчёт")
    report.geometry('1750x600')
    columns = ("id", "date", "prod", "w1", "w2", "w3", "w4", "w5", "w6", "glunow", "sumb", "sumg",
               "sumu", "sumk", "fchi", "koef", "target", "doze", "pause") 
    tree=ttk.Treeview(report, columns=columns, show="headings", height=15)
    tree.grid(row=0, column=0, columnspan=4, sticky=NS)    
    tree.heading("id", text="id")
    tree.heading("date", text="Дата")
    tree.heading("prod", text="Продукты")
    tree.heading("w1", text="Вес 1")
    tree.heading("w2", text="Вес 2")
    tree.heading("w3", text="Вес 3")
    tree.heading("w4", text="Вес 4")
    tree.heading("w5", text="Вес 5")
    tree.heading("w6", text="Вес 6")
    tree.heading("glunow", text="Замер")
    tree.heading("sumb", text="Сум. белки")
    tree.heading("sumg", text="Сум. жиры")
    tree.heading("sumu", text="Сум. углеводы")
    tree.heading("sumk", text="Сум. Ккалл.")
    tree.heading("fchi", text="ФЧИ")
    tree.heading("koef", text="Коэф.")
    tree.heading("target", text="Цель")
    tree.heading("doze", text="Инсулин")
    tree.heading("pause", text="Пауза")
    tree.column("#1", stretch=NO, width=30)
    tree.column("#2", stretch=NO, width=100)
    tree.column("#3", stretch=NO, width=250)#Продукты
    tree.column("#4", stretch=NO, width=50)#Вес 1
    tree.column("#5", stretch=NO, width=50)
    tree.column("#6", stretch=NO, width=50)
    tree.column("#7", stretch=NO, width=50)
    tree.column("#8", stretch=NO, width=50)
    tree.column("#9", stretch=NO, width=50)
    tree.column("#10", stretch=NO, width=50)
    tree.column("#11", stretch=NO, width=70)#Белки
    tree.column("#12", stretch=NO, width=70)#Жиры
    tree.column("#13", stretch=NO, width=70)#углеводы
    tree.column("#14", stretch=NO, width=70)#Ккалл.
    tree.column("#15", stretch=NO, width=50)
    tree.column("#16", stretch=NO, width=50)
    tree.column("#17", stretch=NO, width=50)
    tree.column("#18", stretch=NO, width=60)#Инсулин
    tree.column("#19", stretch=NO, width=50)
    scrollbar=ttk.Scrollbar(report, orient=VERTICAL, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=0, column=6, sticky=NS)
    lbl=Label(report, text='Всего за период:')
    lbl.grid(row=1, column=0, padx=5, pady=5, sticky=W)
    lblBSum=Label(report, text='')
    lblBSum.grid(row=2, column=0, padx=5, pady=5, sticky=W)
    lblGSum=Label(report, text='')
    lblGSum.grid(row=3, column=0, padx=5, pady=5, sticky=W)  
    lblUSum=Label(report, text='')
    lblUSum.grid(row=4, column=0, padx=5, pady=5, sticky=W)
    lblKSum=Label(report, text='')
    lblKSum.grid(row=5, column=0, padx=5, pady=5, sticky=W)    
    lblDozeSum=Label(report, text='')
    lblDozeSum.grid(row=6, column=0, padx=5, pady=5, sticky=W)
    lbl=Label(report, text='Начало')
    lbl.grid(row=1, column=1, padx=5, pady=5, sticky=W)
    lbl=Label(report, text='Конец')
    lbl.grid(row=1, column=1, padx=5, pady=5)    
    txtDatemin = Entry(report, width=10)
    txtDatemin.grid(column=1, row=2, padx=5, pady=5, sticky=W)
    txtDatemax = Entry(report, width=10)
    txtDatemax.grid(column=1, row=2, padx=5, pady=5)
    txtDatemin.insert(0, MinDate.date())
    txtDatemax.insert(0, MaxDate.date())
    btn = Button(report, text="Вывести", bg="white", fg="black", command=click_reload)
    btn.grid(column=1, row=2, padx=5, pady=5, sticky=E)
    btn = Button(report, text="Удалить", bg="white", fg="black", command=delete_item)
    btn.grid(column=1, row=3, padx=5, pady=5, sticky=W)
    tree.bind("<<TreeviewSelect>>", item_selected)   
