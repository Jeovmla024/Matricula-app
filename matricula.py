import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Sistema de Matrícula 2026",
    layout="wide"
)

#Estilos
st.markdown("""
    <style>
    /* Estilos generales */
    .main {
        padding: 2rem;
    }
    
    /* Encabezados personalizados */
    h1 {
        color: #1E3A8A;
        border-bottom: 2px solid #E5E7EB;
        padding-bottom: 10px;
        margin-bottom: 30px !important;
    }
    
    h2 {
        color: #374151;
        margin-top: 30px !important;
        font-size: 1.5rem !important;
    }
    
    h3 {
        color: #4B5563;
    }
    
    /* Mejoras para inputs */
    .stTextInput, .stSelectbox {
        margin-bottom: 15px;
    }
    
    /* Tarjetas para información */
    .info-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .success-card {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Botones personalizados */
    .stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    
    /* Dataframe mejorado */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    
    /* Divider mejorado */
    .stDivider {
        margin: 30px 0;
        border-color: #E5E7EB;
    }
    
    /* Badge para clases */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
        margin-right: 8px;
        margin-bottom: 8px;
    }
    
    .badge-primary {
        background-color: #3B82F6;
        color: white;
    }
    
    .badge-success {
        background-color: #10B981;
        color: white;
    }
    
    /* Animaciones sutiles */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease-out;
    }
    
    /* Footer mejorado */
    .footer {
        margin-top: 50px;
        padding-top: 20px;
        border-top: 1px solid #E5E7EB;
        text-align: center;
        color: #6B7280;
        font-size: 0.9em;
    }
    </style>
""", unsafe_allow_html=True)


if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Código", "Asignatura", "Hora I.", "Hora F.", "Aula", "Docente", "Hora Registro"]
    )

if "matriculadas" not in st.session_state:
    st.session_state.matriculadas = []


Asignaturas = {
    "1SNT": {
        "nombre": "Programacion 1",
        "hora_inicio": "7:20",
        "hora_fin": "8:10",
        "aula": 12,
        "docente": "Victor Luis Marquez Orellana"
    },
    "NS4T": {
        "nombre": "Base de datos 1",
        "hora_inicio": "17:40",
        "hora_fin": "18:30",
        "aula": 56,
        "docente": "Victor Luis Marquez Orellana"
    },
    "8PBS": {
        "nombre": "Programacion orientada a objetos",
        "hora_inicio": "8:10",
        "hora_fin": "9:20",
        "aula": 98,
        "docente": "Eliza Belen Castillo Burgos"
    },
    "S9DA": {
        "nombre": "Programacion web 1",
        "hora_inicio": "11:10",
        "hora_fin": "12:20",
        "aula": 28,
        "docente": "Godofredo Fajardo"
    },
    "SKK1": {
        "nombre": "Matematicas 1",
        "hora_inicio": "7:20",
        "hora_fin": "8:10",
        "aula": 1,
        "docente": "Paty Marina Burgos Hernandez"
    },
    "JI4J": {
        "nombre": "Calculo 1",
        "hora_inicio": "8:10",
        "hora_fin": "9:20",
        "aula": 1,
        "docente": "Eliza Belen Castillo Burgos"
    },
    "PO1S": {
        "nombre": "Geometria y trigonometria",
        "hora_inicio": "10:20",
        "hora_fin": "11:10",
        "aula": 98,
        "docente": "Juan Carlos Urbina Cano"
    },
    "M9QP": {
        "nombre": "Algebra lineal",
        "hora_inicio": "14:20",
        "hora_fin": "15:10",
        "aula": 34,
        "docente": "Dulce Maria Caballero"
    },
    "0PZT": {
        "nombre": "Contabilidad general",
        "hora_inicio": "19:20",
        "hora_fin": "20:10",
        "aula": 132,
        "docente": "Litzy Jazmin Castro Velasquez"
    },
    "LB6A": {
        "nombre": "Redes 1",
        "hora_inicio": "18:30",
        "hora_fin": "19:20",
        "aula": 21,
        "docente": "Rafael Mario Rodriguez Torres"
    },
    "ZNS3": {
        "nombre": "Historia de Honduras",
        "hora_inicio": "12:20",
        "hora_fin": "13:30",
        "aula": 212,
        "docente": "Romario Rodriguez Castillo"
    },
}

Campus = [
    "Puerto Cortes", "San Pedro Sula", "El Progreso", "Tegucigalpa", "Choloma",
    "La Ceiba", "Santa Barbara", "Siguatepeque", "Choluteca", "Juticalpa", "Roatan"
]

col_logo, col_title = st.columns([1, 6])

with col_logo:
    st.markdown('<div class="logo-container">', unsafe_allow_html=True)
    st.image("UTH.png", width=160)
    st.markdown('</div>', unsafe_allow_html=True)

with col_title:
    st.title("Sistema de Matrícula 2026")


st.markdown("""
<style>
.logo-container {
    display: flex;
    align-items: center;
    justify-content: center;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""
<p style="
    margin-top:-20px;
    margin-bottom:30px;
    color:#6B7280;
    font-size:1.15em;
    text-align:center;
    font-weight:500;
">
Gestión académica simplificada para estudiantes
</p>
""", unsafe_allow_html=True)




with st.container():
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.subheader("Datos del Estudiante")
    
    cols = st.columns(2)
    with cols[0]:
        Nombre_Estudiante = st.text_input(
            "Nombre completo:",
            placeholder="Ingresa tu nombre completo",
            key="nombre_input"
        )
    with cols[1]:
        Campus_Estudiante = st.selectbox(
            "Selecciona tu campus:",
            Campus,
            key="campus_select"
        )
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

st.subheader("Matricular Clases")

clases_disponibles = [cod for cod in Asignaturas.keys() if cod not in st.session_state.matriculadas]

if clases_disponibles:
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        codigo_seleccionado = st.selectbox(
            "Busca y selecciona una clase:",
            clases_disponibles,
            format_func=lambda x: f"{x} - {Asignaturas[x]['nombre']}",
            help="Selecciona la clase que deseas matricular"
        )
        
        if codigo_seleccionado:
            clase_info = Asignaturas[codigo_seleccionado]
            with st.expander("Ver detalles de la clase"):
                cols_info = st.columns(2)
                with cols_info[0]:
                    st.write(f"**Docente:** {clase_info['docente']}")
                    st.write(f"**Horario:** {clase_info['hora_inicio']} - {clase_info['hora_fin']}")
                with cols_info[1]:
                    st.write(f"**Aula:** {clase_info['aula']}")
                    st.write(f"**Código:** {codigo_seleccionado}")
    
    with col2:
        st.write("")  
        st.write("")
        if st.button("Agregar", type="primary", use_container_width=True):
            if codigo_seleccionado:
                clase = Asignaturas[codigo_seleccionado]
                hora_registro = datetime.now().strftime("%H:%M:%S")
                
                nueva_fila = pd.DataFrame([{
                    "Código": codigo_seleccionado,
                    "Asignatura": clase["nombre"],
                    "Hora I.": clase["hora_inicio"],
                    "Hora F.": clase["hora_fin"],
                    "Aula": clase["aula"],
                    "Docente": clase["docente"],
                    "Hora Registro": hora_registro
                }])
                
                st.session_state.table_data = pd.concat([st.session_state.table_data, nueva_fila], ignore_index=True)
                st.session_state.matriculadas.append(codigo_seleccionado)
                st.success(f"Clase {codigo_seleccionado} agregada exitosamente")
                st.rerun()
    
    with col3:
        st.write("")  
        st.write("")
        st.write(f"**Disponibles:** {len(clases_disponibles)}")

else:
    st.markdown("""
        <div style="text-align: center; padding: 20px; background-color: #F3F4F6; border-radius: 10px;">
            <h3 style="color: #6B7280;">¡Excelente!</h3>
            <p>Has matriculado todas las clases disponibles.</p>
        </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("Clases Matriculadas")

if not st.session_state.table_data.empty:
    col_stats1, col_stats2, col_stats3 = st.columns(3)
    with col_stats1:
        st.metric("Total de Clases", len(st.session_state.table_data))
    with col_stats2:
        horas_totales = len(st.session_state.table_data) * 1 
        st.metric("Horas Semanales", horas_totales)
    with col_stats3:
        if not st.session_state.table_data.empty:
            ultima_hora = st.session_state.table_data.iloc[-1]["Hora Registro"]
            st.metric("Última Registro", ultima_hora)
    
    st.dataframe(
        st.session_state.table_data,
        use_container_width=True,
        hide_index=True
    )
    
    st.write("**Clases seleccionadas:**")
    for codigo in st.session_state.matriculadas:
        st.markdown(f'<span class="badge badge-primary">{codigo}</span>', unsafe_allow_html=True)
    
else:
    st.info("No hay clases matriculadas aún. Usa el selector arriba para agregar tu primera clase.")

st.divider()

st.subheader("Acciones")
col_btn1, col_btn2, col_btn3 = st.columns([2, 1, 1])

with col_btn1:
    if st.button("Confirmar Matrícula", type="primary", use_container_width=True):
        if not st.session_state.table_data.empty:
            if Nombre_Estudiante:
                st.session_state.matricula_confirmada = True
                st.session_state.nombre_confirmado = Nombre_Estudiante
                st.session_state.campus_confirmado = Campus_Estudiante
                st.success("¡Matrícula confirmada exitosamente!")
                st.rerun()
            else:
                st.warning("Por favor, ingresa tu nombre antes de confirmar.")
        else:
            st.error("Agrega al menos una clase antes de confirmar")

with col_btn2:
    if st.button("Borrar Todo", type="secondary", use_container_width=True):
        st.session_state.table_data = pd.DataFrame(
            columns=["Código", "Asignatura", "Hora I.", "Hora F.", "Aula", "Docente", "Hora Registro"]
        )
        st.session_state.matriculadas = []
        if 'matricula_confirmada' in st.session_state:
            del st.session_state.matricula_confirmada
        st.success("¡Todo ha sido borrado! Puedes empezar de nuevo.")
        st.rerun()

if st.session_state.get('matricula_confirmada', False):
    st.markdown("""
        <div class="success-card fade-in">
            <h2 style="color: white; margin-top: 0;">Matrícula Confirmada</h2>
        </div>
    """, unsafe_allow_html=True)
    
    with st.container():
        col_info1, col_info2 = st.columns(2)
        
        with col_info1:
            st.write(f"**Estudiante:** {st.session_state.get('nombre_confirmado', Nombre_Estudiante)}")
            st.write(f"**Campus:** {st.session_state.get('campus_confirmado', Campus_Estudiante)}")
        
        with col_info2:
            st.write(f"**Fecha:** {datetime.now().strftime('%d/%m/%Y')}")
            st.write(f"**Hora:** {datetime.now().strftime('%H:%M:%S')}")
            st.write(f"**Total Clases:** {len(st.session_state.table_data)}")
    
    st.divider()
    
    st.write("**Detalle de Clases Matriculadas:**")
    for i, (_, row) in enumerate(st.session_state.table_data.iterrows(), 1):
        with st.expander(f"{i}. {row['Asignatura']} ({row['Código']})"):
            cols = st.columns(3)
            with cols[0]:
                st.write(f"**Horario:**")
                st.write(f"{row['Hora I.']} - {row['Hora F.']}")
            with cols[1]:
                st.write(f"**Aula:**")
                st.write(f"{row['Aula']}")
            with cols[2]:
                st.write(f"**Docente:**")
                st.write(row['Docente'])
            st.caption(f"Registrada a las: {row['Hora Registro']}")
    

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
    <div class="footer">
        <p style="font-size: 1em; margin-bottom: 5px;">Sistema de Matrícula Estudiantil 2026</p>
        <p style="color: #9CA3AF; font-size: 0.9em;">Desarrollado por <strong>Josue Garay</strong> | Todos los derechos reservados</p>
        <p style="color: #9CA3AF; font-size: 0.8em;">© {} - Universidad Tecnológica de Honduras</p>
    </div>
""".format(datetime.now().year), unsafe_allow_html=True)