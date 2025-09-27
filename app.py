# -*- coding: utf-8 -*-
"""
Created on Fri Sep  5 13:29:06 2025

@author: USUARIO
"""
                        #importamos la libreria para realizar la aplicacion
from flask import Flask,render_template,url_for,redirect,request #url for para aplicar estilos css


#1. Declaramos una aplicacion de flask de inicializacion
#2. Declaramos las clases 
# 3. Declaramos la instancia
#4. Declaramos las fuciones
#5. Al final se pone a correr la aplicacion 
app=Flask(__name__)

class Task:
    def __init__(self,description,dueDate):
        self.description=description
        self.dueDate=dueDate
    #vamos a hacer el overite de description
    def __str__(self):
        return self.description+' '+self.dueDate #este overrite es para poder imprimir dentro de la clase si que salga cod raro
    
#2. Hacer la clase usuario
class User:
    def __init__(self,name):
        self.name=name
        self.currentTask='' #currentTask es tarea actual y esta se encuentra vacia
        self.taskList=[] #lista de tareas es una lista vacia
    #metodos de la clase usuario
    def addTask(self,newTask):
        #revisar si el usuario ya tiene una tarea actual
        if self.currentTask=='':
            self.currentTask=newTask
        else:
            self.taskList.append(newTask)
        
    def endTask(self):
        #implementar el metodo endTask de la clase user
        #De esta forma si puedo realizar el codigo a pesar de que la lista este vacia
        if len(self.taskList)>0:
            self.currentTask=self.taskList.pop(0)
        else:
           self.currentTask=''
    
    def printTask(self):
        print('tarea Actual',self.currentTask)
        print('Lista tareas: ')
        for task in self.taskList:
            print(task)

#instancio la clase de la aplicacion    
user=User('JAROL')           
   
#voy a realizar el decorador aqui le paso la ruta 
#En la ruta del index quiero que me retorne lo que hago de html para ello debo fuera de flsk llamar a render template
@app.route('/')  #esta es la ruta inicial vacia  
#Voy a generar las rutas de acceso a la pagina
def index():
    #por ahora imprimo en consola para comprobar funcionalidad
    user.printTask()
    print(user.name)                   #de esta forma facil puedo visualizar la informacion de tareas asi le decimos traiga la informacion del index
                                        #pero primero traiga un user y un current task ya diseñado en las funciones de la clase para poder mostrar la infomacion
    return render_template('index.html',user=user,currentTask=user.currentTask) #estoy llamando a render template para hacer el desarrollo en html 

#vamos agregar la ruta de agregar una tarea 
@app.route('/add-task',methods=['GET','POST'])
def addTask():
    if request.method=='GET':
        return render_template('task.html')
    elif request.method=='POST':
        print(request.form)
        #el request.form es un diccionario de esta manera se puede acceder a la propiedad que esta adentro y se le pasa a description
        #el nombre quese pone description es exactamente el mismo que se pone en el main del input task.html
        description=request.form['description']
        date=request.form['date']
        #crear la nueva tarea la llamamos newTask e instanciamos la clase Task con la decripcion y la fecha
        newTask=Task(description,date)
        #implementar el metodo addTask de la clase user con user ta instanciado agregamos addTask
        user.addTask(newTask)
        return redirect('/')

#quiero hacer la funcionalidad de finalizar tarea comienzo generando la ruta para hacerlo lo que quiero es traer la funcion
#y puedo probar imprimiendo en la ruta end-task pero lo que quiero es redirigir toda la funcionalidad al index
#tambien debo poner los metodos get y post para que se redirija la peticion o la entrega de informacion que se quiere
#todo se esta redirigiendo al index html boton finalizar tarea
@app.route('/end-task',methods=['GET','POST'])
def endTask():
    user.endTask()
    print('hola, estas eliminando una tarea')
    #return 'Pagina de eliminar tarea'
    return redirect('/')

@app.route('/ruta2')
def ruta2(): 
    return 'Hola soy la ruta 2'

@app.route('/usuario')
def usuario(): 
    return 'Hola soy el usuario'


           
#De esta manera por dentro estamos ejecutando lo que seria el while True y corre   
#Si cuando ejecute el programa pe aparece que esta corriendo es porque ya puedo empezar a desarrollar mi aplicacion
#ya me esta montando mi servidor en python          
if __name__=='__main__':
    app.run(debug=True) #el debug=True es bueno ponerlo pára que me mustre errores etc