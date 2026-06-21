# =========================================================================
# 📊🧠 EVALUADOR DE FRICCIÓN EN LA GESTIÓN DEL CAMBIO SEMÁNTICA
# =========================================================================

import streamlit as st
import json
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import plotly.graph_objects as go

# =========================================================================
# CONFIGURACIÓN DE LA PÁGINA
# =========================================================================

load_dotenv()

st.set_page_config(
    page_title="Change Management Friction & Semantic Resistance Auditor",
    page_icon="🧠",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Máxima objetividad psicológica, rigor analítico y calibración de métricas
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el evaluador de resistencia al cambio.")
    json_content = raw_str[start_idx:end_idx + 1]
    sanitized = []
    in_string = False
    escape = False
    for char in json_content:
        if char == '"' and not escape:
            in_string = not in_string
        if char == '\n' and in_string:
            sanitized.append(' ')
        else:
            sanitized.append(char)
        if char == '\\' and not escape:
            escape = True
        else:
            escape = False
    return json.loads("".join(sanitized))

# =========================================================================
# PROMPT DE AUDITORÍA DE FRICCIÓN Y BARRERAS PSICOLÓGICAS
# =========================================================================

PROMPT = """Actúas como un Director Senior de People Analytics, Consultor de Gestión del Cambio Organizacional y Experto en Psicología del Trabajo. Tu tarea exclusiva es auditar textos informales, quejas anónimas, respuestas de encuestas de clima o transcripciones de dinámicas grupales para diagnosticar el nivel de fricción y resistencia semántica frente a la implantación de un nuevo sistema tecnológico (ERP, CRM, Automatizaciones, etc.).

Debes mapear y puntuar la resistencia bajo tres dimensiones latentes:
1. Barrera de Fatiga Cognitiva y Curva de Aprendizaje (Puntuación de 0 a 100. Nivel de saturación mental expresado por el empleado debido a la complejidad del nuevo software, la falta de capacitación inteligible o el miedo a cometer errores operativos graves).
2. Resistencia por Amenaza de Estatus o Rol (Puntuación de 0 a 100. Grado en que el trabajador percibe de manera explícita o implícita que el nuevo algoritmo o sistema automatizado disminuye su autonomía, amenaza la estabilidad de su puesto de trabajo, o invisibiliza su experiencia acumulada).
3. Fricción Operativa e Ineficiencia Percibida (Puntuación de 0 a 100. Sentimiento de que la herramienta empeora los flujos reales de trabajo diarios, añade burocracia redundante o ha sido impuesta por directivos desconectados de la base operativa).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_psicosocial_del_cambio: "Análisis semántico forense de la resistencia. Clasifica el tono predominante (ej. escepticismo pasivo, frustración explícita, boicot soterrado). Desglosa los dolores profundos de la cultura interna que el software está detonando y evalúa el riesgo real de deserción o subadopción."

2. matriz_perfil_friccion_porcentaje: {{
    "fatiga_cognitiva_aprendizaje": 0.0,
    "amenaza_estatus_autonomia": 0.0,
    "friccion_operativa_burocracia": 0.0
   }}

3. nucleos_de_resistencia_y_conceptos_fuga: "Identificación cualitativa de los disparadores textuales recurrentes analizados (ej. metáforas de vigilancia, palabras que denotan sobrecarga horaria, quejas sobre pérdida de flexibilidad, o mención recurrente al sistema anterior como el estándar ideal)."

4. estrategias_de_mitigación_y_desfriccion: ["Acción de intervención cultural, rediseño de incentivos o capacitación 1", "Acción de intervención cultural, rediseño de incentivos o capacitación 2", "Acción de intervención cultural, rediseño de incentivos o capacitación 3"]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_psicosocial_del_cambio": "...",
  "matriz_perfil_friccion_porcentaje": {{
    "fatiga_cognitiva_aprendizaje": 0.0,
    "amenaza_estatus_autonomia": 0.0,
    "friccion_operativa_burocracia": 0.0
  }},
  "nucleos_de_resistencia_y_conceptos_fuga": "...",
  "estrategias_de_mitigación_y_desfriccion": ["...", "...", "..."]
}}

CORREOS, QUEJAS O COMENTARIOS DE ENCUESTAS ANÓNIMAS A EVALUAR:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🧠📊 Evaluador de Fricción en la Gestión del Cambio mediante Análisis de Resistencia Semántica")
st.markdown("""
Esta plataforma de **People Analytics Avanzada, Minería de Clima Laboral y Estrategia de Transformación Digital** asiste a departamentos de Recursos Humanos, Oficinas de Gestión del Cambio (CMOs), Agile Coaches y Líderes de Transformación.
Su motor de NLP extrae las **barreras psicológicas, miedos estructurales y fricciones burocráticas** camufladas en los textos libres del equipo para trazar un mapa de calor predictivo antes de la fecha de despliegue de software.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Volcado de Textos Libres (Encuestas de Clima, Feedbacks o Intranets)")
    text_input = st.text_area(
        "Inserta las respuestas de las preguntas abiertas de la última encuesta, minutas de talleres de adopción o hilos anónimos de la intranet:",
        height=180,
        placeholder="Ej: Nos imponen este nuevo CRM que nos duplica el trabajo de registro manual. Ahora pasamos más tiempo rellenando campos absurdos para que los jefes nos controlen que atendiendo al cliente real. Nadie nos preguntó si la herramienta anterior funcionaba..."
    )
    
    st.markdown("**Calibración de la Alarma Cultural Organizacional:**")
    sensibilidad_clima = st.slider(
        "Sensibilidad ante el descontento velado (Factor de Empatía):",
        0, 100, 50,
        help="Incrementar este parámetro agudiza la detección de micro-expresiones textuales de frustración o cinismo corporativo, elevando el índice de riesgo percibido por el LLM en la amenaza de estatus y autonomía."
    )
    
    run = st.button("🚀 Auditar Fricción Semántica")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Resistencia ante la implantación de un ERP Corporativo):**")
    st.info("""«EXTRACTO DE FEEDBACK COMPILADO - DINÁMICAS DE FOCUS GROUP ADOPCIÓN ERP:
- 'El sistema actual funciona de memoria, este nuevo software nos va a obligar a hacer cinco clics extras para validar una simple factura. Siento que solo quieren automatizarnos para justificar recortes de personal el próximo año.'
- 'Llevo 15 años manejando las cuentas con mis propios registros y ahora resulta que un algoritmo centralizado me va a decir a qué proveedor llamar primero. Se pierde toda la flexibilidad y el criterio clínico del vendedor.'
- 'Las pantallas de prueba son extremadamente confusas, los textos están mal traducidos y la guía de formación tiene 200 páginas de jerga técnica. No tenemos tiempo físico real para atender el flujo diario de pedidos y a la vez aprender a usar esta plataforma desde cero.'»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Desmenuzando metáforas de control, detectando síntomas de burnout tecnológico y modelando los vectores de resistencia psicosocial..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al procesar el perfil de fricción organizacional (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Auditoría Semántica de Resistencia al Cambio Concluida")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_perfil_friccion_porcentaje", 
                      data.get("matriz_perfil_friccion", 
                               data.get("change_friction_metrics", data)))
    
    def limpiar_y_escalar_grafico(valor):
        if valor is None:
            return None
        if isinstance(valor, (int, float)):
            num = float(valor)
        else:
            try:
                texto_limpio = str(valor).replace("%", "").strip()
                num = float(texto_limpio)
            except ValueError:
                return None
        return num

    val_fatica = limpiar_y_escalar_grafico(matriz.get("fatiga_cognitiva_aprendizaje"))
    val_estatus = limpiar_y_escalar_grafico(matriz.get("amenaza_estatus_autonomia"))
    val_operativa = limpiar_y_escalar_grafico(matriz.get("friccion_operativa_burocracia"))

    # Validación defensiva ante fallas de casteo del LLM
    if None in [val_fatica, val_estatus, val_operativa]:
        st.error("🚨 Las métricas del perfil psicosocial no se pudieron mapear a un formato numérico estable.")
        st.json(data)
        st.stop()

    # Ajuste analítico acoplado al slider de sensibilidad
    if sensibilidad_clima != 50:
        factor_clima = (sensibilidad_clima - 50) / 100.0
        val_estatus = max(0.0, min(100.0, val_estatus + (val_estatus * factor_clima * 1.5)))
        val_fatica = max(0.0, min(100.0, val_fatica + (val_fatica * factor_clima)))

    # Renderizado de KPIs Psicosociales
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Fatiga Cognitiva / Curva de Aprendizaje", 
            value=f"{val_fatica:.1f}%",
            delta="Saturación Alta" if val_fatica > 60 else "Curva Asimilable",
            delta_color="inverse" if val_fatica > 60 else "normal",
            help="Grado de estrés o sobrecarga mental percibida por los empleados ante la complejidad o el despliegue del software."
        )
    with c2:
        st.metric(
            label="Amenaza a la Autonomía / Estatus", 
            value=f"{val_estatus:.1f}%",
            delta="Riesgo de Boicot Pasivo" if val_estatus > 55 else "Alineación Estable",
            delta_color="inverse" if val_estatus > 55 else "normal",
            help="Nivel de miedo soterrado o explícito a perder el control del rol, la relevancia interna o la estabilidad laboral."
        )
    with c3:
        st.metric(
            label="Fricción Operativa / Burocracia", 
            value=f"{val_operativa:.1f}%",
            delta="Percepción de Ineficiencia" if val_operativa > 60 else "Flujo Razonable",
            delta_color="inverse" if val_operativa > 60 else "normal",
            help="Sensación de que el nuevo sistema entorpece los procesos reales del día a día o añade carga administrativa inútil."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Gráfico de Espectro vs Dictamen Psicosocial
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Mapeo del Perfil de Resistencia Organizacional")
        
        barreras = ['Fatiga Cognitiva', 'Amenaza de Estatus', 'Fricción de Flujo']
        valores_grafico = [val_fatica, val_estatus, val_operativa]
        
        fig = go.Figure(go.Bar(
            y=barreras,
            x=valores_grafico,
            orientation='h',
            marker=dict(
                color=['rgba(230, 126, 34, 0.8)', 'rgba(192, 57, 43, 0.8)', 'rgba(44, 62, 80, 0.8)'],
                line=dict(color=['rgb(211, 84, 0)', 'rgb(150, 40, 27)', 'rgb(34, 49, 63)'], width=1.5)
            )
        ))

        fig.update_layout(
            plot_bgcolor='white',
            height=300,
            margin=dict(l=40, r=20, t=10, b=10),
            xaxis=dict(title="Índice de Intensidad de la Resistencia (%)", range=[0, 105], gridcolor="WhiteSmoke"),
            yaxis=dict(gridcolor="WhiteSmoke")
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen Forense de Adopción y Cultura Interna")
        st.info(data.get("dictamen_psicosocial_del_cambio"))

    # Núcleos de resistencia identificados
    st.markdown("---")
    st.subheader("👁️ Núcleos de Resistencia Aislados y Conceptos Fuga")
    st.warning(data.get("nucleos_de_resistencia_y_conceptos_fuga"))

    # Estrategias de des-fricción
    st.markdown("---")
    st.subheader("🛡️ Estrategias Recomendadas de Des-fricción y Gestión Estratégica del Cambio")
    st.markdown("Intervenciones críticas no coercitivas para desbloquear la adopción tecnológica y restaurar la confianza operativa:")
    
    estrategias = data.get("estrategias_de_mitigación_y_desfriccion", [])
    if len(estrategias) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #e67e22; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#d35400; margin:0 0 8px 0;">🎯 Capacitación Inteligible</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{estrategias[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #e67e22; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#d35400; margin:0 0 8px 0;">🛡️ Co-Diseño de Roles</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{estrategias[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #e67e22; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#d35400; margin:0 0 8px 0;">⚡ Optimización de Flujo</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{estrategias[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Exportación del reporte forense psicosocial para Comités de Dirección, RRHH o PMOs
    st.markdown("---")
    st.download_button(
        "📥 Exportar Informe de Fricción Semántica y Barreras al Cambio (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="auditoria_friccion_gestion_cambio.json",
        mime="application/json"
    )