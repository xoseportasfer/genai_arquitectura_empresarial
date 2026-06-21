# =========================================================================
# 🤖🏭 ARQUITECTO DE AUTOMATIZACIÓN EMPRESARIAL INTELIGENTE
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
    page_title="Intelligent Enterprise Automation Architect",
    page_icon="🏭",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Máxima precisión en selección de stack y secuenciación de arquitectura
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el arquitecto de automatización.")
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
# PROMPT DE ARQUITECTURA DE PROCESOS E INTEGRACIÓN DE ENTERPRISE SYSTEMS
# =========================================================================

PROMPT = """Actúas como un Arquitecto de Soluciones Senior, Especialista en Hiperautomatización Corporativa y Consultor Principal de Integración de Sistemas de TI. Tu tarea exclusiva es analizar la descripción de un problema operativo u empresarial para proponer un ecosistema integral de automatización y herramientas específicas.

Debes evaluar y puntuar el caso bajo cuatro variables vectoriales de idoneidad de automatización (0 a 100):
1. Idoneidad RPA Tradicional / UI-Automation (Capacidad para emular clics en sistemas legacy estáticos, pantallas de escritorio locales, SAP sin APIs o aplicaciones que no poseen conectores de red estructurados).
2. Idoneidad API Integración / Low-Code (Grado en que el problema puede resolverse mediante orquestadores de flujos modernos utilizando Webhooks, REST/GraphQL APIs, conectores nativos y transformaciones JSON).
3. Idoneidad IA Cognitiva / Agentes Generativos (Nivel en que el proceso requiere clasificar intenciones de correos, extraer entidades de documentos libres en PDF, razonamiento semántico avanzado o prompt-engineering).
4. Idoneidad ETL / Data Pipeline (Necesidad de mover masivamente grandes volúmenes de datos, sincronizar bases de datos transaccionales, programar crons o transformar archivos planos de forma programática).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_arquitectura_solucion: "Diagnóstico profundo del proceso operativo actual. Identifica los cuellos de botella semánticos o de sistemas, describe el enfoque técnico sugerido y detalla cómo las tecnologías propuestas interactuarán de forma nativa para disolver las fricciones."

2. espectro_idoneidad_tecnologica: {{
    "rpa_tradicional_ui": 0.0,
    "api_integration_lowcode": 0.0,
    "ia_cognitiva_agentes": 0.0,
    "etl_data_pipelines": 0.0
   }}

3. stack_herramientas_recomendadas: {{
    "principales": ["Herramienta_1", "Herramienta_2"],
    "justificacion_tecnica": "Explicación de por qué este stack específico (ej: n8n + LangChain + OpenAI API, o UiPath + Apache Airflow) maximiza la estabilidad del flujo y reduce costes operativos."
   }}

4. arquitectura_implementacion_paso_paso: ["Fase 1: Preparación, desacoplamiento de entradas o ingesta de datos", "Fase 2: Motor lógico de procesamiento, conectores e integraciones core", "Fase 3: Capa de salida, alertas, control de excepciones y Human-in-the-loop"]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_arquitectura_solucion": "...",
  "espectro_idoneidad_tecnologica": {{
    "rpa_tradicional_ui": 0.0,
    "api_integration_lowcode": 0.0,
    "ia_cognitiva_agentes": 0.0,
    "etl_data_pipelines": 0.0
  }},
  "stack_herramientas_recomendadas": {{
    "principales": ["...", "..."],
    "justificacion_tecnica": "..."
  }},
  "arquitectura_implementacion_paso_paso": ["...", "...", "..."]
}}

DESCRIPCIÓN DEL PROBLEMA OPERATIVO O TÉCNICO EMPRESARIAL:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🏭🤖 Arquitecto de Automatización Empresarial Inteligente")
st.markdown("""
Esta plataforma de **Ingeniería de Soluciones, Diseño de Arquitectura Empresarial e Hiperautomatización** asiste a Solution Architects, Oficinas de Automatización (CoE), Analistas de Procesos y CTOs.
Su motor analiza problemas complejos de flujos de trabajo para **calibrar el espectro tecnológico correcto (RPA, APIs, IA, ETL), estructurar el stack óptimo y dictaminar el roadmap técnico de integración**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Descripción del Problema Operativo o Flujo de Trabajo Actual")
    text_input = st.text_area(
        "Describe las fricciones del negocio, los sistemas involucrados (CRM, ERP, bases de datos), la intervención humana y las transformaciones que se ejecutan de forma manual:",
        height=180,
        placeholder="Ej: El equipo de finanzas descarga diariamente los estados de cuenta de 5 bancos diferentes en formatos CSV y PDF. Tienen que validar que cada movimiento coincida con los tickets abiertos en Salesforce. Para los casos donde los nombres no coinciden exactamente, un analista lee el concepto para descifrar de qué cliente se trata y luego inserta el asiento contable en un ERP local legacy..."
    )
    
    st.markdown("**Calibración de Restricciones del Entorno:**")
    enfoque_solucion = st.slider(
        "Preferencia de infraestructura / Modernización del Ecosistema:",
        0, 100, 50,
        help="Mover el control hacia 0 prioriza soluciones conservadoras enfocadas en simulación de interfaz (RPA/UI), ideal para sistemas legacy cerrados. Moverlo hacia 100 empuja el análisis hacia arquitecturas basadas en APIs de nube, microservicios y pipelines cognitivos de IA."
    )
    
    run = st.button("🚀 Diseñar Solución de Automatización")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Procesamiento de Órdenes y Validación de Facturas):**")
    st.info("""«FRICCIÓN OPERATIVA - INGESTA DE CLIENTES Y CONCILIACIÓN CONTINUA:
Nuestra empresa recibe solicitudes de pedidos de distribuidores internacionales a través de archivos PDF adjuntos en un buzón compartido de Outlook. Cada distribuidor tiene un formato de PDF diferente. Un analista abre cada correo, copia los datos del pedido y los ingresa manualmente en una aplicación web interna construida en 2012 que no tiene API expuesta.

Adicionalmente, si el pedido supera los 10.000€, el analista debe extraer la información del balance general que el cliente adjunta (documentos financieros libres de 30 páginas), verificar que el índice de solvencia sea positivo y guardar un informe consolidado en formato de texto en una base de datos PostgreSQL de auditoría para que el departamento de Riesgos autorice el despacho del inventario.»""")

st.markdown("---")

"""Ejemplo: un departamento de Componentes Transversales de una gran administración pública tiene que hacer triage de los correos de soporte y operaciones que recibe por Outlook. Son o bien correos de soporte, 
o bien correos de notificación de OTRS o correos con cambios de Redmine Transversal. Como salida tiene que informarse de la importancia del contenido del correo y se trata de una 
un nuevo soporte o operación crear una tarea en Redmine. 
"""

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Deconstruyendo flujos operacionales, analizando viabilidad de conectores y programando la orquestación del stack tecnológico óptimo..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al estructurar los planos de la arquitectura (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Arquitectura de Automatización y Ecosistema de Integración Trazados Concluyentemente")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    espectro = data.get("espectro_idoneidad_tecnologica", data.get("espectro_idoneidad", data))
    
    def limpiar_y_escalar_grafico(valor):
        if valor is None:
            return 0.0
        if isinstance(valor, (int, float)):
            num = float(valor)
        else:
            try:
                texto_limpio = str(valor).replace("%", "").strip()
                num = float(texto_limpio)
            except ValueError:
                return 0.0
        return num

    val_rpa = limpiar_y_escalar_grafico(espectro.get("rpa_tradicional_ui", espectro.get("rpa_tradicional")))
    val_api = limpiar_y_escalar_grafico(espectro.get("api_integration_lowcode", espectro.get("api_integration")))
    val_ia = limpiar_y_escalar_grafico(espectro.get("ia_cognitiva_agentes", espectro.get("ia_cognitiva")))
    val_etl = limpiar_y_escalar_grafico(espectro.get("etl_data_pipelines", espectro.get("etl_data")))

    # Ajuste adaptativo basado en el slider de infraestructura
    if enfoque_solucion != 50:
        factor_enfoque = (enfoque_solucion - 50) / 100.0
        if factor_enfoque > 0:  # Tendencia hacia API e IA moderna
            val_api = max(0.0, min(100.0, val_api + (val_api * factor_enfoque)))
            val_ia = max(0.0, min(100.0, val_ia + (val_ia * factor_enfoque * 1.2)))
            val_rpa = max(0.0, min(100.0, val_rpa - (val_rpa * factor_enfoque)))
        else:  # Tendencia hacia Legacy / UI Automation
            val_rpa = max(0.0, min(100.0, val_rpa + (val_rpa * abs(factor_enfoque) * 1.5)))
            val_api = max(0.0, min(100.0, val_api - (val_api * abs(factor_enfoque))))

    # Renderizado de KPIs del Vector Tecnológico Principal
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric(label="UI Automation / RPA", value=f"{val_rpa:.1f}%", 
                  help="Nivel de necesidad de emulación en interfaz gráfica debido a aplicaciones cerradas o sistemas locales legacy.")
    with c2:
        st.metric(label="API Integration / Low-Code", value=f"{val_api:.1f}%",
                  help="Grado de viabilidad para resolver mediante llamadas HTTP directas, conectores en la nube u orquestadores modernos.")
    with c3:
        st.metric(label="IA Cognitiva / Agentes", value=f"{val_ia:.1f}%",
                  help="Requisito de procesamiento inteligente de lenguaje, comprensión documental abstracta o estructuración semántica.")
    with c4:
        st.metric(label="ETL / Data Pipelines", value=f"{val_etl:.1f}%",
                  help="Necesidad de procesamiento batch de gran volumen, transporte y transformación masiva de registros en bases de datos.")

    st.markdown("---")

    # Distribución Visual de la Interfaz: Gráfico de Radar vs Dictamen del Arquitecto
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Espectro de la Solución de Automatización")
        
        # Estructuración de gráfico de radar de Plotly para mapeo multidimensional de la solución
        categories = ['RPA (UI)', 'API & Low-Code', 'IA Cognitiva', 'ETL (Data Pipeline)']
        values = [val_rpa, val_api, val_ia, val_etl]
        
        # Cerrar el lazo del gráfico de radar
        categories_closed = categories + [categories[0]]
        values_closed = values + [values[0]]
        
        fig = go.Figure(data=go.Scatterpolar(
            r=values_closed,
            theta=categories_closed,
            fill='toself',
            fillcolor='rgba(41, 128, 185, 0.2)',
            line=dict(color='rgb(31, 71, 136)', width=2.5),
            marker=dict(size=7, color='rgb(41, 128, 185)')
        ))

        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], gridcolor="LightGrey"),
                angularaxis=dict(gridcolor="LightGrey")
            ),
            showlegend=False,
            height=300,
            margin=dict(l=40, r=40, t=15, b=15),
            plot_bgcolor='white'
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen de Arquitectura y Enfoque de Solución")
        st.info(data.get("dictamen_arquitectura_solucion"))

    # Diagnóstico del Stack de Herramientas Recomendadas
    st.markdown("---")
    stack = data.get("stack_herramientas_recomendadas", {})
    st.subheader("🛠️ Stack Tecnológico de Herramientas Prescritas")
    
    col_tools, col_just = st.columns([0.8, 1.2])
    with col_tools:
        st.markdown("**Componentes del Ecosistema de Automatización:**")
        for tool in stack.get("principales", []):
            st.markdown(f"- ` {tool} `")
    with col_just:
        st.markdown("**Sustentación y Eficiencia Técnica:**")
        st.caption(stack.get("justificacion_tecnica", "Justificación del stack no provista."))

    # Arquitectura de implementación paso a paso
    st.markdown("---")
    st.subheader("⛓️ Planos de Despliegue y Plan de Implementación por Fases")
    st.markdown("Hoja de ruta secuencial de ingeniería para integrar los conectores, los agentes cognitivos y las interfaces de datos:")
    
    arquitectura = data.get("arquitectura_implementacion_paso_paso", [])
    if len(arquitectura) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1f4788; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1f4788; margin:0 0 8px 0;">📥 Fase I: Ingesta e Interfaces</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{arquitectura[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1f4788; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1f4788; margin:0 0 8px 0;">⚙️ Fase II: Orquestación Core</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{arquitectura[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1f4788; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1f4788; margin:0 0 8px 0;">🛡️ Fase III: Gobierno y Excepciones</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{arquitectura[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Exportación del plano técnico de automatización para Oficinas de Proyectos (PMO) o CTOs
    st.markdown("---")
    st.download_button(
        "📥 Exportar Planos Técnicos y Blueprint de Automatización (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="blueprint_arquitectura_automatizacion.json",
        mime="application/json"
    )