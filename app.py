from flask import Flask, render_template,request,redirect,url_for,flash #importaciones 
import pymysql
app = Flask(__name__)
app.secret_key = '12'

def connect_to_db(): #conexion con la base de datos   
    return pymysql.connect (
        host='localhost',
        user='root',
        password='',
        database='consultorio_medico',
        cursorclass=pymysql.cursors.DictCursor,
        ssl_disabled=True
    )

#ruta pagina de inicio
@app.route("/") 
def inicio():
    return render_template("index.html")

#ruta de politica y privacidad
@app.route("/politica")
def politica():
    return render_template("politica.html")

# ruta pagina de tratamientos 
@app.route("/tratamientos", methods=['GET', 'POST'])  
def tratamientos():
    if request.method == 'POST':
        try:
            with connect_to_db() as conn:
                with conn.cursor() as cur:
                    action = request.form.get('_action')

                    if action == 'update':
                        numero = request.form['numero']
                        paciente = request.form['paciente']
                        fecha_asignado = request.form['fecha_asignado']
                        temporal = request.form['temporal']
                        fecha_inicio = request.form['fecha_inicio']
                        observaciones = request.form['observaciones']
                        descripcion = request.form['descripcion']

                        cur.execute("""
                            UPDATE tratamientos 
                            SET TraPaciente=%s, TraFechaAsignado=%s, Descripcion=%s, TraFechaInicio=%s, TraObservaciones=%s, TraTemporal=%s
                            WHERE TraNumero=%s
                        """, (paciente, fecha_asignado, descripcion, fecha_inicio, observaciones, temporal, numero))
                        flash('Tratamiento actualizado correctamente', 'success')
                    
                    # eliminar
                    elif action == 'delete':
                        numero = request.form['numero']
                        cur.execute("DELETE FROM tratamientos WHERE TraNumero = %s", (numero,))
                        flash('Tratamiento eliminado correctamente', 'success')
                    
                    # crear
                    else:
                        numero = request.form['numero']
                        paciente = request.form['paciente']
                        fecha_asignado = request.form['fecha_asignado']
                        temporal = request.form['temporal']
                        fecha_inicio = request.form['fecha_inicio']
                        observaciones = request.form['observaciones']
                        descripcion = request.form['descripcion']

                        cur.execute("""
                            INSERT INTO tratamientos (TraNumero, TraPaciente, TraFechaAsignado, Descripcion, TraFechaInicio, TraObservaciones, TraTemporal) 
                            VALUES (%s, %s, %s, %s, %s, %s, %s)
                        """, (numero, paciente, fecha_asignado, descripcion, fecha_inicio, observaciones, temporal))
                        flash('Tratamiento agregado correctamente', 'success')

                conn.commit()
        except Exception as e:
            flash(f"Error en la operación: {e}", 'error')

        return redirect(url_for('tratamientos'))
 
    try:
        with connect_to_db() as conn:
            with conn.cursor() as cur:
                tratamiento_a_editar = None
                if request.args.get('action') == 'edit':
                    edit_id = request.args.get('id')
                    if edit_id:
                        cur.execute("SELECT * FROM tratamientos WHERE TraNumero = %s", (edit_id,))
                        tratamiento_a_editar = cur.fetchone()

                cur.execute("SELECT * FROM tratamientos")
                lista_tratamientos = cur.fetchall()

                cur.execute("SELECT * FROM pacientes")
                lista_pacientes = cur.fetchall()
        
        return render_template('tratamientos.html', 
                               tratamientos=lista_tratamientos, 
                               pacientes=lista_pacientes,
                               tratamiento_a_editar=tratamiento_a_editar)
    except Exception as e:
        flash(f"Error al obtener los datos: {e}", 'error')
        return render_template("tratamientos.html", tratamientos=[], pacientes=[], tratamiento_a_editar=None)
# fin de la ruta tratamientos



#ruta citas 
@app.route("/citas", methods=['GET', 'POST'])
def citas():
   
    if request.method == 'POST':
        try:
            with connect_to_db() as conn:
                with conn.cursor() as cur:
                    action = request.form.get('_action')

                 
                    if action == 'update':
                        numero = request.form['numero']
                        fecha = request.form['fecha']
                        hora = request.form['hora']
                        paciente = request.form['paciente']
                        medico = request.form['medico']
                        consultorio = request.form['consultorio']
                        estado = request.form['estado']

                        cur.execute("""
                            UPDATE citas 
                            SET CitFecha=%s, CitHora=%s, CitPaciente=%s, CitMedico=%s, CitConsultorio=%s, CitEstado=%s 
                            WHERE CitNumero=%s
                        """, (fecha, hora, paciente, medico, consultorio, estado, numero))
                        flash('Cita actualizada correctamente', 'success')

                    elif action == 'delete':
                        numero = request.form['numero']
                        cur.execute("DELETE FROM citas WHERE CitNumero = %s", (numero,))
                        flash('Cita eliminada correctamente', 'success')
                    
                    else: 
                        numero = request.form['numero']
                        fecha = request.form['fecha']
                        hora = request.form['hora']
                        paciente = request.form['paciente']
                        medico = request.form['medico']
                        consultorio = request.form['consultorio']
                        estado = request.form['estado']

                        cur.execute("INSERT INTO citas (CitNumero, CitFecha, CitHora, CitPaciente, CitMedico, CitConsultorio, CitEstado) VALUES (%s, %s, %s, %s, %s, %s, %s)", 
                                    (numero, fecha, hora, paciente, medico, consultorio, estado))
                        flash('Cita agendada correctamente', 'success')
                
                conn.commit()
        
        except Exception as e:
            flash(f"Error en la operación: {e}", 'error')
        
        return redirect(url_for('citas'))

    try:
        with connect_to_db() as conn:
            with conn.cursor() as cur:
                cita_a_editar = None
                
                if request.args.get('action') == 'edit':
                    edit_id = request.args.get('id')
                    if edit_id:
                        cur.execute("SELECT * FROM citas WHERE CitNumero = %s", (edit_id,))
                        cita_a_editar = cur.fetchone()

                cur.execute("SELECT * FROM citas")
                lista_citas = cur.fetchall()

                cur.execute("SELECT * FROM pacientes")
                lista_pacientes = cur.fetchall()
                
                cur.execute("SELECT * FROM medicos")
                lista_medicos = cur.fetchall()
                
                cur.execute("SELECT * FROM consultorios")
                lista_consultorios = cur.fetchall()
        
        return render_template('citas.html', 
                               citas=lista_citas, 
                               pacientes=lista_pacientes, 
                               medicos=lista_medicos, 
                               consultorios=lista_consultorios,
                               cita_a_editar=cita_a_editar)
    
    except Exception as e:
        flash(f"Error al obtener datos: {e}", 'error')
        return render_template("citas.html", citas=[], pacientes=[], medicos=[], consultorios=[], cita_a_editar=None)
   #fin de la ruta citas


# ruta medicos 
@app.route("/medicos", methods=['GET', 'POST'])  
def medicos():
    if request.method == 'POST':
        try:
            with connect_to_db() as conn:
                with conn.cursor() as cur:
                    action = request.form.get('_action')

                    if action == 'update':
                        identificacion = request.form['identificacion']
                        nombres = request.form['nombres']
                        apellidos = request.form['apellidos']
                        
                        cur.execute("UPDATE medicos SET MedNombres=%s, MedApellidos=%s WHERE MedIdentificacion=%s", (nombres, apellidos, identificacion))
                        flash('Médico actualizado correctamente', 'success')

                    elif action == 'delete':
                        identificacion = request.form['identificacion']
                        
                        cur.execute("SELECT COUNT(*) as count FROM citas WHERE CitMedico = %s", (identificacion,))
                        if cur.fetchone()['count'] > 0:
                            flash('Error: No se puede eliminar al médico porque tiene citas asignadas.', 'error')
                        else:
                            cur.execute("DELETE FROM medicos WHERE MedIdentificacion = %s", (identificacion,))
                            flash('Médico eliminado correctamente', 'success')
                    
                    else:
                        identificacion = request.form['identificacion']
                        nombres = request.form['nombres']
                        apellidos = request.form['apellidos']

                        cur.execute("INSERT INTO medicos (MedIdentificacion, MedNombres, MedApellidos) VALUES (%s, %s, %s)", (identificacion, nombres, apellidos))
                        flash('Médico agregado correctamente', 'success')
                
                conn.commit()
        
        except Exception as e:
            flash(f"Error en la operación: {e}", 'error')
        
        return redirect(url_for('medicos'))

    try:
        with connect_to_db() as conn:
            with conn.cursor() as cur:
                medico_a_editar = None
                if request.args.get('action') == 'edit':
                    edit_id = request.args.get('id')
                    if edit_id:
                        cur.execute("SELECT * FROM medicos WHERE MedIdentificacion = %s", (edit_id,))
                        medico_a_editar = cur.fetchone()
                
                cur.execute("SELECT * FROM medicos")
                lista_medicos = cur.fetchall()

        return render_template('medicos.html', medicos=lista_medicos, medico_a_editar=medico_a_editar)
    
    except Exception as e:
        flash(f"Error al obtener datos: {e}", 'error')
        return render_template("medicos.html", medicos=[], medico_a_editar=None)
# fin de ruta medicos


#ruta de consultorios 
@app.route("/consultorios", methods=['GET', 'POST'])  
def consultorios():
    if request.method == 'POST': 
        try:
            with connect_to_db() as conn:
                with conn.cursor() as cur:
                    action = request.form.get('_action')

                    if action == 'update':
                        numero = request.form['numero']
                        nombre = request.form['nombre']

                        cur.execute("UPDATE consultorios SET ConNombre=%s WHERE ConNumero=%s", (nombre, numero))
                        flash('Consultorio actualizado correctamente', 'success')
                    
                 
                    elif action == 'delete':
                        numero = request.form['numero']
                  
                        cur.execute("SELECT COUNT(*) as count FROM citas WHERE CitConsultorio = %s", (numero,))
                        if cur.fetchone()['count'] > 0:
                            flash('Error: No se puede eliminar el consultorio porque tiene citas asignadas.', 'error')
                        else:
                            cur.execute("DELETE FROM consultorios WHERE ConNumero = %s", (numero,))
                            flash('Consultorio eliminado correctamente', 'success')
                    
                    else:
                        numero = request.form['numero']
                        nombre = request.form['nombre']
                    
                        cur.execute("INSERT INTO consultorios (ConNumero, ConNombre) VALUES (%s, %s)", (numero, nombre))
                        flash('Consultorio agregado correctamente', 'success')
                 
                conn.commit()

        except Exception as e:
            flash(f"Error en la operación: {e}", 'error') 
       
        return redirect(url_for('consultorios'))  

    try:
        with connect_to_db() as conn:
            with conn.cursor() as cur:
                consultorio_a_editar = None
                if request.args.get('action') == 'edit':
                    edit_id = request.args.get('id')
                    if edit_id:
                        cur.execute("SELECT * FROM consultorios WHERE ConNumero = %s", (edit_id,))
                       
                        consultorio_a_editar = cur.fetchone()
                        
                cur.execute("SELECT * FROM consultorios")
                lista_consultorios = cur.fetchall()

        return render_template('consultorios.html', consultorios=lista_consultorios, consultorio_a_editar=consultorio_a_editar)   

    except Exception as e:
        flash(f"Error al obtener datos: {e}", 'error')
        return render_template("consultorios.html", consultorios=[],consultorio_a_editar=None)
# fin de ruta consultorio



#ruta de pacientes 4 funciones
@app.route("/pacientes", methods=['GET', 'POST'])
def pacientes():
   
    if request.method == 'POST':
        try:
        
            with connect_to_db() as conn:
                with conn.cursor() as cur:
                    action = request.form.get('_action')

                    if action == 'update':
                        identificacion = request.form['identificacion']
                        nombres = request.form['nombre']
                        apellidos = request.form['apellidos']
                        fecha_nacimiento = request.form['fecha_nacimiento']
                        sexo = request.form['sexo']
                        
                        cur.execute("""
                            UPDATE pacientes 
                            SET PacNombres=%s, PacApellidos=%s, PacFechaNacimiento=%s, PacSexo=%s 
                            WHERE PacIdentificacion=%s
                        """, (nombres, apellidos, fecha_nacimiento, sexo, identificacion))
                        flash('Paciente actualizado correctamente', 'success')

                    elif action == 'delete':
                        identificacion = request.form['identificacion']
                        cur.execute("DELETE FROM pacientes WHERE PacIdentificacion = %s", (identificacion,))
                        flash('Paciente eliminado correctamente', 'success')

                    else: 
                        identificacion = request.form['identificacion']
                        nombres = request.form['nombre']
                        apellidos = request.form['apellidos']
                        fecha_nacimiento = request.form['fecha_nacimiento']
                        sexo = request.form['sexo']

                        cur.execute("INSERT INTO pacientes (PacIdentificacion, PacNombres, PacApellidos, PacFechaNacimiento, PacSexo) VALUES (%s, %s, %s, %s, %s)", 
                                    (identificacion, nombres, apellidos, fecha_nacimiento, sexo))
                        flash('Paciente agregado correctamente', 'success')

                conn.commit()

        except Exception as e:
            flash(f"Error en la operación: {e}", 'error')
        
        return redirect(url_for('pacientes'))

    try:
   
        with connect_to_db() as conn:
            with conn.cursor() as cur:
                paciente_a_editar = None
                if request.args.get('action') == 'edit':
                    edit_id = request.args.get('id')
                    if edit_id:
                        cur.execute("SELECT * FROM pacientes WHERE PacIdentificacion = %s", (edit_id,))
                        paciente_a_editar = cur.fetchone()

                cur.execute("SELECT * FROM pacientes")
                lista_pacientes = cur.fetchall()
       
        return render_template('pacientes.html', pacientes=lista_pacientes, paciente_a_editar=paciente_a_editar)
        
    except Exception as e:
        flash(f"Error al obtener datos: {e}", 'error')
        return render_template("pacientes.html", pacientes=[], paciente_a_editar=None)
# fin de pacientes


if __name__ == '__main__':
    app.run(debug=True, port=5001)