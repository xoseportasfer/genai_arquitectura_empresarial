# =========================================================================
# 🧭📈 ORQUESTADOR DE COMPETENCIAS ANTE DISRUPCIONES DE MERCADO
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
    page_title="Market Disruption Skill Reskilling & Upskilling Orchestrator",
    page_icon="🧭",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Precisión analítica absoluta y consistencia rigurosa en matrices de competencias
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el orquestador de competencias.")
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
# PROMPT DE AUDITORÍA DE SKILL GAPS Y MITIGACIÓN DE OBSOLESCENCIA TECH
# =========================================================================

PROMPT = """Actúas como un Director Global de Planificación Estratégica de Plantillas (Strategic Workforce Planning), Especialista en Inteligencia de Mercado y Diseñador de Currícula de Aprendizaje Corporativo (L&D). Tu tarea exclusiva es contrastar las tendencias tecnológicas globales y disruptivas informadas con el inventario actual de habilidades de los perfiles profesionales de la empresa para calcular la brecha de competencias y estructurar un plan de remediación acelerado.

Debes mapear y puntuar la relación de competencias bajo tres indicadores vectoriales:
1. Índice de Obsolescencia de Habilidades Actuales (Puntuación de 0 a 100. Nivel de urgencia o depreciación comercial de los perfiles internos de la empresa si no asimilan la disrupción del mercado a corto plazo).
2. Brecha de Adopción de Tendencias Emergentes (Skill Gap) (Puntuación de 0 a 100. Grado de distancia o carencia teórica y práctica del equipo actual para manejar de forma nativa e independiente las herramientas tecnológicas disruptivas descritas).
3. Índice de Flexibilidad y Capacidad de Reconversión (Reskilling/Upskilling Potential) (Puntuación de 0 a 100. Evaluación de qué tan viable es reconvertir los perfiles actuales hacia los nuevos roles técnicos mediante trayectorias adyacentes de conocimiento).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_estrategia_talento: "Análisis forense de planificación de la fuerza laboral. Expón cómo la tendencia de mercado impacta las líneas de negocio de la empresa, cuáles roles sufrirán la mayor transformación y evalúa el riesgo financiero o estratégico si se ignora esta reconfiguración de competencias."

2. matriz_metricas_talento_porcentaje: {{
    "indice_obsolescencia_habilidades": 0.0,
    "brecha_adopcion_skill_gap": 0.0,
    "potencial_reconversion_reskilling": 0.0
   }}

3. mapa_de_brechas_y_tecnologias_fuga: "Identificación cualitativa de los puntos críticos de desconexión (ej. ingenieros expertos en servidores físicos que carecen de nociones de automatización en la nube, analistas de datos limitados a SQL tradicional frente a arquitecturas distribuidas de IA, o uso de frameworks obsoletos frente a estándares de mercado)."

4. plan_maestro_de_capacitacion_removible: ["Trayectoria 1: Programa detallado de Upskilling o Reskilling para un rol específico", "Trayectoria 2: Programa detallado de Upskilling o Reskilling para un rol específico", "Trayectoria 3: Certificación, KPIs de evaluación o control de habilitación técnica"]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_estrategia_talento": "...",
  "matriz_metricas_talento_porcentaje": {{
    "indice_obsolescencia_habilidades": 0.0,
    "brecha_adopcion_skill_gap": 0.0,
    "potencial_reconversion_reskilling": 0.0
  }},
  "mapa_de_brechas_y_tecnologias_fuga": "...",
  "plan_maestro_de_capacitacion_removible": ["...", "...", "..."]
}}

TENDENCIAS DE MERCADO INTERNACIONALES Y PERFILES PROFESIONALES INTERNOS A EVALUAR:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🧭 Mech Orquestador de Competencias frente a Disrupciones de Mercado")
st.markdown("""
Esta plataforma de **Planificación Estratégica de Fuerza Laboral, Minería de Habilidades Organizacionales e Inteligencia de Talento** asiste a Vicepresidentes de Recursos Humanos (CHROs), Directores de Capacitación (L&D), PMOs de Transformación y Directores Generales.
Su motor de NLP cruza los reportes globales de macrotendencias del sector con los CVs e inventarios de habilidades internos de la plantilla para **estructurar de forma automática planes de reconversión profesional (*reskilling*) guiados por la urgencia del mercado**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Datos Cruzados: Tendencia Global vs. Inventario de Skills Internos")
    text_input = st.text_area(
        "Inserta las nuevas tecnologías del sector que están ganando tracción adjunto con la descripción resumida de las capacidades que el equipo humano posee hoy en día:",
        height=180,
        placeholder="Ej: Tendencia de Mercado: El sector financiero migra de forma masiva a arquitecturas bancarias Web3 e integraciones de IA generativa para detección de fraude en tiempo real. Inventario Interno: Contamos con 50 desarrolladores seniors expertos en COBOL, bases de datos relacionales locales (Oracle) y servidores en mainframe tradicional..."
    )
    
    st.markdown("**Calibración de la Ventana de Tiempo Estratégica:**")
    presion_mercado = st.slider(
        "Presión e inmediatez del mercado externo (Ventana de Adopción):",
        0, 100, 50,
        help="Aumentar este parámetro eleva la gravedad de la obsolescencia técnica percibida por el evaluador si el perfil interno no demuestra habilidades alineadas, recortando los tiempos sugeridos de capacitación en el plan maestro."
    )
    
    run = st.button("🚀 Orquestar Matriz de Capacitación")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (La Ola de Ingeniería de IA frente a Equipos de Software Tradicionales):**")
    st.info("""«INTELIGENCIA DE WORKFORCE - TRANSICIÓN TECNOLÓGICA:
- TENDENCIA GLOBAL: Despliegue masivo de arquitecturas basadas en agentes autónomos integrados (Multi-Agent Systems), ingeniería de plataformas (Platform Engineering) distribuidas sobre Kubernetes multicloud y optimización fina de modelos locales (Fine-Tuning de LLMs pequeños y cuantizados para edge computing).

- INVENTARIO DE HABILIDADES INTERNAS (EQUIPO DE SISTEMAS): Contamos con un equipo consolidado de 35 ingenieros de desarrollo enfocados en aplicaciones web monolíticas basadas en Java Spring Boot, despliegues manuales en servidores virtuales tradicionales (VMware) y administración de bases de datos relacionales estáticas. El equipo no posee experiencia práctica documentada en microservicios contenerizados, arquitecturas de datos basadas en grafos, ni pipelines de orquestación MLOps.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Escaneando taxonomías de habilidades, calculando vectores de adyacencia de conocimiento y estructurando el plan acelerado de L&D..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al procesar el análisis de habilidades estratégicas (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Análisis Estratégico de Brecha de Competencias Concluido")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_metricas_talento_porcentaje", 
                      data.get("matriz_metricas_talento", data))
    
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

    val_obsolescencia = limpiar_y_escalar_grafico(matriz.get("indice_obsolescencia_habilidades"))
    val_gap = limpiar_y_escalar_grafico(matriz.get("brecha_adopcion_skill_gap"))
    val_potencial = limpiar_y_escalar_grafico(matriz.get("potencial_reconversion_reskilling"))

    # Validación defensiva ante fallas de casteo del LLM
    if None in [val_obsolescencia, val_gap, val_potencial]:
        st.error("🚨 Las métricas del perfil de competencias no se pudieron convertir a un formato numérico válido.")
        st.json(data)
        st.stop()

    # Ajuste dinámico ex-ante basado en el slider de presión de mercado
    if presion_mercado != 50:
        factor_mercado = (presion_mercado - 50) / 100.0
        val_obsolescencia = max(0.0, min(100.0, val_obsolescencia + (val_obsolescencia * factor_mercado)))
        val_gap = max(0.0, min(100.0, val_gap + (val_gap * factor_mercado * 0.5)))

    # Renderizado de KPIs de Talento Estratégico
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Obsolescencia de Habilidades", 
            value=f"{val_obsolescencia:.1f}%",
            delta="Riesgo de Desactualización" if val_obsolescencia > 60 else "Habilidades Sostenibles",
            delta_color="inverse" if val_obsolescencia > 60 else "normal",
            help="Medida de depreciación operativa o pérdida de competitividad comercial de la plantilla actual si no se adoptan las tendencias."
        )
    with c2:
        st.metric(
            label="Brecha de Adopción (Skill Gap)", 
            value=f"{val_gap:.1f}%",
            delta="Brecha Técnica Crítica" if val_gap > 55 else "Brecha Moderada/Asimilable",
            delta_color="inverse" if val_gap > 55 else "normal",
            help="Distancia conceptual y técnica que separa el conocimiento actual del equipo frente a los requisitos técnicos emergentes del mercado."
        )
    with c3:
        st.metric(
            label="Potencial de Reconversión (Reskilling)", 
            value=f"{val_potencial:.1f}%",
            delta="Alta Capacidad de Adaptación" if val_potencial > 60 else "Requiere Reclutamiento Externo",
            delta_color="normal" if val_potencial > 60 else "inverse",
            help="Viabilidad interna de recapacitar al equipo actual aprovechando fundamentos adyacentes de su experiencia previa."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Gráfico Horizontal vs Dictamen Estratégico
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Mapeo del Espectro de Competencias Organizacionales")
        
        indicadores = ['Índice de Obsolescencia', 'Brecha de Habilidades', 'Potencial de Reskilling']
        valores_grafico = [val_obsolescencia, val_gap, val_potencial]
        
        fig = go.Figure(go.Bar(
            y=indicadores,
            x=valores_grafico,
            orientation='h',
            marker=dict(
                color=['rgba(192, 57, 43, 0.8)', 'rgba(230, 126, 34, 0.8)', 'rgba(39, 174, 96, 0.8)'],
                line=dict(color=['rgb(150, 40, 27)', 'rgb(211, 84, 0)', 'rgb(30, 130, 76)'], width=1.5)
            )
        ))

        fig.update_layout(
            plot_bgcolor='white',
            height=300,
            margin=dict(l=40, r=20, t=10, b=10),
            xaxis=dict(title="Porcentaje de Impacto y Viabilidad (%)", range=[0, 105], gridcolor="WhiteSmoke"),
            yaxis=dict(gridcolor="WhiteSmoke")
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen Estratégico de Planificación de Fuerza Laboral")
        st.info(data.get("dictamen_estrategia_talento"))

    # Mapa de brechas y tecnologías fuga aisladas
    st.markdown("---")
    st.subheader("👁️ Mapa de Brechas Críticas y Tecnologías Fuga Detectadas")
    st.warning(data.get("mapa_de_brechas_y_tecnologias_fuga"))

    # Plan maestro de capacitación removible (Upskilling/Reskilling)
    st.markdown("---")
    st.subheader("🛡️ Plan Maestro Acelerado de Capacitación y Remediación Técnica")
    st.markdown("Trayectorias de aprendizaje estructuradas para mitigar la obsolescencia y acelerar la entrega de valor tecnológico:")
    
    trayectorias = data.get("plan_maestro_de_capacitacion_removible", [])
    if len(trayectorias) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #27ae60; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1e824c; margin:0 0 8px 0;">🚀 Ruta 1: Adyacencias</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{trayectorias[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #27ae60; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1e824c; margin:0 0 8px 0;">🛡️ Ruta 2: Especialización</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{trayectorias[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #27ae60; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1e824c; margin:0 0 8px 0;">📊 Habilitación y KPI</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{trayectorias[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Exportación del reporte de Workforce Planning para Comités de Dirección, Talent Managers o C-Level
    st.markdown("---")
    st.download_button(
        "📥 Exportar Plan de Capacitación y Auditoría Estratégica de Skills (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="plan_estrategico_reskilling_talento.json",
        mime="application/json"
    )