from flask import Flask, render_template, request, redirect, url_for
import pymysql 
import pymysql.cursors


app = Flask(__name__)

def connect_to_db(): 

    

     return pymysql.connect(
        host='127.0.0.1', 
        user='root',
        password='',
        database='golden_nigh',
        port=3307,
       cursorclass=pymysql.cursors.DictCursor

    ) 




@app.route("/")
def lily():
    return render_template("index.html")




@app.route("/admi")
def administrador():
    return render_template("admi.html")

@app.route("/login", methods=["GET", "POST"])
def procesar_login():
    
        username = request.form.get("uname")
        password = request.form.get("psw")
        # Add your authentication logic here
        if username == "lilyromero" and password == "1234":  # Example credentials
            return redirect(url_for('clientes'))  # Redirect to the clients page after successful login
        else:
            return "credenciales inválidas"
            
        
@app.route("/clientes")
def clientes():
    conn = connect_to_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM clientes")
    datos = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("clientes.html" , clientes=datos)


@app.route("/ingresar")
def ingresar():
    return render_template("ingresar.html")

@app.route("/registro")
def registrar():
    return render_template("registro.html")

@app.route('/agregar',methods=["GET","POST"]) 

def ingreso(): 

    if request.method=="POST": 

        nombre_completo=request.form["nombre_completo"] 
        correo=request.form["correo"] 
        contraseña=request.form["contraseña"] 

         

        try: 

            conn = connect_to_db() 

            cur = conn.cursor()  

            cur.execute(
                "INSERT INTO clientes (nombre_completo, correo, contraseña) VALUES (%s, %s,%s )", 

                        (nombre_completo, correo, contraseña)
                        ) 

            conn.commit() 

            cur.close() 

            conn.close() 
            

            return redirect(url_for('registrar')) 
        except Exception: 
            return redirect(url_for('registrar'))
        return render_template("registro.html") 

 

       


           
           
    








if __name__ == "__main__":
    app.run(debug=True)