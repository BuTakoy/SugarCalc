from report import read_meal
import datetime
from datetime import timedelta
from meallist import createDB, save_record_meal
import sqlite3
from tkinter import *
from tkinter import ttk
import re

def adapt_datetime(val):
        return val.isoformat(" ")
sqlite3.register_adapter(datetime.datetime, adapt_datetime)    
def bguk_norm():        
    BSum=0
    GSum=0
    USum=0
    KSum=0

    MinDate=datetime.datetime.strptime(str(datetime.date.today()), '%Y-%m-%d')
    #MaxDate=datetime.datetime.now()+timedelta(days=1, hours=0)
    with connection:
        cursor.execute('SELECT * FROM Meal WHERE Date >= ?', (MinDate,))
        res=cursor.fetchall()
    
    for row in res:
        BSum+=float(row[10])
        GSum+=float(row[11])
        USum+=float(row[12])
        KSum+=float(row[13])
    kNorm=(10*float(txtWeightPerson.get())+6.25*float(txtHeightPerson.get())-float(txtAgePerson.get())+5)*float(txtActivPerson.get())
    kNorm=(88.362+(13.397*float(txtWeightPerson.get())+4.799*float(txtHeightPerson.get())-5.677*float(txtAgePerson.get())))*float(txtActivPerson.get())
    bNorm=kNorm*0.35/4
    gNorm=kNorm*0.2/9
    uNorm=kNorm*0.45/4
    lblBSumDay['text']=str(round(BSum, 2))+' / '+ str(round(bNorm))
    lblBNeed['text']=str(round(bNorm-BSum, 2))
    lblGSumDay['text']=str(round(GSum, 2))+' / '+ str(round(gNorm))
    lblGNeed['text']=str(round(gNorm-GSum, 2))    
    lblUSumDay['text']=str(round(USum, 2))+' / '+ str(round(uNorm))
    lblUNeed['text']=str(round(uNorm-USum, 2))
    lblKSumDay['text']=str(round(KSum, 2))+' / '+ str(round(kNorm))
    lblKNeed['text']=str(round(kNorm-KSum, 2)) 

def sqlite_lower(value):
    return value.lower()

connection = sqlite3.connect('mydb.db')
connection.create_function("LOWER", 1, sqlite_lower)
cursor = connection.cursor()

OutTextForMeal=''
prod_dict=[]
listItems=[]
listProd=[]
createDB()    
    
def insert():
    with connection:
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("FCHI",))        
        FCHI=cursor.fetchone()
        txtFCHI.insert(0, FCHI)
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("Koef",))
        Koef=cursor.fetchone()
        txtKoef.insert(0, Koef)
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("GluTarget",))
        GluTarget=cursor.fetchone()
        txtGluTarget.insert(0, GluTarget)
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("Weight",))        
        Weight=cursor.fetchone()
        txtWeightPerson.insert(0, Weight)
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("Age",))
        Age=cursor.fetchone()
        txtAgePerson.insert(0, Age)
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("Height",))
        Height=cursor.fetchone()
        txtHeightPerson.insert(0, Height)
        cursor.execute('SELECT ValueF FROM Parameters WHERE Name = ?',("Activ",))
        Activ=cursor.fetchone()
        txtActivPerson.insert(0, Activ) 
  
def update_parameters():
    FCHI=txtFCHI.get()
    Koef=txtKoef.get()
    GluTarget=txtGluTarget.get()
    Weight=txtWeightPerson.get()
    Age=txtAgePerson.get()
    Height=txtHeightPerson.get()
    Activ=txtActivPerson.get()   
    with connection:
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (FCHI, 1))
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (Koef, 2))
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (GluTarget, 3))
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (Weight, 4))
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (Age, 5))
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (Height, 6))
        cursor.execute('UPDATE Parameters SET ValueF = ? WHERE id = ?', (Activ, 7))
        
           
def calc_insulin_doze():
        try:
                if float(txtGluNow.get()) < float(txtGluTarget.get()):
                        return float(lblTotalSumU.cget('text'))*float(txtKoef.get())/10
                else:
                        return (float(txtGluNow.get())-float(txtGluTarget.get()))/float(txtFCHI.get())+float(lblTotalSumU.cget('text'))*float(txtKoef.get())/10
        except ValueError: lblError['text']='Ошибка вычисления, проверьте корректность введенных данных'  

def delete_from_tree():
    global selected
    tree1.delete(tree1.selection())    
     
def combo_selected(event):
    #listProd=selection.split()       
    tree1.insert("", END, value=comboProdname.get())

#TODO сделать корректную проверку на валидность
def is_valid(newval):
    return re.sub(r',', r'.', newval, count=0)
#re.match(r'\d{,3}\.\d{,3}', newval) is not None

def bguk_calc(Weight, bguk):
    try:     
        return float(Weight)*float(bguk)/100
    except ValueError: lblError['text']='Ошибка вычисления, проверьте корректность введенных данных БЖУК'
    except IndexError: lblError['text']='Что-то пошло не так'
    
#функция по нажатию кнопки Посчитать    
def update():
    #Добавить строки от
    txtDate.delete(0, END)
    txtDoze.delete(0, END)
    #Добавить строки до
    lblError['text']=''
    lblSumB0['text']='0'
    lblSumB1['text']='0'
    lblSumB2['text']='0'
    lblSumB3['text']='0'
    lblSumB4['text']='0'
    lblSumB5['text']='0'
    lblSumG0['text']='0'
    lblSumG1['text']='0'
    lblSumG2['text']='0'
    lblSumG3['text']='0'
    lblSumG4['text']='0'
    lblSumG5['text']='0'
    lblSumU0['text']='0'
    lblSumU1['text']='0'
    lblSumU2['text']='0'
    lblSumU3['text']='0'
    lblSumU4['text']='0'
    lblSumU5['text']='0'
    lblSumK0['text']='0'
    lblSumK1['text']='0'
    lblSumK2['text']='0'
    lblSumK3['text']='0'
    lblSumK4['text']='0'
    lblSumK5['text']='0'    
    global prod_dict
    prod_dict=[]
    global OutTextForMeal
    OutTextForMeal=''
    i=0
    for k in tree1.get_children(""):
        i+=1
        print(tree1.item(k))
        product_dict = {
            'id': tree1.set(k, 0),
            'product': tree1.set(k, 1),
            'belki': tree1.set(k, 2),
            'giry': tree1.set(k, 3),
            'uglevody': tree1.set(k, 4),
            'kkall': tree1.set(k, 5)
            }
        prod_dict.append(product_dict)
        OutTextForMeal+=str(product_dict["id"])+' '+str(product_dict["product"])+' (Вес '+str(i)+'), '

    if len(prod_dict)!=0:
        lblSumB0['text']= round(bguk_calc(txtWeight0.get(), prod_dict[0]['belki']), 2)
        lblSumG0['text']= round(bguk_calc(txtWeight0.get(), prod_dict[0]['giry']), 2)
        lblSumU0['text']= round(bguk_calc(txtWeight0.get(), prod_dict[0]['uglevody']), 2)
        lblSumK0['text']= round(bguk_calc(txtWeight0.get(), prod_dict[0]['kkall']), 2)
    if len(prod_dict)>=2:
        lblSumB1['text']= round(bguk_calc(txtWeight1.get(), prod_dict[1]['belki']), 2)
        lblSumG1['text']= round(bguk_calc(txtWeight1.get(), prod_dict[1]['giry']), 2)
        lblSumU1['text']= round(bguk_calc(txtWeight1.get(), prod_dict[1]['uglevody']), 2)
        lblSumK1['text']= round(bguk_calc(txtWeight1.get(), prod_dict[1]['kkall']), 2)
    if len(prod_dict)>=3:
        lblSumB2['text']= round(bguk_calc(txtWeight2.get(), prod_dict[2]['belki']), 2)
        lblSumG2['text']= round(bguk_calc(txtWeight2.get(), prod_dict[2]['giry']), 2)
        lblSumU2['text']= round(bguk_calc(txtWeight2.get(), prod_dict[2]['uglevody']), 2)
        lblSumK2['text']= round(bguk_calc(txtWeight2.get(), prod_dict[2]['kkall']), 2)
    if len(prod_dict)>=4:
        lblSumB3['text']= round(bguk_calc(txtWeight3.get(), prod_dict[3]['belki']), 2)
        lblSumG3['text']= round(bguk_calc(txtWeight3.get(), prod_dict[3]['giry']), 2)
        lblSumU3['text']= round(bguk_calc(txtWeight3.get(), prod_dict[3]['uglevody']), 2)
        lblSumK3['text']= round(bguk_calc(txtWeight3.get(), prod_dict[3]['kkall']), 2)
    if len(prod_dict)>=5:
        lblSumB4['text']= round(bguk_calc(txtWeight4.get(), prod_dict[4]['belki']), 2)
        lblSumG4['text']= round(bguk_calc(txtWeight4.get(), prod_dict[4]['giry']), 2)
        lblSumU4['text']= round(bguk_calc(txtWeight4.get(), prod_dict[4]['uglevody']), 2)
        lblSumK4['text']= round(bguk_calc(txtWeight4.get(), prod_dict[4]['kkall']), 2)
    if len(prod_dict)>=6:
        lblSumB5['text']= round(bguk_calc(txtWeight5.get(), prod_dict[5]['belki']), 2)
        lblSumG5['text']= round(bguk_calc(txtWeight5.get(), prod_dict[5]['giry']), 2)
        lblSumU5['text']= round(bguk_calc(txtWeight5.get(), prod_dict[5]['uglevody']), 2)
        lblSumK5['text']= round(bguk_calc(txtWeight5.get(), prod_dict[5]['kkall']), 2)
    lblTotalSumB['text']=round(float(lblSumB0.cget('text'))+float(lblSumB1.cget('text'))+float(lblSumB2.cget('text'))+float(lblSumB3.cget('text'))+float(lblSumB4.cget('text'))+float(lblSumB5.cget('text')),2)
    lblTotalSumG['text']=round(float(lblSumG0.cget('text'))+float(lblSumG1.cget('text'))+float(lblSumG2.cget('text'))+float(lblSumG3.cget('text'))+float(lblSumG4.cget('text'))+float(lblSumG5.cget('text')),2)
    lblTotalSumU['text']=round(float(lblSumU0.cget('text'))+float(lblSumU1.cget('text'))+float(lblSumU2.cget('text'))+float(lblSumU3.cget('text'))+float(lblSumU4.cget('text'))+float(lblSumU5.cget('text')),2)   
    lblTotalSumK['text']=round(float(lblSumK0.cget('text'))+float(lblSumK1.cget('text'))+float(lblSumK2.cget('text'))+float(lblSumK3.cget('text'))+float(lblSumK4.cget('text'))+float(lblSumK5.cget('text')),2)
    txtDoze.insert(0, round(calc_insulin_doze(), 3))
    lblHom['text']=round((calc_insulin_doze()*0.150), 3)
    txtDate.insert(0, datetime.datetime.now())
    click_save()
    bguk_norm()

def click_save():    
    save_record_meal(txtDate.get(), OutTextForMeal, txtWeight0.get(), txtWeight1.get(), txtWeight2.get(), txtWeight3.get(), txtWeight4.get(), txtWeight5.get(), txtGluNow.get(), lblTotalSumB.cget('text'), lblTotalSumG.cget('text'), lblTotalSumU.cget('text'), lblTotalSumK.cget('text'), txtFCHI.get(), txtKoef.get(), txtGluTarget.get(), txtDoze.get(), txtPause.get())

#Окно редактирования базы данных---------------------------------------------------------
def window_db_edit_open():    
    def click_update():
        update_product(txtId.get(), txtProductname1.get(), txtBelki.get(), txtGiry.get(), txtUglevody.get(), txtKkal.get())
    def click_add():
        add_product(txtProductname1.get(), txtBelki.get(), txtGiry.get(), txtUglevody.get(), txtKkal.get())
    def click_del():
        print(txtId.get())
        delete_product(txtId.get())
    def clickFill():
        scroll_get_value(txtProductname1, comboProdname1)
    def combo_selected(event):
        txtId.delete(0,END)
        txtProductname1.delete(0,END)
        txtBelki.delete(0,END)
        txtGiry.delete(0,END)
        txtUglevody.delete(0,END)
        txtKkal.delete(0,END) 
        selection = comboProdname1.get()
        listProd=selection.split()
        txtId.insert(0,listProd[0])
        with connection:
            cursor.execute('SELECT Prodname, Belki, Giry, Uglevody, Kkall FROM Products WHERE id = ?',(txtId.get(),))
            res=cursor.fetchone()
            txtProductname1.insert(0, res[0])        
            txtBelki.insert(0, res[1])
            txtGiry.insert(0, res[2])
            txtUglevody.insert(0, res[3])
            txtKkal.insert(0, res[4])
            
    modal = Tk()
    modal.title("Редактирование каталога")
    modal.geometry('900x250')
    lbl=Label(modal, text="ID")
    lbl.grid(column=0, row=0)
    lbl=Label(modal, text="Наименование")
    lbl.grid(column=1, row=0)
    lb2=Label(modal, text="Белки")
    lb2.grid(column=2, row=0)
    lb3=Label(modal, text="Жиры")
    lb3.grid(column=3, row=0)
    lb4=Label(modal, text="Углеводы")
    lb4.grid(column=4, row=0)
    lb5=Label(modal, text="ККалл.")
    lb5.grid(column=5, row=0)
    txtId = Entry(modal, width=10)
    txtId.grid(column=0, row=1)
    txtProductname1 = Entry(modal, width=40)
    txtProductname1.grid(column=1, row=1)
    txtBelki = Entry(modal, width=10)
    txtBelki.grid(column=2, row=1)
    txtGiry = Entry(modal, width=10)
    txtGiry.grid(column=3, row=1)
    txtUglevody = Entry(modal, width=10)
    txtUglevody.grid(column=4, row=1)
    txtKkal = Entry(modal, width=10)
    txtKkal.grid(column=5, row=1)
    btn = Button(modal, text="Добавить", bg="white", fg="black", command=click_add)
    btn.grid(column=7, row=1)
    btn = Button(modal, text="Удалить", bg="white", fg="black", command=click_del)
    btn.grid(column=7, row=2)
    btn = Button(modal, text="Обновить", bg="white", fg="black", command=click_update)
    btn.grid(column=7, row=3)
    btn = Button(modal, text="Заполнить", bg="white", fg="black", command=clickFill)
    btn.grid(column=0, row=3)
    btn = Button(modal, text="Создать базу данных", bg="white", fg="black", command=createDB)
    btn.grid(column=7, row=6)
    comboProdname1=ttk.Combobox(modal, values=listItems, width=30)
    comboProdname1.grid(column=0, row=2, padx=5, pady=5)
    comboProdname1.bind("<<ComboboxSelected>>", combo_selected)
    #comboProdname1.bind("<<FocusIn>>", scroll_get_value)
#-------------------------------------------------------------------------------------------
    
# создаем интерфейс

main= Tk()
style = ttk.Style()
style.configure("mystyle.Treeview", highlightthickness=0, bd=0, font=('Calibri', 12))
style.configure("mystyle.Treeview.Heading", highlightthickness=0, bd=0, font=('Calibri', 12))
main.geometry('1000x400')
main.title("Журнал диабетика")
check=(main.register(is_valid), "%P")
notebook = ttk.Notebook()
frame1= ttk.Frame(notebook)
frame1.grid(column=0, row=0)
notebook.add(frame1, text="Отчёт")

selected=''
def item_selected(event):
    global selected
    selected=0
    for selected_item in tree1.selection():
        item=tree1.item(selected_item)
        selected=item["values"]
        
def clickFillButton():
    scroll_get_value(txtProductname, comboProdname)
    
columns = ("id", "prod", "b", "g", "u", "k") 
tree1=ttk.Treeview(main, columns=columns, show="headings", height=7, style="mystyle.Treeview")
tree1.grid(column=0, row=3, rowspan=7, ipady=5, padx=5, sticky=S)   
tree1.heading("id", text="id")
tree1.heading("prod", text="Продукты")
tree1.heading("b", text="Белки")
tree1.heading("g", text="Жиры")
tree1.heading("u", text="Углеводы")
tree1.heading("k", text="Ккалл.")
tree1.column("#1", stretch=NO, width=30)
tree1.column("#2", stretch=NO, width=200)#Продукты
tree1.column("#3", stretch=NO, width=50)#Белки
tree1.column("#4", stretch=NO, width=50)#Жиры
tree1.column("#5", stretch=NO, width=65)#Углеводы
tree1.column("#6", stretch=NO, width=50)#Ккалл.
tree1.bind("<<TreeviewSelect>>", item_selected)
lblBSumDay=Label(main, text="Б Норма")
lblBSumDay.grid(column=1, row=1)
lblBNeed=Label(main, text="Б осталось", fg='magenta')
lblBNeed.grid(column=1, row=2)
lblGSumDay=Label(main, text="Ж Норма")
lblGSumDay.grid(column=2, row=1)
lblGNeed=Label(main, text="Ж осталось", fg='magenta')
lblGNeed.grid(column=2, row=2)
lblUSumDay=Label(main, text="У Норма")
lblUSumDay.grid(column=3, row=1)
lblUNeed=Label(main, text="У осталось", fg='magenta')
lblUNeed.grid(column=3, row=2)
lblKSumDay=Label(main, text="К Норма")
lblKSumDay.grid(column=4, row=1)
lblKNeed=Label(main, text="У осталось", fg='magenta')
lblKNeed.grid(column=4, row=2)
lb2=Label(main, text="Белки")
lb2.grid(column=1, row=3, sticky=N)
lb3=Label(main, text="Жиры")
lb3.grid(column=2, row=3, sticky=N)
lb4=Label(main, text="Углеводы")
lb4.grid(column=3, row=3, sticky=N)
lb5=Label(main, text="ККалл.")
lb5.grid(column=4, row=3, sticky=N)
lblError=Label(main, text="")
lblError.grid(column=0, row=13)
btn = Button(main, text="Посчитать", bg="white", fg="black", command=update)
btn.grid(column=5, row=13, padx=5, pady=5)
btn = Button(main, text="Записать", bg="white", fg="black", command=click_save)
btn.grid(column=6, row=13, padx=5, pady=5)
btn = Button(main, text="История", bg="white", fg="black", command=read_meal)
btn.grid(column=7, row=13, padx=5, pady=5)
txtProductname = Entry(main, width=10)
txtProductname.grid(column=0, row=1, sticky=E, padx=5, pady=5)
comboProdname=ttk.Combobox(main, values=prod_dict, width=50)
comboProdname.grid(column=0, row=1, padx=5, pady=5, sticky=W)
comboProdname.bind("<<ComboboxSelected>>", combo_selected)
btn = Button(main, text="Заполнить", bg="white", fg="black", command=clickFillButton)
btn.grid(column=0, row=0, sticky=E, padx=5, pady=5)
lb5=Label(main, text="Вес")
lb5.grid(column=5, row=3)
txtWeight0 = Entry(main, width=10, validate="key", validatecommand=check, background='light green')
txtWeight0.grid(column=5, row=4)
txtWeight1 = Entry(main, width=10, background='light green')
txtWeight1.grid(column=5, row=5)
txtWeight2 = Entry(main, width=10, background='light green')
txtWeight2.grid(column=5, row=6)
txtWeight3 = Entry(main, width=10, background='light green')
txtWeight3.grid(column=5, row=7)
txtWeight4 = Entry(main, width=10, background='light green')
txtWeight4.grid(column=5, row=8)
txtWeight5 = Entry(main, width=10, background='light green')
txtWeight5.grid(column=5, row=9)
lblWeightPerson=Label(main, text="Вес:")
lblWeightPerson.grid(column=6, row=1, padx=5, sticky=W)
lblAgePerson=Label(main, text="Возраст:")
lblAgePerson.grid(column=6, row=2, padx=5, sticky=W)
lblHeightPerson=Label(main, text="Рост:")
lblHeightPerson.grid(column=6, row=3, padx=5, sticky=W)
lblActivPerson=Label(main, text="Активность:")
lblActivPerson.grid(column=6, row=4, padx=5, sticky=W)
lblFCHI=Label(main, text="ФЧИ")
lblFCHI.grid(column=6, row=5, padx=5, sticky=W)
lblKoef=Label(main, text="Коэф.")
lblKoef.grid(column=6, row=6, padx=5, sticky=W)
GluTarget=Label(main, text="Цель")
GluTarget.grid(column=6, row=7, padx=5, sticky=W)
lblGluNow=Label(main, text="Замер")
lblGluNow.grid(column=6, row=8, padx=5, sticky=W)
lblPause=Label(main, text="Пауза")
lblPause.grid(column=6, row=9, padx=5, sticky=W)
lblDate=Label(main, text="Дата")
lblDate.grid(column=6, row=10, padx=5, sticky=W)
txtWeightPerson = Entry(main, width=10)
txtWeightPerson.grid(column=7, row=1)
txtAgePerson = Entry(main, width=10)
txtAgePerson.grid(column=7, row=2)
txtHeightPerson = Entry(main, width=10)
txtHeightPerson.grid(column=7, row=3)
txtActivPerson = Entry(main, width=10)
txtActivPerson.grid(column=7, row=4)
txtFCHI = Entry(main, width=10)
txtFCHI.grid(column=7, row=5)
txtKoef = Entry(main, width=10)
txtKoef.grid(column=7, row=6)
txtGluTarget = Entry(main, width=10)
txtGluTarget.grid(column=7, row=7)
txtGluNow = Entry(main, width=10, background='light green')
txtGluNow.grid(column=7, row=8)
txtGluNow.insert(0, 5)
txtPause = Entry(main, width=10)
txtPause.grid(column=7, row=9)
txtDate = Entry(main, width=10)
txtDate.grid(column=7, row=10)
btnUpdate = Button(main, text="Изменить", bg="white", fg="black", command=update_parameters)
btnUpdate.grid(column=7, row=0, padx=5, pady=5)
lblSumB0=Label(main, text="0")
lblSumB0.grid(column=1, row=4, sticky=N)
lblSumG0=Label(main, text="0")
lblSumG0.grid(column=2, row=4, sticky=N)
lblSumU0=Label(main, text="0")
lblSumU0.grid(column=3, row=4, sticky=N)
lblSumK0=Label(main, text="0")
lblSumK0.grid(column=4, row=4, sticky=N)
lblSumB1=Label(main, text="0")
lblSumB1.grid(column=1, row=5, sticky=N)
lblSumG1=Label(main, text="0")
lblSumG1.grid(column=2, row=5, sticky=N)
lblSumU1=Label(main, text="0")
lblSumU1.grid(column=3, row=5, sticky=N)
lblSumK1=Label(main, text="0")
lblSumK1.grid(column=4, row=5, sticky=N)
lblSumB2=Label(main, text="0")
lblSumB2.grid(column=1, row=6, sticky=N)
lblSumG2=Label(main, text="0")
lblSumG2.grid(column=2, row=6, sticky=N)
lblSumU2=Label(main, text="0")
lblSumU2.grid(column=3, row=6, sticky=N)
lblSumK2=Label(main, text="0")
lblSumK2.grid(column=4, row=6, sticky=N)
lblSumB3=Label(main, text="0")
lblSumB3.grid(column=1, row=7, sticky=N)
lblSumG3=Label(main, text="0")
lblSumG3.grid(column=2, row=7, sticky=N)
lblSumU3=Label(main, text="0")
lblSumU3.grid(column=3, row=7, sticky=N)
lblSumK3=Label(main, text="0")
lblSumK3.grid(column=4, row=7, sticky=N)
lblSumB4=Label(main, text="0")
lblSumB4.grid(column=1, row=8, sticky=N)
lblSumG4=Label(main, text="0")
lblSumG4.grid(column=2, row=8, sticky=N)
lblSumU4=Label(main, text="0")
lblSumU4.grid(column=3, row=8, sticky=N)
lblSumK4=Label(main, text="0")
lblSumK4.grid(column=4, row=8, sticky=N)
lblSumB5=Label(main, text="0")
lblSumB5.grid(column=1, row=9, sticky=N)
lblSumG5=Label(main, text="0")
lblSumG5.grid(column=2, row=9, sticky=N)
lblSumU5=Label(main, text="0")
lblSumU5.grid(column=3, row=9, sticky=N)
lblSumK5=Label(main, text="0")
lblSumK5.grid(column=4, row=9, sticky=N)
lblTotalSumB=Label(main, text="--")
lblTotalSumB.grid(column=1, row=10)
lblTotalSumG=Label(main, text="--")
lblTotalSumG.grid(column=2, row=10)
lblTotalSumU=Label(main, text="--")
lblTotalSumU.grid(column=3, row=10)
lblTotalSumK=Label(main, text="--")
lblTotalSumK.grid(column=4, row=10)
txtDoze=Entry(main, width=10)
txtDoze.grid(column=5, row=11)
lblDozeText=Label(main, text="mmol. Нужно ввести.")
lblDozeText.grid(column=6, row=11, columnspan=2, sticky=W)
lblHom=Label(main, text="--")
lblHom.grid(column=5, row=12, padx=5, sticky=W)
lblHomText=Label(main, text="mm. Для шприца Хомченко.")
lblHomText.grid(column=6, row=12, columnspan=2, sticky=W)

def clickCatalog():
    window_db_edit_open()    
   
btn = Button(main, text="Удалить", bg="white", fg="black", command=delete_from_tree)
btn.grid(column=0, row=0, sticky=W, padx=5, pady=5)
btn = Button(main, text="Каталог", bg="white", fg="black", command=window_db_edit_open)
btn.grid(column=0, row=10, sticky=W, padx=5, pady=5)

def scroll_get_value(inputText, outputList):
    with connection:
        cursor.execute('SELECT * FROM Products WHERE LOWER(Prodname) LIKE ?', ('%'+str(inputText.get().lower())+'%',))
        results = cursor.fetchall()
    listItems=[]
    for row in results:
        listItems.append(row)
        #заполнение Combobox
    outputList['values']=listItems      
        
def add_product(newProduct, newBelki, newGiri, newUglevody, newKkal):
    with connection:
        cursor.execute('INSERT INTO Products (Prodname, Belki, Giry, Uglevody, Kkall) VALUES (?, ?, ?, ?, ?)', (newProduct, newBelki, newGiri, newUglevody, newKkal))

def delete_product(Product_id):    
    with connection:
        cursor.execute('DELETE FROM Products WHERE id = ?', (Product_id,))

def update_product(newId, newProduct, newBelki, newGiri, newUglevody, newKkal):
    with connection:
        cursor.execute('UPDATE Products SET Prodname = ? WHERE id = ?', (newProduct, newId))
        cursor.execute('UPDATE Products SET Belki = ? WHERE id = ?', (newBelki, newId))
        cursor.execute('UPDATE Products SET Giry = ? WHERE id = ?', (newGiri, newId))
        cursor.execute('UPDATE Products SET Uglevody = ? WHERE id = ?', (newUglevody, newId))
        cursor.execute('UPDATE Products SET Kkall = ? WHERE id = ?', (newKkal, newId))    

insert()
bguk_norm()
main.mainloop()
connection.commit() 
connection.close() 
