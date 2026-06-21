# =========================================================================
# 🧬🔮 GENERADOR PREDICTIVO DE ESCENARIOS DE REINGENIERÍA (WHAT-IF)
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
    page_title="What-If Process Simulator & Swarm Agent Environment",
    page_icon="🧬",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Consistencia y estabilidad analítica estricta para simulaciones numéricas
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el simulador de reingeniería.")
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
# PROMPT DE SIMULACIÓN MULTI-AGENTE DE ARQUITECTURA EMPRESARIAL
# =========================================================================

PROMPT = """Actúas como un Director de Ingeniería de Procesos y un Sistema de Enjambre Multi-Agente Avanzado de Simulación Dinámica. Tu tarea es procesar el proceso de negocio actual ("As-Is") y la alteración estructural propuesta ("What-If") para modelar numéricamente el impacto sistémico del cambio.

Debes simular el comportamiento de 3 agentes autónomos internos:
- Agente Financiero (Costes/OPEX)
- Agente de Operaciones (Velocidad de entrega / Rendimiento)
- Agente de Cumplimiento (Riesgos / Exposición Regulatoria)

Calcula de forma predictiva una puntuación de salud analítica de 0 a 100 para las tres dimensiones básicas tanto para el escenario "As-Is" (Actual) como para el "To-Be" (Futuro Proyectado tras el cambio).
- Índice de Eficiencia de Costes (0-100: mayor es más barato/eficiente)
- Índice de Velocidad de Entrega (0-100: mayor es más rápido/ágil)
- Índice de Mitigación de Riesgos (0-100: mayor es más seguro/menos expuesto)

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_simulacion_enjambre: "Resumen pericial integrado de la simulación. Describe el comportamiento del proceso al retirar o alterar el nodo, justificando de forma científica el balance neto de ganancias frente a la degradación de salvaguardas."

2. metricas_simulacion_radar: {{
    "as_is": {{
      "eficiencia_costes": 0.0,
      "velocidad_entrega": 0.0,
      "mitigacion_riesgos": 0.0
    }},
    "to_be": {{
      "eficiencia_costes": 0.0,
      "velocidad_entrega": 0.0,
      "mitigacion_riesgos": 0.0
    }}
   }}

3. debate_sistemico_agentes: {{
    "objecion_agente_riesgo": "Argumento de riesgo cuantitativo de fraude, calidad o cumplimiento regulatorio al aplicar este cambio.",
    "defensa_agente_operaciones": "Contraargumento de agilidad, eliminación de burocracia y optimización de flujos de valor."
   }}

4. conclusiones_arquitectura_y_salvaguardas: [
    "Salvaguarda 1: Propuesta técnica/automatización para compensar el incremento de riesgo detectado",
    "Salvaguarda 2: Punto de control automatizado recomendado"
   ]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_simulacion_enjambre": "...",
  "metricas_simulacion_radar": {{
    "as_is": {{ "eficiencia_costes": 0.0, "velocidad_entrega": 0.0, "mitigacion_riesgos": 0.0 }},
    "to_be": {{ "eficiencia_costes": 0.0, "velocidad_entrega": 0.0, "mitigacion_riesgos": 0.0 }}
  }},
  "debate_sistemico_agentes": {{
    "objecion_agente_riesgo": "...",
    "defensa_agente_operaciones": "..."
  }},
  "conclusiones_arquitectura_y_salvaguardas": ["...", "..."]
}}

PROCESO ACTUAL (As-Is):
{as_is_text}

CAMBIO ESTRUCTURAL PROPUESTO (What-If):
{what_if_text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🧬🔮 Generador Predictivo de Escenarios de Reingeniería (What-If)")
st.markdown("""
Esta plataforma de **Simulación Basada en Enjambres de Agentes, Reingeniería de Procesos (BPR) y Gestión del Riesgo Operativo** asiste a Diseñadores Organizacionales, Comités de Riesgo y Enterprise Architects.
El motor ejecuta una simulación dinámica multi-agente para **predecir el impacto en costes, velocidad y control regulatorio al destruir o rediseñar nodos en la arquitectura empresarial**.
""")

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📋 Proceso Operativo Original (As-Is)")
    as_is_input = st.text_area(
        "Describe detalladamente el flujo de trabajo actual, incluyendo los puntos de control y validación:",
        height=140,
        placeholder="Ej: En el proceso de compras corporativas, toda orden superior a 5.000€ pasa por una auditoría manual exhaustiva donde un analista de riesgos verifica el balance de cuentas del proveedor en PDFs y contrasta presupuestos antiguos. Este paso consume 5 días laborables por solicitud y cuesta miles de euros en horas/hombre, pero evita fraudes e inconsistencias contractuales..."
    )

with col_right:
    st.subheader("⚡ Alteración Estructural Propuesta (What-If)")
    what_if_input = st.text_area(
        "Describe el cambio drástico, eliminación de paso o reingeniería que deseas simular en el sistema:",
        height=140,
        placeholder="Ej: Eliminar completamente el paso de auditoría manual humana para órdenes de compras de hasta 50.000€, aprobándolas de forma directa mediante reglas automatizadas e ingresándolas inmediatamente al ERP de contabilidad."
    )

st.markdown(" ")
st.markdown("**Calibración de la Tolerancia al Estrés Operativo:**")
estres_slider = st.slider(
    "Intensidad de Carga Operativa Simulada (Volumen de Estrés del Sistema):",
    0, 100, 50,
    help="Ajustar hacia 0 simula un volumen bajo donde los riesgos latentes rara vez se materializan. Ajustar hacia 100 inyecta ráfagas masivas de transacciones, forzando al modelo a predecir fallos catastróficos, fugas financieras de fraude o cuellos de botella por acumulación de errores."
)

run = st.button("🔮 Lanzar Enjambre y Simular Escenario")

st.markdown("---")

"""EjemploA: PROCESO ACTUAL: Cuentas por Pagar e Ingesta de Facturas de Proveedores de TI. 
Cuando un proveedor internacional emite una factura por servicios de infraestructura cloud o licencias de software (un promedio de 250 facturas al mes), el documento PDF pasa por una mesa de control manual. Dos analistas de cumplimiento senior revisan línea por línea: contrastan el identificador fiscal en el registro mercantil, validan que el importe coincida exactamente con la orden de compra original en SAP y verifican manualmente que el número de cuenta bancaria de destino no haya sido alterado en el PDF para evitar ataques de Man-in-the-Middle o fraude de redirección de pagos. Este nodo de auditoría manual garantiza un riesgo de fraude cercano a cero, pero genera un cuello de botella masivo: el tiempo de aprobación promedio por factura es de 7 días laborables, lo que retrasa los pagos y causa recargos por mora de hasta un 3% con ciertos proveedores críticos.
EjemploB: CAMBIO ESTRUCTURAL: Eliminación completa de la mesa de control humana para todas las facturas recurrentes de proveedores tecnológicos de confianza cuyo importe sea inferior a 15.000€. En su lugar, el PDF se procesará mediante un script básico de extracción de texto y se inyectará de forma automática y directa en el ERP contable, autorizando la transferencia bancaria en menos de 10 minutos de forma totalmente desatendida.
"""

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and as_is_input and what_if_input:
    with st.spinner("Inicializando enjambre de agentes, ejecutando iteraciones predictivas de riesgo y compilando matrices de impacto..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(as_is_text=as_is_input, what_if_text=what_if_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al compilar el entorno dinámico de simulación (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Simulación Basada en Agentes Concluida. Modelo de Impacto Generado.")

    # =========================================================================
    # EXTRACCIÓN Y PROCESAMIENTO NUMÉRICO DE ESCALAS (RADAR)
    # =========================================================================
    radar_data = data.get("metricas_simulacion_radar", {})
    as_is_metrics = radar_data.get("as_is", {})
    to_be_metrics = radar_data.get("to_be", {})

    def limpiar_metrica(valor):
        try:
            return float(str(valor).replace("%", "").strip())
        except (ValueError, TypeError):
            return 50.0

    asis_coste = limpiar_metrica(as_is_metrics.get("eficiencia_costes"))
    asis_velo = limpiar_metrica(as_is_metrics.get("velocidad_entrega"))
    asis_ries = limpiar_metrica(as_is_metrics.get("mitigacion_riesgos"))

    tobe_coste = limpiar_metrica(to_be_metrics.get("eficiencia_costes"))
    tobe_velo = limpiar_metrica(to_be_metrics.get("velocidad_entrega"))
    tobe_ries = limpiar_metrica(to_be_metrics.get("mitigacion_riesgos"))

    # Ajuste adaptativo basado en el slider de estrés del sistema
    if estres_slider != 50:
        factor_estres = (estres_slider - 50) / 100.0
        if factor_estres > 0:  # A mayor estrés, el escenario To-Be degradado sufre mayor caída en mitigación de riesgo
            tobe_ries = max(0.0, min(100.0, tobe_ries - (tobe_ries * factor_estres * 1.6)))
            tobe_coste = max(0.0, min(100.0, tobe_coste - (tobe_coste * factor_estres * 0.4)))
        else:  # Entorno controlado, se amortigua el impacto en riesgo
            tobe_ries = max(0.0, min(100.0, tobe_ries + (asis_ries * abs(factor_estres) * 0.5)))

    # Cálculo analítico de Deltas para KPIs directos
    delta_coste = tobe_coste - asis_coste
    delta_velo = tobe_velo - asis_velo
    delta_ries = tobe_ries - asis_ries

    # Renderizado de KPIs de Variación Estructural
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Variación Eficiencia de Costes", 
            value=f"{tobe_coste:.1f} pts",
            delta=f"{delta_coste:+.1f} pts (To-Be)" if delta_coste != 0 else "Sin cambios",
            help="Puntuación predictiva de rentabilidad. Un delta positivo refleja ahorro neto en OPEX o liberación de recursos."
        )
    with c2:
        st.metric(
            label="Variación Velocidad de Entrega", 
            value=f"{tobe_velo:.1f} pts",
            delta=f"{delta_velo:+.1f} pts (To-Be)" if delta_velo != 0 else "Sin cambios",
            help="Puntuación de agilidad temporal. Muestra la aceleración del flujo de extremo a extremo al alterar el proceso."
        )
    with c3:
        st.metric(
            label="Variación Mitigación de Riesgos", 
            value=f"{tobe_ries:.1f} pts",
            delta=f"{delta_ries:+.1f} pts (To-Be)" if delta_ries != 0 else "Sin cambios",
            delta_color="normal" if delta_ries >= 0 else "inverse",
            help="Índice de seguridad regulatoria y operativa. Un valor decreciente advierte de la apertura de brechas críticas de control."
        )

    st.markdown("---")

    # Distribución de Interfaz: Gráfico de Radar Cruzado vs Dictamen del Enjambre
    col_chart, col_text = st.columns([1.1, 0.9])

    with col_chart:
        st.subheader("📊 Matriz de Impacto Tridimensional: As-Is vs To-Be")
        
        # Categorías del gráfico de radar
        categories = ['Eficiencia Costes', 'Velocidad Entrega', 'Mitigación Riesgos']
        
        # Para cerrar el trazado del gráfico de radar en Plotly, duplicamos el primer elemento al final
        categories_closed = categories + [categories[0]]
        asis_values_closed = [asis_coste, asis_velo, asis_ries, asis_coste]
        tobe_values_closed = [tobe_coste, tobe_velo, tobe_ries, tobe_coste]

        fig_radar = go.Figure()

        # Trazado del escenario As-Is (Original)
        fig_radar.add_trace(go.Scatterpolar(
            r=asis_values_closed,
            theta=categories_closed,
            fill='toself',
            fillcolor='rgba(52, 152, 219, 0.2)',
            name='Escenario As-Is (Original)',
            line=dict(color='#3498db', width=2)
        ))

        # Trazado del escenario To-Be (Reingeniería)
        fig_radar.add_trace(go.Scatterpolar(
            r=tobe_values_closed,
            theta=categories_closed,
            fill='toself',
            fillcolor='rgba(231, 76, 60, 0.2)',
            name='Escenario To-Be (Simulado)',
            line=dict(color='#e74c3c', width=2)
        ))

        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 105], gridcolor="Gainsboro"),
                angularaxis=dict(gridcolor="Gainsboro")
            ),
            showlegend=True,
            height=320,
            margin=dict(l=40, r=40, t=20, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen de Simulación Sistémica")
        st.info(data.get("dictamen_simulacion_enjambre"))

    # El Debate de los Agentes Autónomos (Análisis de Trade-Off)
    st.markdown("---")
    st.subheader("🤖 Debate de Simulación Híbrida: Trade-Off Técnico")
    debate = data.get("debate_sistemico_agentes", {})
    
    cd1, cd2 = st.columns(2)
    with cd1:
        st.markdown("""
        <div style="border-left: 4px solid #e74c3c; padding-left: 15px; background-color: #fdf2f2; padding-top: 10px; padding-bottom: 10px; border-radius: 0 5px 5px 0;">
            <h5 style="color:#c0392b; margin:0 0 5px 0;">⚠️ Objeción del Agente de Riesgo y Cumplimiento</h5>
            <p style="color:#2c3e50; font-size:13.5px; margin:0; line-height:1.4;">""" + debate.get("objecion_agente_riesgo", "Sin objeciones.") + """</p>
        </div>
        """, unsafe_allow_html=True)
        
    with cd2:
        st.markdown("""
        <div style="border-left: 4px solid #2ecc71; padding-left: 15px; background-color: #f4fbf7; padding-top: 10px; padding-bottom: 10px; border-radius: 0 5px 5px 0;">
            <h5 style="color:#27ae60; margin:0 0 5px 0;">⚡ Defensa del Agente de Operaciones y Agilidad</h5>
            <p style="color:#2c3e50; font-size:13.5px; margin:0; line-height:1.4;">""" + debate.get("defensa_agente_operaciones", "Sin defensa explícita.") + """</p>
        </div>
        """, unsafe_allow_html=True)

    # Conclusiones de arquitectura y contramedidas recomendadas
    st.markdown("---")
    st.subheader("🛡️ Recomendaciones de Rediseño y Contramedidas Tecnológicas")
    st.markdown("Arquitectura de contención e indicadores automáticos recomendados por el enjambre para viabilizar el escenario:")
    for salvaguarda in data.get("conclusiones_arquitectura_y_salvaguardas", []):
        st.markdown(f"🔒 **{salvaguarda}**")

    # Exportación completa del escenario simulado para Comités de Procesos o CIOs
    st.markdown("---")
    st.download_button(
        "📥 Exportar Modelo Analítico de Simulación What-If (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="simulacion_what_if_reingenieria_procesos.json",
        mime="application/json"
    )