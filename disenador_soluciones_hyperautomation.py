# =========================================================================
# ⚙️🧠 DISEÑADOR DE SOLUCIONES HYPERAUTOMATION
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
    page_title="Hyperautomation Solutions Architect",
    page_icon="⚙️",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Rigor analítico extremo para convergencia de múltiples tecnologías e impacto en OPEX
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el diseñador de hiperautomatización.")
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
# PROMPT DE ARQUITECTURA DE HIPERAUTOMATIZACIÓN CONVERGENTE
# =========================================================================

PROMPT = """Actúas como un Arquitecto de Soluciones de Hiperautomatización Principal y Consultor Senior de Eficiencia de Procesos. Tu tarea exclusiva es procesar problemas empresariales complejos y diseñar estrategias de hyperautomation combinando de forma nativa e integrada: IA Generativa, RPA, BPM, Machine Learning, OCR, Integración de APIs y Sistemas Multiagente.

Debes evaluar y puntuar el impacto operativo estimado bajo tres variables analíticas (0 a 100):
1. Índice de Ahorro Operativo Proyectado (Puntuación de 0 a 100. Relación de reducción de OPEX, liberación de horas hombre de tareas repetitivas y mitigación de errores manuales).
2. Densidad de Automatización Autónoma (Puntuación de 0 a 100. Porcentaje del flujo global que se ejecuta de forma directa por la arquitectura sin intervención humana).
3. Mitigación de Riesgos por Supervisión Humana (Puntuación de 0 a 100. Nivel de blindaje y calidad operativa gracias al correcto diseño de compuertas Human-in-the-loop).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_estrategia_hyperautomation: "Análisis pericial del ecosistema híbrido propuesto. Explica cómo se acoplan las diferentes tecnologías (ej: OCR extrae, ML clasifica, GenAI resume y RPA ejecuta en legacy) para resolver el problema de raíz."

2. matriz_distribucion_trabajo_porcentaje: {{
    "automatizacion_autonoma_pura": 0.0,
    "supervision_humana_hitl": 0.0,
    "flujos_mixtos_orquestados": 0.0
   }}

3. desglose_de_tareas_y_gobernanza: {{
    "tareas_a_automatizar": ["Tarea A con su tecnología", "Tarea B con su tecnología"],
    "tareas_bajo_supervision_humana": ["Tarea de aprobación C", "Control de excepciones de calidad D"]
   }}

4. stack_herramientas_concretas: ["Lista de software 1 (ej: UiPath + Camunda)", "Lista de software 2 (ej: LangGraph + Azure AI Document Intelligence)", "Lista de software 3 (ej: Python ML + n8n)"]

5. arquitectura_objetivo_y_kpis: {{
    "blueprint_arquitectura": "Estructura lógica de los flujos de información y capas lógicas desde la ingesta al backend.",
    "indicadores_kpi_claves": ["KPI 1: Descripción de métrica y meta", "KPI 2: Descripción de métrica y meta"]
   }}

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_estrategia_hyperautomation": "...",
  "matriz_distribucion_trabajo_porcentaje": {{
    "automatizacion_autonoma_pura": 0.0,
    "supervision_humana_hitl": 0.0,
    "flujos_mixtos_orquestados": 0.0
  }},
  "desglose_de_tareas_y_gobernanza": {{
    "tareas_a_automatizar": ["...", "..."],
    "tareas_bajo_supervision_humana": ["...", "..."]
  }},
  "stack_herramientas_concretas": ["...", "...", "..."],
  "arquitectura_objetivo_y_kpis": {{
    "blueprint_arquitectura": "...",
    "indicadores_kpi_claves": ["...", "..."]
  }}
}}

DESCRIPCIÓN DEL PROBLEMA EMPRESARIAL COMPLEJO:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("⚙️🧠 Diseñador de Soluciones Hyperautomation")
st.markdown("""
Esta plataforma de **Diseño de Procesos Convergentes, Hiperautomatización e Ingeniería de Sistemas Híbridos** asiste a Directores de Operaciones (COOs), Directores de Innovación, Centros de Excelencia (CoE) de RPA/IA y Arquitectos de TI.
Su motor de IA analiza problemáticas organizacionales masivas para **orquestar IA Generativa, RPA, BPM, ML, OCR y Sistemas Multiagente en una estrategia cohesionada end-to-end**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Contexto Operativo e Infraestructura del Problema")
    text_input = st.text_area(
        "Describe las fricciones de negocio multi-departamentales, los tipos de archivos, los sistemas legacy o de nube que se necesitan orquestar en paralelo:",
        height=180,
        placeholder="Ej: El departamento de logística procesa 5.000 albaranes escaneados en baja resolución de transportistas externos a la semana. Un equipo lee los albaranes, clasifica si hay incidencias en las firmas, extrae las tablas de productos e ingresa las discrepancias manualmente en un AS400 local sin APIs. Además, si hay una penalización económica, se debe redactar un escrito legal basado en la normativa del contrato indexado en SharePoint..."
    )
    
    st.markdown("**Calibración del Grado de Autonomía de la Solución:**")
    grado_autonomia = st.slider(
        "Balance de Control Operativo (Autónomo vs Human-in-the-loop):",
        0, 100, 50,
        help="Mover el control hacia 0 fuerza al sistema a proponer arquitecturas estrictamente supervisadas (HITL), ideal para entornos altamente regulados o financieros. Moverlo hacia 100 maximiza la delegación en agentes de IA y automatización autónoma de extremo a extremo."
    )
    
    run = st.button("🚀 Orquestar Solución de Hiperautomatización")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Operaciones de Mesa de Control, OCR e Ingesta de Datos):**")
    st.info("""«FRICCIÓN TRANSACCIONAL CRÍTICA - BANCA INTERNACIONAL:
- CONTEXTO: Recepción diaria de 10.000 solicitudes de crédito hipotecario. Los expedientes incluyen nóminas en PDF, declaraciones de impuestos escaneadas torcidas y fotos de identificaciones oficiales. 

- DESAFÍO MULTIDIMENSIONAL: Los analistas usan herramientas básicas para transcribir datos a un Core Bancario Legacy en mainframe. Posteriormente, aplican un modelo estadístico local para evaluar el riesgo. Si el scoring es dudoso, un ejecutivo senior debe redactar una justificación de aprobación o rechazo manual basada en políticas internas que cambian trimestralmente, acumulando un retraso operativo de 9 días hábiles por expediente.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Compilando ecosistemas híbridos, estructurando compuertas BPMN y diseñando topologías multiagente elásticas..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al estructurar el blueprint de hiperautomatización (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Estrategia Completa de Hiperautomatización Convergente Diseñada")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz_dist = data.get("matriz_distribution_trabajo_porcentaje", data.get("matriz_distribucion_trabajo_porcentaje", {}))
    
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

    val_autonomo = limpiar_y_escalar_grafico(matriz_dist.get("automatizacion_autonoma_pura"))
    val_hitl = limpiar_y_escalar_grafico(matriz_dist.get("supervision_humana_hitl"))
    val_mixto = limpiar_y_escalar_grafico(matriz_dist.get("flujos_mixtos_orquestados"))

    # Ajuste dinámico ex-ante basado en el slider de autonomía
    if grado_autonomia != 50:
        factor_autonomia = (grado_autonomia - 50) / 100.0
        if factor_autonomia > 0:  # Tendencia hacia autonomía completa
            val_autonomo = max(0.0, min(100.0, val_autonomo + (val_autonomo * factor_autonomia * 1.5)))
            val_hitl = max(0.0, min(100.0, val_hitl - (val_hitl * factor_autonomia)))
        else:  # Tendencia hacia control estricto supervisado
            val_hitl = max(0.0, min(100.0, val_hitl + (val_hitl * abs(factor_autonomia) * 1.5)))
            val_autonomo = max(0.0, min(100.0, val_autonomo - (val_autonomo * abs(factor_autonomia))))
        
        # Re-normalizar para asegurar que sumen 100% o mantengan consistencia relacional
        total = val_autonomo + val_hitl + val_mixto
        if total > 0:
            val_autonomo = (val_autonomo / total) * 100.0
            val_hitl = (val_hitl / total) * 100.0
            val_mixto = (val_mixto / total) * 100.0

    # Estimación indirecta de ahorro financiero basada en la optimización topológica
    estimacion_ahorro = max(10.0, min(95.0, (val_autonomo * 0.7) + (val_mixto * 0.4)))

    # Renderizado de KPIs Estratégicos de Hiperautomatización
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Ahorro Operativo Proyectado (OPEX)", 
            value=f"{estimacion_ahorro:.1f}%",
            delta="Alta Eficiencia Financiera" if estimacion_ahorro > 60 else "Optimización Moderada",
            help="Reducción de costes transaccionales y liberación de carga administrativa estimada para el proceso analizado."
        )
    with c2:
        st.metric(
            label="Procesamiento Autónomo Puro", 
            value=f"{val_autonomo:.1f}%",
            delta="Flujo Directo (Straight-Through)" if val_autonomo > 50 else "Alta Intervención Híbrida",
            help="Porcentaje de tareas que se completan de extremo a extremo sin requerir clics ni decisiones humanas manuales."
        )
    with c3:
        st.metric(
            label="Gobernanza Human-in-the-loop", 
            value=f"{val_hitl:.1f}%",
            delta="Compuerta de Control Segura" if val_hitl > 25 else "Mapeo Autónomo Crítico",
            delta_color="normal" if val_hitl > 25 else "inverse",
            help="Proporción del flujo dedicada exclusivamente a auditoría humana, manejo de excepciones complejas o firmas de autorización."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Distribución del Trabajo vs Dictamen Estratégico Convergente
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Distribución del Carga de Trabajo Objetivo")
        
        # Gráfico tipo Donut de Plotly para ilustrar de forma clara la asignación socio-técnica de tareas
        labels = ['Automatización Autónoma', 'Supervisión Humana (HITL)', 'Flujos Orquestados Mixtos']
        values = [val_autonomo, val_hitl, val_mixto]
        
        fig = go.Figure(data=[go.Pie(
            labels=labels, values=values, 
            hole=.4,
            marker=dict(colors=['#1f4788', '#e74c3c', '#f39c12']),
            hoverinfo="label+percent"
        )])
        
        fig.update_layout(
            margin=dict(l=20, r=20, t=10, b=10),
            height=280,
            legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen de Convergencia Tecnológica")
        st.info(data.get("dictamen_estrategia_hyperautomation"))

    # Desglose de Tareas y Gobernanza Socio-Técnica
    st.markdown("---")
    st.subheader("👁️ Modelo de Operación Híbrido: Distribución de Tareas y Roles")
    gobernanza = data.get("desglose_de_tareas_y_gobernanza", {})
    
    ctg1, ctg2 = st.columns(2)
    with ctg1:
        st.success("🤖 Tareas a Automatizar (IA, RPA, OCR, ML, APIs)")
        for t_auto in gobernanza.get("tareas_a_automatizar", []):
            st.markdown(f"- {t_auto}")
    with ctg2:
        st.warning("👤 Tareas Bajo Supervisión Humana (Auditoría / HITL)")
        for t_human in gobernanza.get("tareas_bajo_supervision_humana", []):
            st.markdown(f"- {t_human}")

    # Stack de herramientas y Arquitectura Objetivo con KPIs
    st.markdown("---")
    col_stack, col_arch = st.columns([0.8, 1.2])
    
    with col_stack:
        st.subheader("🛠️ Stack de Software Recomendado")
        st.markdown("Ecosistema integrado propuesto para dar soporte a la solución:")
        for tool in data.get("stack_herramientas_concretas", []):
            st.markdown(f"- ` {tool} `")
            
    with col_arch:
        st.subheader("🧱 Arquitectura Objetivo e Indicadores KPI de Control")
        arch_kpi = data.get("arquitectura_objetivo_y_kpis", {})
        
        st.markdown("**Blueprint Conceptual de Integración:**")
        st.caption(arch_kpi.get("blueprint_arquitectura", "Diseño topológico estructurado."))
        
        st.markdown("**Métricas KPI Clave para Medir Resultados:**")
        for kpi in arch_kpi.get("indicadores_kpi_claves", []):
            st.markdown(f"📈 {kpi}")

    # Exportación del plano pericial de hiperautomatización para Oficinas de Transformación (PMO) o COOs
    st.markdown("---")
    st.download_button(
        "📥 Exportar Plan de Hiperautomatización y Ecosistema Híbrido (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="estrategia_blueprint_hyperautomation.json",
        mime="application/json"
    )