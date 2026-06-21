# =========================================================================
# 📈⛓️ MAPEADOR DE CADENAS DE VALOR DE EXTREMO A EXTREMO (VSM)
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
    page_title="Value Stream Mapping Automation Analyst",
    page_icon="📈",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Rigor analítico extremo para cálculos de tiempos, cuellos de botella y métricas Lean
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el mapeador de cadena de valor.")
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
# PROMPT DE INGENIERÍA DE PROCESOS Y AUTOMATIZACIÓN DE MAPAS DE VALOR
# =========================================================================

PROMPT = """Actúas como un Consultor Principal de Lean Six Sigma, Arquitecto de Cadena de Suministro y Experto en Operaciones Empresariales. Tu tarea exclusiva es unificar la documentación fragmentada de múltiples silos empresariales provista para generar un Mapa consolidado del Flujo de Valor (Value Stream Map - VSM) de extremo a extremo, calculando los tiempos de ciclo totales e ineficiencias del proceso.

Debes analizar y calcular los tiempos de procesamiento en horas.
Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_vsm_consolidado: "Diagnóstico operativo pericial. Describe cómo viaja el valor a través de los silos (Ventas, Almacén, Postventa, etc.), identificando de forma explícita dónde ocurren los mayores estancamientos de inventario, colas de espera o retrabajos."

2. metricas_vsm_globales_horas: {{
    "total_lead_time_horas": 0.0,
    "total_valor_anadido_horas": 0.0,
    "eficiencia_ciclo_proceso_porcentaje": 0.0
   }}

3. desglose_etapas_flujo_valor: [
    {{
      "etapa_silo": "Nombre de la Etapa / Silo responsable (ej. Ventas, Almacén)",
      "tiempo_valor_anadido_horas": 0.0,
      "tiempo_espera_no_valor_horas": 0.0,
      "descripcion_desperdicio": "Descripción del desperdicio (Muda) detectado en esta fase particular (ej. esperas de firma, colas de transporte, transcripción manual)."
    }}
   ]

4. plan_de_accion_y_estrategia_lean: [
    "Acción 1: Propuesta concreta para eliminar desperdicios mediante automatización o IA",
    "Acción 2: Propuesta técnica para reducir el Lead Time no productivo"
   ]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_vsm_consolidado": "...",
  "metricas_vsm_globales_horas": {{
    "total_lead_time_horas": 0.0,
    "total_valor_anadido_horas": 0.0,
    "eficiencia_ciclo_proceso_porcentaje": 0.0
  }},
  "desglose_etapas_flujo_valor": [
    {{
      "etapa_silo": "...",
      "tiempo_valor_anadido_horas": 0.0,
      "tiempo_espera_no_valor_horas": 0.0,
      "descripcion_desperdicio": "..."
    }}
  ],
  "plan_de_accion_y_estrategia_lean": ["...", "..."]
}}

DOCUMENTACIÓN FRAGMENTADA DE LOS SILOS:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("📈⛓️ Mapeador Automático de Cadenas de Valor de Extremo a Extremo")
st.markdown("""
Esta plataforma de **Ingeniería Lean Six Sigma, Análisis de Procesos Operativos y Optimización del Flujo de Valor (VSM)** asiste a Directores de Operaciones, Ingenieros de Procesos, COOs y Consultores de Transformación.
Su motor unifica registros fragmentados de diversos departamentos para **consolidar la cadena de valor, aislar cuellos de botella y calcular matemáticamente la Eficiencia del Ciclo de Proceso**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Ingesta de Documentación de Silos Organizacionales")
    text_input = st.text_area(
        "Pega aquí los informes, correos o descripciones operativas de los silos involucrados (Ventas, Logística, Almacén, Soporte, etc.):",
        height=180,
        placeholder="Ej: [SILO VENTAS]: El comercial tarda 2 horas en registrar el pedido y configurar el presupuesto. Sin embargo, el contrato queda en cola esperando aprobación del director financiero un promedio de 24 horas hábiles. [SILO ALMACÉN]: Al recibir el contrato aprobado, el operario tarda 30 minutos (0.5h) en preparar el paquete físico, pero el envío queda estancado en la dársena de carga unas 48 horas debido a la falta de coordinación con la transportista..."
    )
    
    st.markdown("**Calibración de la Sensibilidad de Simulación Operativa:**")
    variabilidad_proceso = st.slider(
        "Factor de Impacto por Variabilidad y Retrabajos (Desperdicio):",
        0, 100, 50,
        help="Ajustar hacia 0 asume un escenario ideal lineal de baja fricción. Ajustar hacia 100 infla de manera predictiva los tiempos de espera simulando escenarios de alta fricción, colas masivas, cuellos de botella logísticos o auditorías redundantes de calidad manual."
    )
    
    run = st.button("🚀 Consolidar Cadena de Valor (VSM)")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Fricción Multidepartamental en Cadena de Suministro y Distribución):**")
    st.info("""«REGISTROS FRAGMENTADOS - PROCESO DE DISTRIBUCIÓN DE REPUESTOS:
- REPORTES DE VENTAS Y FACTURACIÓN: Procesamos la solicitud del cliente en 1 hora, pero debido a la conciliación manual de cobros, el pedido espera en el ERP un promedio de 16 horas antes de emitir la orden de preparación.

- ANÁLISIS DE OPERACIONES DE ALMACÉN: El picker localiza y empaqueta los repuestos en 1.5 horas utilizando códigos de barra. El inventario terminado se traslada a la zona de expedición, donde experimenta un tiempo muerto muerto de 32 horas en espera de la recogida logística del partner externo.

- LOGÍSTICA DE ENTREGA Y POSTVENTA: El transporte en carretera consume 4 horas de tránsito directo. Al llegar a destino, el proceso de firma y desembalaje toma 1 hora, pero si el albarán viene corrupto o ilegible, se genera un tiempo de validación burocrática adicional de 12 horas en backoffice.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Desfragmentando datos departamentales, calculando Lead Times predictivos y modelando la línea de tiempo Lean..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al consolidar la cadena de valor (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Mapeo de Flujo de Valor de Extremo a Extremo Concluido Exitosamente")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    metricas = data.get("metricas_vsm_globales_horas", data.get("metricas_vsm_globales", {}))
    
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

    val_lead_time = limpiar_y_escalar_grafico(metricas.get("total_lead_time_horas"))
    val_va_time = limpiar_y_escalar_grafico(metricas.get("total_valor_anadido_horas"))
    val_efficiency = limpiar_y_escalar_grafico(metricas.get("eficiencia_ciclo_proceso_porcentaje"))

    # Ajuste predictivo ex-ante basado en el slider de variabilidad y colas
    if variabilidad_proceso != 50:
        factor_ajuste = (variabilidad_proceso - 50) / 100.0
        if factor_ajuste > 0:  # Mayor fricción operativa: aumenta el lead time no productivo (desperdicio)
            tiempo_nva = val_lead_time - val_va_time
            tiempo_nva_inflado = tiempo_nva + (tiempo_nva * factor_ajuste * 1.5)
            val_lead_time = val_va_time + tiempo_nva_inflado
        else:  # Optimización simulada: se reducen las esperas
            tiempo_nva = val_lead_time - val_va_time
            tiempo_nva_reducido = max(0.0, tiempo_nva - (tiempo_nva * abs(factor_ajuste) * 0.8))
            val_lead_time = val_va_time + tiempo_nva_reducido
        
        # Recalcular métrica de eficiencia Lean (PCE % = VA / Lead Time)
        if val_lead_time > 0:
            val_efficiency = (val_va_time / val_lead_time) * 100.0

    # Renderizado de KPIs Lean Industriales
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Lead Time Total del Proceso", 
            value=f"{val_lead_time:.1f} hrs",
            delta="Espera Crítica / Cuello de Botella" if val_lead_time > 24 else "Ciclo Ágil",
            delta_color="inverse" if val_lead_time > 24 else "normal",
            help="Tiempo total transcurrido desde que se origina el requerimiento inicial hasta la entrega final al cliente (incluye esperas)."
        )
    with c2:
        st.metric(
            label="Tiempo de Valor Añadido (VA)", 
            value=f"{val_va_time:.1f} hrs",
            delta="Trabajo Productivo Puro",
            help="Tiempo neto que los operarios o sistemas dedican a transformar de verdad el producto/servicio por el que el cliente paga."
        )
    with c3:
        st.metric(
            label="Eficiencia del Ciclo del Proceso (PCE)", 
            value=f"{val_efficiency:.2f}%",
            delta="Proceso Altamente Optimizado" if val_efficiency > 15 else "Desperdicio Masivo Latente",
            delta_color="normal" if val_efficiency > 15 else "inverse",
            help="Indicador Lean clave (Process Cycle Efficiency). En entornos tradicionales no optimizados suele ser inferior al 10%."
        )

    st.markdown("---")

    # Distribución de la Interfaz: Gráfico Desglose VA vs NVA por Etapa frente a Diagnóstico Consolidado
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Línea de Tiempo del Flujo: Valor Añadido vs Tiempos Muertos")
        
        etapas_list = data.get("desglose_etapas_flujo_valor", [])
        
        if etapas_list:
            nombres_etapas = [item.get("etapa_silo", f"Fase {i}") for i, item in enumerate(etapas_list)]
            tiempos_va = [limpiar_y_escalar_grafico(item.get("tiempo_valor_anadido_horas")) for item in etapas_list]
            tiempos_nva = [limpiar_y_escalar_grafico(item.get("tiempo_espera_no_valor_horas")) for item in etapas_list]

            # Si el usuario modificó el slider, escalamos proporcionalmente los bloques de retraso para consistencia visual
            if variabilidad_proceso != 50 and val_lead_time > 0:
                factor_escala = (val_lead_time - val_va_time) / max(0.1, sum(tiempos_nva))
                tiempos_nva = [t * factor_escala for t in tiempos_nva]

            # Construcción de gráfico de barras apiladas robusto para el modelo Lean
            fig_vsm = go.Figure()
            fig_vsm.add_trace(go.Bar(
                name='Tiempo Valor Añadido (VA)',
                x=nombres_etapas, y=tiempos_va,
                marker_color='#2ecc71',
                hoverinfo="y"
            ))
            fig_vsm.add_trace(go.Bar(
                name='Tiempo de Espera / Desperdicio (NVA)',
                x=nombres_etapas, y=tiempos_nva,
                marker_color='#e74c3c',
                hoverinfo="y"
            ))

            fig_vsm.update_layout(
                barmode='stack',
                height=290,
                margin=dict(l=40, r=20, t=10, b=30),
                plot_bgcolor='white',
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
                yaxis=dict(title="Duración en Horas", gridcolor="WhiteSmoke")
            )
            st.plotly_chart(fig_vsm, use_container_width=True)
        else:
            st.warning("No se pudieron extraer datos estruturados para confeccionar la gráfica del flujo.")

    with col_text:
        st.subheader("📋 Diagnóstico de la Cadena de Valor Desfragmentada")
        st.info(data.get("dictamen_vsm_consolidado"))

    # Matriz detallada de desperdicios por Silo Organizacional
    st.markdown("---")
    st.subheader("🧱 Radiografía de Desperdicios e Ineficiencias de Silos")
    
    if etapas_list:
        cols_etapas = st.columns(len(etapas_list))
        for idx, item in enumerate(etapas_list):
            with cols_etapas[idx]:
                t_va = limpiar_y_escalar_grafico(item.get("tiempo_valor_anadido_horas"))
                t_nva = limpiar_y_escalar_grafico(item.get("tiempo_espera_no_valor_horas"))
                total_fase = t_va + t_nva
                eficiencia_fase = (t_va / total_fase * 100) if total_fase > 0 else 0
                
                st.markdown(f"""
                <div style="border: 1px solid #e1e8ed; border-top: 4px solid #34495e; padding: 12px; border-radius: 5px; min-height: 200px; background-color: #fafbfc;">
                    <h5 style="color:#2c3e50; margin:0 0 4px 0;">🏢 {item.get('etapa_silo', 'Silo Evaluado')}</h5>
                    <p style="color:#7f8c8d; font-size:12px; margin:0 0 8px 0; line-height:1.3;">{item.get('descripcion_desperdicio', 'Procesando datos...')}</p>
                    <div style="font-size:12px; margin-bottom: 4px;">🟩 <b>VA:</b> {t_va:.1f}h | 🟥 <b>NVA:</b> {t_nva:.1f}h</div>
                    <span style="background-color:#ebf5fb; color:#2980b9; font-size:11px; padding:2px 6px; border-radius:10px; font-weight:bold;">Eficiencia: {eficiencia_fase:.1f}%</span>
                </div>
                """, unsafe_allow_html=True)

    # Plan de acción y estrategias Lean de mejora continua
    st.markdown("---")
    st.subheader("🚀 Plan de Acción e Iniciativas Kaizen Recomendadas")
    st.markdown("Iniciativas técnicas prioritarias para disolver los cuellos de botella mediante hiperautomatización y orquestación inteligente:")
    for accion in data.get("plan_de_accion_y_estrategia_lean", []):
        st.markdown(f"🎯 **{accion}**")

    # Exportación del reporte VSM para Directores de Operaciones, Plant Managers o Black Belts de Lean
    st.markdown("---")
    st.download_button(
        "📥 Exportar Análisis de Mapeo de Cadena de Valor End-to-End (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="mapeo_cadena_valor_vsm_automatizado.json",
        mime="application/json"
    )