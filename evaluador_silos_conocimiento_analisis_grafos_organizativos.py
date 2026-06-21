# =========================================================================
# 🕸️🔍 EVALUADOR DE SILOS MEDIANTE ANÁLISIS DE GRAFOS (ONA)
# =========================================================================

import streamlit as st
import json
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import plotly.graph_objects as go
import numpy as np

# =========================================================================
# CONFIGURACIÓN DE LA PÁGINA
# =========================================================================

load_dotenv()

st.set_page_config(
    page_title="ONA Knowledge Flow & Structural Silo Auditor",
    page_icon="🕸️",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Rigor topológico estricto, análisis estructural preciso de grafos organizativos
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el analizador ONA.")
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
# PROMPT DE TOPOLOGÍA SRE/ONA Y AISLAMIENTO DE SILOS INFORMATIVOS
# =========================================================================

PROMPT = """Actúas como un Arquitecto de Grafos Organizativos, Científico de Datos Socio-Técnicos y Consultor Principal en Análisis de Redes Organizacionales (ONA). Tu tarea exclusiva es auditar el volcado de texto descriptivo o metadatos de interacción entre equipos en plataformas colaborativas (Slack, Jira, GitHub, Teams) para identificar de forma proactiva silos de conocimiento y cuellos de botella en el flujo de información.

Debes mapear y evaluar la estructura de la red bajo tres indicadores topológicos de grafos:
1. Centralidad de Intermediación (Betweenness Centrality / Cuellos de Botella) (Puntuación de 0 a 100. Mide el grado en que ciertos nodos o personas controlan el flujo de información exclusivo entre diferentes subgrupos, actuando como un punto único de falla informativa).
2. Densidad y Cohesión de Subgrafos (Índice de Silos) (Puntuación de 0 a 100. Indica el nivel de aislamiento de los clústeres o equipos; una puntuación alta refleja que los departamentos hablan masivamente hacia adentro de su propio grupo pero tienen puentes casi inexistentes hacia el resto).
3. Eficiencia de Conectividad General (Knowledge Network Efficiency) (Puntuación de 0 a 100. Capacidad global del ecosistema organizativo para transmitir información técnica ágilmente sin que se estanque en estructuras jerárquicas o canales bloqueados).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_topologia_organizacional_ona: "Análisis pericial profundo de los flujos de comunicación técnica de la empresa. Explica cómo la fragmentación del conocimiento afecta el tiempo de entrega (Time-to-Market), diagnostica los riesgos de pérdida de propiedad intelectual por centralidad excesiva en un solo individuo y evalúa el acoplamiento socio-técnico."

2. matriz_metricas_ona_porcentaje: {{
    "centralidad_intermediacion_cuellos_botella": 0.0,
    "indice_aislamiento_silos": 0.0,
    "eficiencia_conectividad_red": 0.0
   }}

3. identificacion_de_puentes_y_nodos_criticos: "Aislamiento cualitativo de las anomalías de comunicación detectadas (ej. el Equipo de Arquitectura Core actúa como cuello de botella absoluto impidiendo que DevOps avance, o el nodo 'SRE-Lead' concentra el 90% de las respuestas de incidentes aislando al equipo de soporte de Nivel 1)."

4. directrices_de_reconfiguracion_topologica: ["Acción para disolver el silo o crear estructuras interdepartamentales 1", "Acción para disolver el silo o crear estructuras interdepartamentales 2", "Acción para disolver el silo o crear estructuras interdepartamentales 3"]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_topologia_organizacional_ona": "...",
  "matriz_metricas_ona_porcentaje": {{
    "centralidad_intermediacion_cuellos_botella": 0.0,
    "indice_aislamiento_silos": 0.0,
    "eficiencia_conectividad_red": 0.0
  }},
  "identificacion_de_puentes_y_nodos_criticos": "...",
  "directrices_de_reconfiguracion_topologica": ["...", "...", "..."]
}}

REGISTROS DE INTERACCIÓN, METADATOS O DESCRIPCIÓN DE COMUNICACIÓN A AUDITAR:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🕸️🔍 Evaluador de Silos de Conocimiento mediante Análisis de Grafos Organizativos (ONA)")
st.markdown("""
Esta plataforma de **Ingeniería Socio-Técnica, Organizational Network Analysis (ONA) y Arquitectura de la Información** asiste a Directores de Operaciones (COOs), Directores de Ingeniería (VPs of Engineering) y Scrum Masters.
Su motor de NLP deconstruye metadatos de colaboración textual para **visualizar cómo viaja el conocimiento técnico e identificar qué perfiles o clústeres operan como silos aislados de la infraestructura corporativa**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Datos de Interacción Cruzada (Slack, Jira, Commits de Repositorios o Minutas)")
    text_input = st.text_area(
        "Inserta el informe de interacciones, volumen de tickets compartidos o un resumen del flujo de comunicación entre equipos técnicos:",
        height=180,
        placeholder="Ej: El equipo de Backend interactúa 500 veces a la semana de forma interna en su canal cerrado de Slack, pero solo registra 3 interacciones con el equipo de Frontend a través de menciones de Jira. Además, todas las aprobaciones críticas de despliegue cloud pasan estrictamente por un único Ingeniero Senior SRE..."
    )
    
    st.markdown("**Calibración de la Tolerancia a la Centralidad:**")
    estres_topologico = st.slider(
        "Severidad en la detección de Concentración Crítica (Riesgo de Dependencia):",
        0, 100, 50,
        help="Aumentar este parámetro penaliza la presencia de nodos superconectados (hubs informativos), elevando el score de 'Cuellos de Botella' para reflejar el peligro real si esa persona clave abandona la empresa."
    )
    
    run = st.button("🚀 Auditar Red Organizativa")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (El Silo del Equipo de Datos y Dependencia SRE):**")
    st.info("""«REPORTE DE INTERACCIÓN DE SISTEMAS - TRIMESTRE 2:
- CLÚSTER DE INFRAESTRUCTURA (SRE): El equipo se comunica casi exclusivamente en canales privados. Existen 1200 mensajes internos de resolución de caídas, pero solo se documentan 15 soluciones en la wiki corporativa. El ingeniero 'Carlos G.' firma el 85% de las aprobaciones de arquitectura y es etiquetado en todos los hilos de bloqueo de despliegue de los equipos de Data Engineering y QA.

- CLÚSTER DE DATOS: Muestra un aislamiento total del 92%. Los analistas de inteligencia de negocio declaran que dependen de los scripts manuales que el equipo de backend les provee por correo para realizar la extracción y que carecen de visibilidad sobre los cambios en la estructura de la base de datos de producción, generando bloqueos semanales de 48 horas debido a esquemas rotos.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Construyendo matriz de adyacencia conceptual, modelando topología de grafos y calculando vectores de intermediación informáticos..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al procesar la auditoría topológica de la red (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Auditoría de Red ONA e Ingeniería Socio-Técnica Concluida")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_metricas_ona_porcentaje", data.get("matriz_metricas_ona", data))
    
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

    val_bottleneck = limpiar_y_escalar_grafico(matriz.get("centralidad_intermediacion_cuellos_botella"))
    val_silo = limpiar_y_escalar_grafico(matriz.get("indice_aislamiento_silos"))
    val_eficiencia = limpiar_y_escalar_grafico(matriz.get("eficiencia_conectividad_red"))

    # Blindaje ante anomalía de mapeo estructurado del LLM
    if None in [val_bottleneck, val_silo, val_eficiencia]:
        st.error("🚨 Las métricas de grafos organizativos no pudieron convertirse a un formato numérico válido.")
        st.json(data)
        st.stop()

    # Ajuste topológico dinámico en base al slider de control de centralidad
    if estres_topologico != 50:
        factor_ajuste = (estres_topologico - 50) / 100.0
        val_bottleneck = max(0.0, min(100.0, val_bottleneck + (val_bottleneck * factor_ajuste * 1.5)))
        val_eficiencia = max(0.0, min(100.0, val_eficiencia - (val_eficiencia * factor_ajuste)))

    # Renderizado de KPIs de Red Organizativa
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Centralidad de Intermediación", 
            value=f"{val_bottleneck:.1f}%",
            delta="Concentración Crítica" if val_bottleneck > 60 else "Flujo Descentralizado",
            delta_color="inverse" if val_bottleneck > 60 else "normal",
            help="Grado de centralización de la información técnica en unos pocos perfiles que actúan como cuellos de botella exclusivos."
        )
    with c2:
        st.metric(
            label="Índice de Aislamiento de Silos", 
            value=f"{val_silo:.1f}%",
            delta="Departamentos Aislados" if val_silo > 65 else "Buena Interconexión",
            delta_color="inverse" if val_silo > 65 else "normal",
            help="Nivel de ensimismamiento comunicativo de los equipos hacia el interior de sus propios subgrupos aislándose del resto."
        )
    with c3:
        st.metric(
            label="Eficiencia de Conectividad de Red", 
            value=f"{val_eficiencia:.1f}%",
            delta="Transmisión Ágil" if val_eficiencia > 60 else "Lentitud / Bloqueos",
            delta_color="normal" if val_eficiencia > 60 else "inverse",
            help="Capacidad fluida general del conocimiento técnico para viajar por la organización sin obstrucciones burocráticas."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Mapa de Grafos Simulado vs Dictamen Topológico ONA
    col_graph_chart, col_text = st.columns([1.1, 0.9])

    with col_graph_chart:
        st.subheader("🌐 Simulación Topológica de la Red de Conocimiento Corporativo")
        
        # Generación de una estructura matemática para simular clústeres organizativos en base a los valores reales de ONA
        np.random.seed(42)
        n_nodos = 24
        
        # Coordenadas polares distribuidas en 3 clústeres organizativos (ej. Backend, Frontend, Infraestructura)
        angulos = np.linspace(0, 2*np.pi, n_nodos, endpoint=False)
        radios = np.random.uniform(0.3, 0.7, n_nodos)
        
        # Si el índice de aislamiento es alto, alejamos más los nodos periféricos
        if val_silo > 60:
            radios = radios * 1.3
            
        x_nodos = radios * np.cos(angulos)
        y_nodos = radios * np.sin(angulos)
        
        # Inserción de un Hub o Punto Central (Cuello de Botella) en el origen si la centralidad es acusada
        if val_bottleneck > 50:
            x_nodos = np.append(x_nodos, [0.0])
            y_nodos = np.append(y_nodos, [0.0])
            nombres_nodos = [f"Nodo_{i}" for i in range(n_nodos)] + ["CRITICAL BOTTLE-NECK HUB"]
            colores_nodos = ['#1abc9c'] * n_nodos + ['#e74c3c']
            tamaños_nodos = [14] * n_nodos + [28]
        else:
            nombres_nodos = [f"Nodo_{i}" for i in range(n_nodos)]
            colores_nodos = ['#34495e'] * n_nodos
            tamaños_nodos = [15] * n_nodos

        # Trazado de líneas/puentes de conexión del Grafo
        edge_x = []
        edge_y = []
        
        # Si la eficiencia es baja o hay muchos silos, se generan menos enlaces cruzados interdepartamentales
        limite_enlaces = int(45 * (val_eficiencia / 100.0)) if val_eficiencia > 20 else 12
        for _ in range(max(10, limite_enlaces)):
            i, j = np.random.choice(len(x_nodos), 2, replace=False)
            edge_x.extend([x_nodos[i], x_nodos[j], None])
            edge_y.extend([y_nodos[i], y_nodos[j], None])

        fig_graph = go.Figure()
        
        # Dibujar aristas del grafo
        fig_graph.add_trace(go.Scatter(
            x=edge_x, y=edge_y,
            line=dict(width=1.0, color='rgba(189, 195, 199, 0.6)'),
            hoverinfo='none', mode='lines'
        ))
        
        # Dibujar nodos del grafo
        fig_graph.add_trace(go.Scatter(
            x=x_nodos, y=y_nodos,
            mode='markers',
            hoverinfo='text',
            text=nombres_nodos,
            marker=dict(
                showscale=False, color=colores_nodos, size=tamaños_nodos,
                line=dict(color='rgb(44, 62, 80)', width=1.5)
            )
        ))

        fig_graph.update_layout(
            showlegend=False,
            hovermode='closest',
            margin=dict(b=10, l=10, r=10, t=10),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            plot_bgcolor='white', height=340
        )
        st.plotly_chart(fig_graph, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen Forense de Flujo ONA y Conectividad")
        st.info(data.get("dictamen_topologia_organizacional_ona"))

    # Identificación de puentes y nodos críticos
    st.markdown("---")
    st.subheader("👁️ Puntos Críticos ONA: Puentes y Nodos de Retención Detectados")
    st.warning(data.get("identificacion_de_puentes_y_nodos_criticos"))

    # Directrices de reconfiguración topológica organizativa
    st.markdown("---")
    st.subheader("🛠️ Directrices de Reconfiguración Topológica y Desmantelamiento de Silos")
    st.markdown("Intervenciones organizativas y cambios estructurales guiados por datos para descentralizar el conocimiento técnico:")
    
    directrices = data.get("directrices_de_reconfiguracion_topologica", [])
    if len(directrices) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1abc9c; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#16a085; margin:0 0 8px 0;">🌐 Redundancia de Enlaces</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{directrices[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1abc9c; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#16a085; margin:0 0 8px 0;">🔄 Democratización de Hubs</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{directrices[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1abc9c; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#16a085; margin:0 0 8px 0;">📚 Wikis de Desacoplamiento</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{directrices[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Exportación del reporte topológico ONA para COOs, Comités de Agile, SRE Managers o C-Level
    st.markdown("---")
    st.download_button(
        "📥 Exportar Informe Pericial de Análisis de Redes Organizacionales ONA (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="auditoria_ona_silos_conocimiento.json",
        mime="application/json"
    )