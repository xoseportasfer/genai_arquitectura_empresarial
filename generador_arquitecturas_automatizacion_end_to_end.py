# =========================================================================
# 🕸️⚡ GENERADOR DE ARQUITECTURAS DE AUTOMATIZACIÓN END-TO-END
# =========================================================================

import streamlit as st
import json
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import plotly.figure_factory as ff
import plotly.graph_objects as go

# =========================================================================
# CONFIGURACIÓN DE LA PÁGINA
# =========================================================================

load_dotenv()

st.set_page_config(
    page_title="End-to-End Enterprise Automation & Orchestration Architect",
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
        temperature=0.01  # Rigor topológico absoluto para el diseño de integración de sistemas corporativos
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el orquestador e2e.")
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
# PROMPT DE DISEÑO TOPOLÓGICO Y ORQUESTACIÓN ENTERPRISE INTEGRATION
# =========================================================================

PROMPT = """Actúas como un Arquitecto de Sistemas Distribuidos Principal y Especialista en Patrones de Integración Empresarial (EIP). Tu tarea exclusiva es procesar una necesidad corporativa compleja para diseñar una arquitectura de automatización desacoplada de extremo a extremo (End-to-End) que integre plataformas de nube, agentes de IA, colas de mensajería, bases de datos y sistemas core (ERP/CRM).

Debes evaluar y modelar el comportamiento del sistema bajo tres indicadores de infraestructura:
1. Nivel de Desacoplamiento y Resiliencia (Puntuación de 0 a 100. Capacidad de la arquitectura para soportar caídas de sistemas legacy mediante colas de mensajes asíncronas, reintentos con backoff exponencial y dead-letter queues).
2. Densidad de Orquestación Inteligente (Puntuación de 0 a 100. Uso de motores de estado complejos como Camunda, AWS Step Functions o frameworks multi-agente como LangGraph para dirigir flujos no lineales y de larga duración).
3. Eficiencia y Concurrencia de Datos (Puntuación de 0 a 100. Capacidad del canal de procesar transacciones en tiempo real o streaming frente al uso de procesos batch tradicionales sin degradar el rendimiento).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_topologico_e2e: "Exposición de motivos arquitectónicos. Describe el flujo del dato desde la capa de ingesta hasta el almacenamiento final, detallando cómo se mitigan los cuellos de botella técnicos, cómo conviven los sistemas síncronos/asíncronos y la estrategia de control de estado."

2. matriz_metricas_infraestructura_porcentaje: {{
    "desacoplamiento_resiliencia": 0.0,
    "orquestacion_inteligente": 0.0,
    "concurrencia_rendimiento": 0.0
   }}

3. topologia_de_componentes_tecnologicos: {{
    "capa_ingesta_eventos": "Middleware de mensajería o API Gateway recomendado (ej. Kafka, RabbitMQ, Azure API Mgmt)",
    "orquestador_core_y_logica": "Ecosistema principal de control (ej. AWS Step Functions, Camunda, LangGraph)",
    "capa_computo_y_datos": "Dónde corre la infraestructura y se consolidan los registros (ej. Kubernetes, Azure Logic Apps, PostgreSQL, ERP API Connectors)"
   }}

4. pipeline_secuencial_flujo_datos: [
    {{"fase": "Capa 1: Ingesta", "descripcion": "Detalle técnico de la recepción del evento o trigger", "duracion_proporcional": 20}},
    {{"fase": "Capa 2: Orquestación", "descripcion": "Detalle de las validaciones, llamadas a LLMs o enrutamiento", "duracion_proporcional": 50}},
    {{"fase": "Capa 3: Persistencia", "descripcion": "Detalle técnico del asiento en bases de datos o sincronización ERP/CRM", "duracion_proporcional": 30}}
   ]

5. estrategia_tolerancia_fallos_y_seguridad: "Medidas específicas de control de excepciones (ej. circuitos abiertos/Circuit Breakers, compensación de transacciones bajo patrón Saga, cifrado de payloads mTLS o tokens OAuth2)."

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_topologico_e2e": "...",
  "matriz_metricas_infraestructura_porcentaje": {{
    "desacoplamiento_resiliencia": 0.0,
    "orquestacion_inteligente": 0.0,
    "concurrencia_rendimiento": 0.0
  }},
  "topologia_de_componentes_tecnologicos": {{
    "capa_ingesta_eventos": "...",
    "orquestador_core_y_logica": "...",
    "capa_computo_y_datos": "..."
  }},
  "pipeline_secuencial_flujo_datos": [
    {{
      "fase": "...",
      "descripcion": "...",
      "duracion_proporcional": 0
    }}
  ],
  "estrategia_tolerancia_fallos_y_seguridad": "..."
}}

NECESIDAD DE AUTOMATIZACIÓN EMPRESARIAL REQUERIDA:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🕸️⚡ Generador de Arquitecturas de Automatización End-to-End")
st.markdown("""
Esta plataforma de **Ingeniería de Sistemas Distribuidos, Integración de Sistemas Corporativos e Infraestructura Cloud** asiste a Enterprise Architects, Líderes de DevOps/Plataforma, SREs y Directores de Tecnología (CTOs).
Su motor avanzado de NLP deconstruye requerimientos complejos de negocio para **diseñar planos técnicos desacoplados, seleccionar middleware de mensajería y estructurar flujos lógicos orientados a eventos**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Requerimientos Técnicos y Sistemas Involucrados")
    text_input = st.text_area(
        "Introduce la descripción de la automatización multi-sistema requerida (especificando si interactúa con ERPs, bases de datos o agentes de IA):",
        height=180,
        placeholder="Ej: Necesitamos automatizar el aprovisionamiento de cuentas corporativas e integración con SAP de nuevos clientes. El trigger se origina en Salesforce, pero antes de guardar en SAP, un agente de IA debe validar los antecedentes regulatorios en PDFs en la nube. Si el análisis es correcto, se crean bases de datos aisladas en AWS, se envía un mensaje a RabbitMQ para alertar a facturación y se actualiza el ERP local..."
    )
    
    st.markdown("**Calibración de la Naturaleza de la Carga (Workload Profile):**")
    tipo_orquestacion = st.slider(
        "Prioridad de Arquitectura (Orientación a Eventos / Estado):",
        0, 100, 50,
        help="Ajustar hacia 0 optimiza el diseño para flujos altamente transaccionales e impulsados por eventos síncronos/asíncronos puros (Kafka, colas, AMQP). Ajustar hacia 100 inclina la solución hacia flujos de estado estructurados de larga duración controlados por motores de BPM/BPMN o grafos lógicos (Camunda, LangGraph)."
    )
    
    run = st.button("🚀 Modelar Arquitectura E2E")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Procesamiento Concurrente y Agente IA en Cadena de Suministro):**")
    st.info("""«REQUERIMIENTO DE ARQUITECTURA MULTI-CLOUD - LOGÍSTICA DE INVENTARIO:
- ENTRADA: Se reciben ráfagas masivas de telemetría de stock (100 eventos/segundo) procedentes de dispositivos IoT en almacenes globales mediante Webhooks.

- COMPORTAMIENTO ESPERADO: Los eventos deben ingerirse sin pérdida de datos. Cada evento debe ser validado por un clúster de Agentes de IA autónomos (LangGraph) para predecir roturas de inventario comparando los históricos alojados en un CRM Oracle. Si se detecta riesgo crítico, se debe orquestar una orden de compra transaccional en un ERP SAP on-premise heredado que tarda hasta 30 segundos en responder, notificar inmediatamente por canales internos y actualizar un clúster elástico en Kubernetes.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Compilando patrones de diseño empresarial, estructurando topologías elásticas de Kubernetes y trazando pipelines de mensajería..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al renderizar los planos topológicos (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Plano de Arquitectura de Sistemas Distribuidos y Automatización Concluido con Éxito")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_metricas_infraestructura_porcentaje", data.get("matriz_metricas_infraestructura", data))
    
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

    val_desacople = limpiar_y_escalar_grafico(matriz.get("desacoplamiento_resiliencia"))
    val_orquestacion = limpiar_y_escalar_grafico(matriz.get("orquestacion_inteligente"))
    val_rendimiento = limpiar_y_escalar_grafico(matriz.get("concurrencia_rendimiento"))

    # Ajuste dinámico de infraestructura basado en el slider de tipo de carga
    if tipo_orquestacion != 50:
        factor_ajuste = (tipo_orquestacion - 50) / 100.0
        if factor_ajuste > 0:  # Inclinación a Motores de Estado Complejos
            val_orquestacion = max(0.0, min(100.0, val_orquestacion + (val_orquestacion * factor_ajuste * 1.4)))
            val_rendimiento = max(0.0, min(100.0, val_rendimiento - (val_rendimiento * factor_ajuste * 0.3)))
        else:  # Inclinación a Event-Driven Puro / Alta Concurrencia
            val_rendimiento = max(0.0, min(100.0, val_rendimiento + (val_rendimiento * abs(factor_ajuste) * 1.5)))
            val_desacople = max(0.0, min(100.0, val_desacople + (val_desacople * abs(factor_ajuste))))

    # Renderizado de KPIs de Infraestructura Corporativa
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Desacoplamiento y Resiliencia", 
            value=f"{val_desacople:.1f}%",
            delta="Aislamiento Seguro (Asíncrono)" if val_desacople > 60 else "Acoplamiento Crítico",
            delta_color="normal" if val_desacople > 60 else "inverse",
            help="Capacidad de la solución para tolerar fallos temporales en los sistemas legacy sin propagar errores en cascada."
        )
    with c2:
        st.metric(
            label="Densidad de Orquestación Inteligente", 
            value=f"{val_orquestacion:.1f}%",
            delta="Lógica No Lineal Avanzada" if val_orquestacion > 55 else "Flujo Lineal Simple",
            delta_color="normal" if val_orquestacion > 55 else "off",
            help="Grado de madurez del motor de estado para manejar árboles de decisión complejos, control de tokens e hilos de agentes."
        )
    with c3:
        st.metric(
            label="Eficiencia de Concurrencia de Datos", 
            value=f"{val_rendimiento:.1f}%",
            delta="Alta Concurrencia (Streaming)" if val_rendimiento > 60 else "Procesamiento Batch",
            delta_color="normal" if val_rendimiento > 60 else "off",
            help="Capacidad del pipeline para procesar ráfagas transaccionales y eventos distribuidos sin pérdida ni encolamiento masivo."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Simulación de Línea de Tiempo del Flujo de Datos vs Dictamen Técnico E2E
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Diagrama de Secuenciación y Latencia Conceptual del Dato")
        
        pipeline_data = data.get("pipeline_secuencial_flujo_datos", [])
        
        # Construcción dinámica de un gráfico de flujo/Gantt conceptual para visualizar el camino del dato
        df_gantt = []
        acumulado_tiempo = 0
        
        for item in pipeline_data:
            duracion = item.get("duracion_proporcional", 33)
            df_gantt.append(dict(
                Task=item.get("fase", "Capa"),
                Start=f"2026-01-01 00:00:{acumulado_tiempo:02d}",
                Finish=f"2026-01-01 00:00:{acumulado_tiempo + duracion:02d}",
                Description=item.get("descripcion", "")
            ))
            acumulado_tiempo += duracion

        if df_gantt:
            # Extraemos los datos para un gráfico de barras horizontales nativo y elástico
            fases = [item["Task"] for item in df_gantt]
            
            # Calculamos las duraciones relativas
            duraciones = []
            for item in pipeline_data:
                duraciones.append(item.get("duracion_proporcional", 33))
                
            # Construimos los textos flotantes (hover) detallados
            hovers = [f"{item['Task']}: {item['Description']}" for item in df_gantt]

            fig_gantt = go.Figure(go.Bar(
                y=fases,
                x=duraciones,
                orientation='h',
                text=fases,
                textposition='inside',
                insidetextanchor='middle',
                hovertext=hovers,
                hoverinfo="text",
                marker=dict(
                    color='rgba(31, 71, 136, 0.8)',
                    line=dict(color='rgb(31, 71, 136)', width=1.5)
                )
            ))
            
            fig_gantt.update_layout(
                height=280, 
                margin=dict(l=20, r=20, t=10, b=30), 
                plot_bgcolor='white',
                xaxis=dict(
                    title="Progreso y Carga de la Transacción (%)", 
                    gridcolor="WhiteSmoke",
                    range=[0, 105]
                ),
                yaxis=dict(
                    autorange="reversed", # Mantiene el orden cronológico de arriba a abajo
                    showticklabels=False  # Ocultamos etiquetas laterales ya que el texto va dentro de la barra
                )
            )
            st.plotly_chart(fig_gantt, use_container_width=True)
        else:
            st.warning("No se pudo estructurar el pipeline de secuenciación visual.")

    with col_text:
        st.subheader("📋 Dictamen de Arquitectura y Topología de Integración")
        # Buscamos todas las variantes posibles de la clave para evitar el "None"
        dictamen_texto = (
            data.get("dictamen_topologia_e2e") or 
            data.get("dictamen_topological_e2e") or 
            data.get("dictamen_topologo_e2e") or 
            "No se pudo extraer el dictamen del análisis topológico."
        )

        st.info(dictamen_texto)

    # Desglose de la Topología de Componentes Tecnológicos
    st.markdown("---")
    st.subheader("🧱 Matriz de Componentes del Ecosistema de Infraestructura")
    topologia = data.get("topologia_de_componentes_tecnologicos", {})
    
    ct1, ct2, ct3 = st.columns(3)
    with ct1:
        st.markdown(f"""
        <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1f4788; padding: 12px; border-radius: 5px; min-height: 120px; background-color: #fafbfc;">
            <h6 style="color:#1f4788; margin:0 0 6px 0;">📥 CAPA DE INGESTA / MESSAGING</h6>
            <p style="color:#2c3e50; font-size:13px; margin:0;">{topologia.get('capa_ingesta_eventos', 'Middleware de Red')}</p>
        </div>
        """, unsafe_allow_html=True)
    with ct2:
        st.markdown(f"""
        <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1f4788; padding: 12px; border-radius: 5px; min-height: 120px; background-color: #fafbfc;">
            <h6 style="color:#1f4788; margin:0 0 6px 0;">⚙️ ORQUESTACIÓN CORE / STATE</h6>
            <p style="color:#2c3e50; font-size:13px; margin:0;">{topologia.get('orquestador_core_y_logica', 'Motor de Estados')}</p>
        </div>
        """, unsafe_allow_html=True)
    with ct3:
        st.markdown(f"""
        <div style="border: 1px solid #e1e8ed; border-top: 4px solid #1f4788; padding: 12px; border-radius: 5px; min-height: 120px; background-color: #fafbfc;">
            <h6 style="color:#1f4788; margin:0 0 6px 0;">💾 CÓMPUTO Y SISTEMAS CORE</h6>
            <p style="color:#2c3e50; font-size:13px; margin:0;">{topologia.get('capa_computo_y_datos', 'Plataformas Destino / Cloud')}</p>
        </div>
        """, unsafe_allow_html=True)

    # Estrategia de seguridad y tolerancia a fallos
    st.markdown("---")
    st.subheader("🛡️ Mecanismos de Tolerancia a Fallos, Patrones de Resiliencia y Seguridad")
    st.warning(data.get("estrategia_tolerancia_fallos_y_seguridad"))

    # Exportación del blueprint para Ingenieros de DevOps, Platform Engineers o Comités de Arquitectura de Software
    st.markdown("---")
    st.download_button(
        "📥 Exportar Plano Técnico y Topología de Sistemas Distribuidos E2E (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="arquitectura_automatizacion_e2e.json",
        mime="application/json"
    )