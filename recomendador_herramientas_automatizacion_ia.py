# =========================================================================
# 📊🛠️ RECOMENDADOR DE HERRAMIENTAS DE AUTOMATIZACIÓN E IA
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
    page_title="Automation & AI Software Evaluator",
    page_icon="📊",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Extrema precisión en comparación de stacks, costes y benchmarking técnico
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el recomendador de software.")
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
# PROMPT DE EVALUACIÓN DE SOFTWARE Y ANÁLISIS DE COSTES (TCO)
# =========================================================================

PROMPT = """Actúas como un Analista de Soluciones TI Principal, Consultor de Procurement Tecnológico y Experto en Arquitectura de Software. Tu tarea exclusiva es analizar la descripción de un proceso empresarial para identificar sus necesidades de software y prescribir las mejores herramientas de automatización e IA del mercado.

Debes realizar un análisis agregado del portafolio tecnológico evaluando tres métricas cualitativas (0 a 100):
1. Eficiencia de Coste General (Puntuación de 0 a 100. Una nota alta significa que el stack sugerido tiene barreras económicas bajas, licenciamiento flexible o planes Open Source/Pay-as-you-go ventajosos).
2. Compatibilidad del Ecosistema Corporativo (Puntuación de 0 a 100. Grado de facilidad para convivir con infraestructuras estándar y APIs sin requerir refactorizaciones masivas).
3. Retorno Tecnológico Directo (Puntuación de 0 a 100. Capacidad de las herramientas sugeridas para resolver la fricción del negocio de forma nativa con características avanzadas e industriales).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_evaluacion_procurement: "Resumen ejecutivo del análisis. Explica por qué se prefiere el conjunto de herramientas seleccionado, cómo mitigan las ineficiencias del proceso y cuál es la estrategia recomendada de licenciamiento e implantación."

2. indicadores_agregados_portafolio_porcentaje: {{
    "eficiencia_coste": 0.0,
    "compatibilidad_ecosistema": 0.0,
    "retorno_tecnologico": 0.0
   }}

3. matriz_comparativa_herramientas: [
    {{
      "necesidad": "Ej: Automatizar emails / Extracción documental / Agentes IA",
      "herramienta_recomendada": "Nombre exacto del software (ej. Power Automate, LangGraph, Azure Document Intelligence)",
      "ventajas": "Puntos fuertes técnicos clave",
      "inconvenientes": "Restricciones, vendor lock-in o curva de aprendizaje",
      "costes_aproximados": "Rango de precio indicativo por usuario/mes o por consumo",
      "score_coste_burbuja": 40.0,
      "score_valor_burbuja": 85.0
    }}
   ]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_evaluacion_procurement": "...",
  "indicadores_agregados_portafolio_porcentaje": {{
    "eficiencia_coste": 0.0,
    "compatibilidad_ecosistema": 0.0,
    "retorno_tecnologico": 0.0
  }},
  "matriz_comparativa_herramientas": [
    {{
      "necesidad": "...",
      "herramienta_recomendada": "...",
      "ventajas": "...",
      "inconvenientes": "...",
      "costes_aproximados": "...",
      "score_coste_burbuja": 0.0,
      "score_valor_burbuja": 0.0
    }}
  ]
}}

DESCRIPCIÓN DEL PROCESO EMPRESARIAL A EVALUAR:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("📊🛠️ Recomendador de Herramientas de Automatización e IA")
st.markdown("""
Esta plataforma de **Evaluación de Arquitectura de Software, Benchmarking Tecnológico y Consultoría de Adquisiciones (Procurement)** asiste a CTOs, Directores de TI, Product Owners y Arquitectos de Automatización.
Su motor analiza requerimientos operacionales para **desglosar un catálogo de necesidades, prescribir el software idóneo y contrastar el equilibrio entre Coste y Valor Técnico**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Descripción del Proceso de Negocio o Flujo de Trabajo")
    text_input = st.text_area(
        "Inserta el flujo operativo detallando qué tareas se desean optimizar, qué documentos se procesan o qué sistemas se planea integrar:",
        height=180,
        placeholder="Ej: Necesitamos un sistema que lea los contratos en PDF que entran por correo y extraiga las cláusulas clave. Luego, queremos que un bot asigne estos datos dentro de SAP. Para los clientes VIP, requerimos un asistente inteligente que analice el histórico del cliente y genere respuestas de correos personalizadas..."
    )
    
    st.markdown("**Calibración de Preferencia de Adquisición:**")
    filtro_presupuesto = st.slider(
        "Priorización de Selección de Software (Sensibilidad Económica):",
        0, 100, 50,
        help="Ajustar hacia 0 penaliza los costes, forzando la selección de herramientas con planes Open Source o suites low-code económicas (Make, n8n, LangGraph). Ajustar hacia 100 prioriza suites de nivel corporativo industrial sin importar el coste de licenciamiento (UiPath, Azure Enterprise, AWS)."
    )
    
    run = st.button("🚀 Evaluar y Recomendar Stacks")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Procesamiento Integral de Operaciones de Atención y Backoffice):**")
    st.info("""«REQUERIMIENTO DE HERRAMIENTAS - PROCESAMIENTO DE RECLAMACIONES:
- NECESIDAD 1: Monitorear el buzón compartido de soporte y descargar los formularios adjuntos.
- NECESIDAD 2: Leer los PDFs de reclamación de daños y extraer de forma estructurada los importes, DNIs y conceptos.
- NECESIDAD 3: Desarrollar un sistema de orquestación de agentes lógicos para evaluar si la reclamación cumple con los criterios legales internos de la empresa de forma automatizada.
- NECESIDAD 4: Realizar la inserción de los expedientes validados dentro de un sistema web ERP local que no dispone de endpoints públicos ni APIs documentadas.»""")

st.markdown("---")

"""Ejemplo: un departamento de Componentes Transversales de una gran administración pública tiene que hacer triage de los correos de soporte y operaciones que recibe por Outlook. Son o bien correos de soporte, 
o bien correos de notificación de OTRS o correos con cambios de Redmine Transversal. Como salida tiene que informarse de la importancia del contenido del correo y se trata de una 
un nuevo soporte o operación crear una tarea en Redmine. 
"""

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Realizando benchmarking de licenciamientos, contrastando alternativas del mercado y estructurando matrices de coste/valor..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al estructurar el catálogo comparativo de herramientas (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Evaluación de Soluciones y Matriz de Recomendación de Software Concluida")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    indicadores = data.get("indicadores_agregados_portafolio_porcentaje", data.get("indicadores_agregados_portafolio", data))
    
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

    val_coste = limpiar_y_escalar_grafico(indicadores.get("eficiencia_coste"))
    val_compat = limpiar_y_escalar_grafico(indicadores.get("compatibilidad_ecosistema"))
    val_retorno = limpiar_y_escalar_grafico(indicadores.get("retorno_tecnologico"))

    # Ajuste dinámico ex-ante basado en el slider de presupuesto
    if filtro_presupuesto != 50:
        factor = (filtro_presupuesto - 50) / 100.0
        if factor > 0:  # Tendencia Enterprise / Mayor inversión, mayor retorno tecnológico potencial
            val_retorno = max(0.0, min(100.0, val_retorno + (val_retorno * factor * 1.2)))
            val_coste = max(0.0, min(100.0, val_coste - (val_coste * factor * 1.5)))
        else:  # Tendencia Open-Source / Coste eficiente
            val_coste = max(0.0, min(100.0, val_coste + (val_coste * abs(factor) * 1.4)))
            val_retorno = max(0.0, min(100.0, val_retorno - (val_retorno * abs(factor) * 0.4)))

    # Renderizado de KPIs del Portafolio de Software
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Eficiencia de Coste Proyectado", 
            value=f"{val_coste:.1f}%",
            delta="Stack Económico / Flexible" if val_coste > 60 else "Inversión Enterprise Alta",
            delta_color="normal" if val_coste > 60 else "inverse",
            help="Índice económico global de las herramientas sugeridas. Un valor alto refleja costes operativos y de licencias controlados."
        )
    with c2:
        st.metric(
            label="Compatibilidad de Ecosistema API", 
            value=f"{val_compat:.1f}%",
            delta="Integración Nativa" if val_compat > 60 else "Requiere Conectores Especiales",
            delta_color="normal" if val_compat > 60 else "off",
            help="Facilidad del stack para interoperar con herramientas estándar sin generar silos técnicos pesados."
        )
    with c3:
        st.metric(
            label="Retorno Tecnológico Estimado", 
            value=f"{val_retorno:.1f}%",
            delta="Funcionalidades Líderes" if val_retorno > 65 else "Características Estándar",
            delta_color="normal" if val_retorno > 65 else "off",
            help="Nivel de potencia, escalabilidad y capacidades de última generación que adquiere la organización con el software propuesto."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Gráfico Comparativo Coste vs Valor vs Dictamen Financiero
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Gráfico Comparativo de Herramientas: Inversión vs Valor")
        
        herramientas_list = data.get("matriz_comparativa_herramientas", [])
        
        if herramientas_list:
            # Extracción elástica de datos para construir una gráfica comparativa robusta
            nombres = [item.get("herramienta_recomendada", f"Herramienta {i}") for i, item in enumerate(herramientas_list)]
            scores_coste = [limpiar_y_escalar_grafico(item.get("score_coste_burbuja", 50)) for item in herramientas_list]
            scores_valor = [limpiar_y_escalar_grafico(item.get("score_valor_burbuja", 70)) for item in herramientas_list]

            # Construimos un gráfico de barras emparejadas para evitar los fallos de dimensiones
            fig_compare = go.Figure()
            fig_compare.add_trace(go.Bar(
                name='Coste de Adquisición',
                x=nombres, y=scores_coste,
                marker_color='rgb(231, 76, 60)',
                hoverinfo="y"
            ))
            fig_compare.add_trace(go.Bar(
                name='Valor / Potencia Técnica',
                x=nombres, y=scores_valor,
                marker_color='rgb(41, 128, 185)',
                hoverinfo="y"
            ))

            fig_compare.update_layout(
                barmode='group',
                height=300,
                margin=dict(l=40, r=20, t=10, b=30),
                plot_bgcolor='white',
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                yaxis=dict(title="Índice Relativo (0-100)", gridcolor="WhiteSmoke", range=[0, 105])
            )
            st.plotly_chart(fig_compare, use_container_width=True)
        else:
            st.warning("No se encontraron registros indexados para mapear el gráfico comparativo.")

    with col_text:
        st.subheader("📋 Dictamen de Selección y Procurement Tecnológico")
        st.info(data.get("dictamen_evaluacion_procurement", "Análisis de adquisiciones completado."))

    # Renderizado de la Tabla Comparativa Industrial Solicitada
    st.markdown("---")
    st.subheader("📋 Matriz Detallada de Prescripción de Herramientas")
    st.markdown("Análisis pericial pormenorizado de soluciones adaptadas por capas operacionales:")

    if herramientas_list:
        # Construcción dinámica de la tabla utilizando Markdown nativo limpio para la interfaz de Streamlit
        markdown_table = [
            "| Capa / Necesidad Operativa | Herramienta Recomendada | Ventajas Competitivas | Inconvenientes / Barreras | Costes Estimados Indicativos |",
            "| :--- | :--- | :--- | :--- | :--- |"
        ]
        
        for item in herramientas_list:
            necesidad = item.get("necesidad", "N/A").replace("|", "-")
            software = item.get("herramienta_recomendada", "N/A").replace("|", "-")
            pros = item.get("ventajas", "N/A").replace("|", "-")
            cons = item.get("inconvenientes", "N/A").replace("|", "-")
            precio = item.get("costes_aproximados", "N/A").replace("|", "-")
            
            markdown_table.append(f"| **{necesidad}** | `{software}` | {pros} | {cons} | *{precio}* |")
            
        st.markdown("\n".join(markdown_table), unsafe_allow_html=True)
    else:
        st.warning("La matriz comparativa de componentes no pudo ser extraída del JSON.")

    # Exportación de la matriz comparativa de software para Comités de Compras o CTOs
    st.markdown("---")
    st.download_button(
        "📥 Exportar Matriz Completa de Recomendación de Software (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="matriz_recomendacion_herramientas_automatizacion.json",
        mime="application/json"
    )