# =========================================================================
# 🤖📈 OPTIMIZADOR DE AUTOMATIZACIÓN ROBUSTA MEDIANTE MINERÍA DE TEXTO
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
    page_title="RPA & AI Agent Feasibility Optimizer",
    page_icon="🤖",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Máxima precisión analítica, consistencia en scoring e imparcialidad financiera
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el optimizador de automatización.")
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
# PROMPT DE MINERÍA DE PROCESOS SEMÁNTICA Y ESTIMACIÓN DE ROI
# =========================================================================

PROMPT = """Actúas como un Arquitecto de Hiperautomatización Senior, Consultor de Eficiencia Operativa y Analista Financiero de TI. Tu tarea exclusiva es auditar la descripción o manual de procedimientos (SOP) de una tarea corporativa para certificar su viabilidad técnica de automatización y estimar su retorno de inversión (ROI) ex-ante.

Debes analizar el escenario bajo tres variables métricas de madurez de automatización:
1. Madurez Estructural y Estandarización (Puntuación de 0 a 100. Grado en que el proceso sigue reglas lógicas estrictas y repetitivas basadas en disparadores claros, sin requerir intuición abstracta o manejo de excepciones complejas no estructuradas).
2. Compatibilidad Tecnológica (Puntuación de 0 a 100. Nivel de idoneidad del proceso. Un puntaje alto para RPA tradicional indica sistemas legacy estáticos y clicks repetitivos; un puntaje alto para Agentes de IA indica la necesidad de procesar lenguaje natural, tomar decisiones adaptativas o resumir documentos).
3. Índice de Eficiencia y Retorno Financiero Estimado (Porcentaje de ROI proyectado a 12 meses, calculando la reducción drástica de horas/hombre frente a la complejidad estimada del desarrollo y licenciamiento).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_viabilidad_operativa: "Análisis técnico integral del proceso corporativo. Diagnostica los cuellos de botella de la descripción textual, determina si el proceso califica para RPA convencional, Agentes de IA Generativa o si requiere reingeniería manual previa debido a su alto nivel de caos o ambigüedad."

2. matriz_scoring_automatizacion: {{
    "madurez_estructural_reglas": 0.0,
    "idoneidad_rpa_tradicional": 0.0,
    "idoneidad_agentes_ia": 0.0,
    "roi_estimado_anual_porcentaje": 0.0
   }}

3. cuellos_de_botella_y_excepciones_criticas: "Aislamiento cualitativo de las variables de fricción textual encontradas (ej. llamadas telefónicas no grabadas, firmas manuscritas físicas, criterios de aprobación subjetivos de directores, APIs indocumentadas o pantallas inestables)."

4. roadmap_de_despliegue_tecnico: ["Fase 1: Tarea de preparación de datos, limpieza de inputs o conector", "Fase 2: Arquitectura sugerida (RPA, Agente LLM, prompt-engineering)", "Fase 3: Métrica de éxito, control de calidad human-in-the-loop"]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_viabilidad_operativa": "...",
  "matriz_scoring_automatizacion": {{
    "madurez_estructural_reglas": 0.0,
    "idoneidad_rpa_tradicional": 0.0,
    "idoneidad_agentes_ia": 0.0,
    "roi_estimado_anual_porcentaje": 0.0
  }},
  "cuellos_de_botella_y_excepciones_criticas": "...",
  "roadmap_de_despliegue_tecnico": ["...", "...", "..."]
}}

DESCRIPCIÓN TEXTUAL O MANUAL DE PROCEDIMIENTOS DE LA TAREA:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🤖📈 Optimizador de Automatización Robusta mediante Minería de Texto Semántica")
st.markdown("""
Esta plataforma de **Consultoría Avanzada de Hiperautomatización, Process Mining Semántico y Evaluación de Proyectos de TI** asiste a Oficinas de Gestión de Proyectos (PMOs), Directores de Innovación (CTOs) y Desarrolladores de Automatización.
Su motor de NLP analiza descripciones procedimentales corporativas para **separar el ruido textual, diagnosticar la madurez del flujo y calcular el retorno económico ex-ante de implementar RPA o Agentes de IA**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Manual de Procedimiento (SOP) o Descripción del Flujo de Trabajo")
    text_input = st.text_area(
        "Inserta el paso a paso de la tarea, los sistemas involucrados y la frecuencia/tiempo estimado que consume actualmente al equipo humano:",
        height=180,
        placeholder="Ej: Todos los lunes por la mañana el operario descarga manualmente un archivo Excel adjunto desde un correo de facturación. Abre el sistema ERP legacy en SAP, busca el código del cliente celda por celda y, si coincide, introduce el monto. Si el monto no coincide, llama por teléfono al supervisor para validar..."
    )
    
    st.markdown("**Calibración de Costes de Infraestructura y Licencias:**")
    coste_desarrollo = st.slider(
        "Complejidad / Coste de la pila tecnológica (Licencias RPA/Tokens IA):",
        0, 100, 50,
        help="Aumentar este parámetro incrementa de forma simulada los costes de implementación del backend (coste por token de LLMs, licencias Enterprise de UiPath/BluePrism), lo que ajustará a la baja la estimación de ROI de procesos con bajo volumen."
    )
    
    run = st.button("🚀 Analizar Viabilidad de Automatización")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Conciliación de Datos con Criterio de IA):**")
    st.info("""«MANUAL OPERATIVO - CONCILIACIÓN DE DISCREPANCIAS DE LOGÍSTICA:
Diariamente recibimos un promedio de 450 correos electrónicos de clientes reclamando faltas de stock en los envíos. Un analista abre cada correo, lee el cuerpo del texto para entender el motivo (el cual viene escrito en lenguaje libre con múltiples faltas de ortografía), descarga el albarán en PDF adjunto y copia el número de pedido de 12 dígitos.

Posteriormente, ingresa a nuestra intranet web corporativa, busca el pedido y compara las unidades despachadas con las que el cliente afirma que faltan. Si la discrepancia es menor a 50€, el analista redacta un correo de disculpa estandarizado y aprueba un cupón de descuento automático en el software CRM. Si la queja involucra roturas de material, debe inspeccionar visualmente una fotografía adjunta para verificar que el daño sea real antes de escalar el caso a reembolsos.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Ejecutando minería de texto semántica, indexando variables de decisión y calculando vectores de viabilidad financiera..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al procesar la viabilidad del proceso (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Auditoría Semántica de Hiperautomatización Concluida")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_scoring_automatizacion", data.get("matriz_scoring", data))
    
    def limpiar_y_escalar_grafico(valor):
        if valor is None:
            return None
        if isinstance(valor, (int, float)):
            num = float(valor)
        else:
            try:
                texto_limpio = str(valor).replace("%", "").replace("ROI", "").strip()
                num = float(texto_limpio)
            except ValueError:
                return None
        
        # Si el modelo devuelve ratios en vez de porcentajes (0.85 -> 85.0) para las idoneidades
        # Exceptuando el ROI que puede ser superior a 100% legítimamente
        return num

    val_madurez = limpiar_y_escalar_grafico(matriz.get("madurez_estructural_reglas", matriz.get("madurez_estructural")))
    val_rpa = limpiar_y_escalar_grafico(matriz.get("idoneidad_rpa_tradicional", matriz.get("idoneidad_rpa")))
    val_ia = limpiar_y_escalar_grafico(matriz.get("idoneidad_agentes_ia", matriz.get("idoneidad_ia")))
    val_roi = limpiar_y_escalar_grafico(matriz.get("roi_estimado_anual_porcentaje", matriz.get("roi_estimado")))

    # Validación defensiva ante fallas de casteo numérico del LLM
    if None in [val_madurez, val_rpa, val_ia, val_roi]:
        st.error("🚨 Las variables del perfil de automatización no pudieron ser parseadas a formato numérico válido.")
        st.json(data)
        st.stop()

    # Ajuste del ROI ex-ante basado en el slider de costes de infraestructura
    if coste_desarrollo != 50:
        factor_ajuste = (coste_desarrollo - 50) * 2.5
        val_roi = max(-50.0, val_roi - factor_ajuste)

    # Renderizado de KPIs Financieros y Técnicos
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric(
            label="Madurez Estructural", 
            value=f"{val_madurez:.1f}%",
            delta="Reglas Claras / Lista" if val_madurez > 60 else "Proceso Caótico",
            help="Nivel de estandarización, repetición y predictibilidad del flujo de trabajo analizado textualmente."
        )
    with c2:
        st.metric(
            label="Idoneidad RPA", 
            value=f"{val_rpa:.1f}%",
            delta="Sistemas Legacy / Clicks" if val_rpa > val_ia else "Mejor opción IA",
            delta_color="normal" if val_rpa > val_ia else "off",
            help="Viabilidad para ser delegado a robots de software estructurados tradicionales (UiPath, Automation Anywhere)."
        )
    with c3:
        st.metric(
            label="Idoneidad Agentes IA", 
            value=f"{val_ia:.1f}%",
            delta="Requiere Lógica Cognitiva" if val_ia > 50 else "Flujo Determinista",
            delta_color="normal" if val_ia > 50 else "off",
            help="Viabilidad de requerir procesamiento de lenguaje natural (NLP), visión artificial o toma de decisiones semánticas avanzadas."
        )
    with c4:
        st.metric(
            label="ROI Anual Estimado", 
            value=f"{val_roi:.1f}%",
            delta="Alta Rentabilidad" if val_roi > 120 else "Retorno Moderado/Bajo",
            delta_color="normal" if val_roi > 40 else "inverse",
            help="Retorno de inversión proyectado a 12 meses deduciendo costes de desarrollo y licenciamiento estimativos."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Gráfico Comparativo vs Dictamen de Viabilidad
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Comparativa de Idoneidad Arquitectónica Tecnológica")
        
        tecnologias = ['Madurez Operativa', 'RPA Tradicional', 'Agentes de IA Cognitiva']
        valores_grafico = [val_madurez, val_rpa, val_ia]
        
        fig = go.Figure(go.Bar(
            x=tecnologias,
            y=valores_grafico,
            marker=dict(
                color=['rgba(52, 73, 94, 0.8)', 'rgba(41, 128, 185, 0.8)', 'rgba(155, 89, 182, 0.8)'],
                line=dict(color=['rgb(44, 62, 80)', 'rgb(31, 71, 136)', 'rgb(142, 68, 173)'], width=1.5)
            )
        ))

        fig.update_layout(
            plot_bgcolor='white',
            height=300,
            margin=dict(l=20, r=20, t=10, b=10),
            yaxis=dict(title="Índice de Idoneidad / Madurez (%)", range=[0, 105], gridcolor="WhiteSmoke"),
            xaxis=dict(gridcolor="WhiteSmoke")
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen de Viabilidad y Estrategia de Automatización")
        st.info(data.get("dictamen_viabilidad_operativa"))

    # Cuellos de botella y excepciones críticas identificadas
    st.markdown("---")
    st.subheader("👁️ Excepciones Críticas y Cuellos de Botella Aislados en el SOP")
    st.warning(data.get("cuellos_de_botella_y_excepciones_criticas"))

    # Roadmap de desarrollo técnico sugerido
    st.markdown("---")
    st.subheader("🛠️ Roadmap Técnico de Despliegue e Implementación")
    st.markdown("Fases ordenadas para ejecutar el desarrollo tecnológico de forma segura minimizando fallos de producción:")
    
    roadmap = data.get("roadmap_de_despliegue_tecnico", [])
    if len(roadmap) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #2980b9; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1f4788; margin:0 0 8px 0;">📥 1. Refactor de Inputs</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{roadmap[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #2980b9; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1f4788; margin:0 0 8px 0;">⚙️ 2. Arquitectura Núcleo</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{roadmap[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #2980b9; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#1f4788; margin:0 0 8px 0;">🛡️ 3. Gobernanza e Interfaz</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{roadmap[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Exportación del reporte técnico-financiero para Comités de Inversión de TI o C-Level
    st.markdown("---")
    st.download_button(
        "📥 Exportar Informe de Viabilidad Operativa y Proyección de ROI (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="optimizador_roi_automatizacion_semantica.json",
        mime="application/json"
    )