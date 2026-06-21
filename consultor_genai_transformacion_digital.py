# =========================================================================
# 💼🚀 CONSULTOR GENAI DE TRANSFORMACIÓN DIGITAL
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
    page_title="GenAI & Digital Transformation Strategy Consultant",
    page_icon="💼",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Rigor estratégico, análisis predictivo consistente de costes y ROI
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el consultor de transformación digital.")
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
# PROMPT DE CONSULTORÍA ESTRATÉGICA DE INNOVACIÓN Y MATRIZ COSTES/ROI
# =========================================================================

PROMPT = """Actúas como un Consultor Senior de Estrategia Digital y un Director de Transformación (CDO) con amplia experiencia en la incorporación de IA Generativa, automatizaciones e infraestructura cloud. Tu tarea exclusiva es procesar la problemática organizacional provista para generar un diagnóstico pericial y un portafolio de soluciones priorizadas por su viabilidad financiera y operativa.

Debes evaluar y puntuar la transformación bajo tres métricas matriciales de negocio (0 a 100):
1. Índice de Retorno de Inversión (ROI Estimado) (Puntuación de 0 a 100. Relación entre el ahorro proyectado de horas manuales o incremento de ingresos y el coste de despliegue).
2. Complejidad de Implementación (Puntuación de 0 a 100. Grado de dificultad técnica, resistencia al cambio cultural esperado, o necesidad de reestructurar sistemas de bases de datos existentes).
3. Impacto Operativo Directo (Puntuación de 0 a 100. Capacidad de la solución para disolver radicalmente el cuello de botella core, mejorar los ANS/SLAs y potenciar la escalabilidad).

Genera estrictamente un objeto JSON con las siguientes claves:

1. diagnostico_situacional: "Análisis forense de los dolores de la organización. Identifica las ineficiencias ocultas, las pérdidas de rentabilidad latentes y describe por qué los flujos de trabajo actuales representan una barrera de crecimiento."

2. matriz_scoring_estrategico_porcentaje: {{
    "roi_estimado": 0.0,
    "complejidad_implementacion": 0.0,
    "impacto_operativo": 0.0
   }}

3. automatizaciones_y_herramientas_concretas: [
    {{"solucion": "Nombre de solución 1", "herramientas": "Herramienta X, Y", "coste_estimado": "Bajo/Medio/Alto", "tiempo_meses": 3}},
    {{"solucion": "Nombre de solución 2", "herramientas": "Herramienta Z, W", "coste_estimado": "Bajo/Medio/Alto", "tiempo_meses": 6}}
   ]

4. roadmap_de_implantacion_secuencial: ["Fase 1 (0-3 meses): Piloto / Quick Wins detallados", "Fase 2 (3-6 meses): Despliegue, integraciones e ingesta centralizada", "Fase 3 (6+ meses): Escalamiento, entrenamiento de modelos o auditoría de adopción"]

5. riesgos_y_dependencias_criticas: "Análisis cualitativo de las barreras del proyecto (ej. calidad deficiente de los datos, dependencias con proveedores legacy cerrados, regulaciones de privacidad de datos, o riesgos latentes de alucinación o sesgo en los prompts)."

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "diagnostico_situacional": "...",
  "matriz_scoring_estrategico_porcentaje": {{
    "roi_estimado": 0.0,
    "complejidad_implementacion": 0.0,
    "impacto_operativo": 0.0
  }},
  "automatizaciones_y_herramientas_concretas": [
    {{
      "solucion": "...",
      "herramientas": "...",
      "coste_estimado": "...",
      "tiempo_meses": 0
    }}
  ],
  "roadmap_de_implantacion_secuencial": ["...", "...", "..."],
  "risgos_y_dependencias_criticas": "..."
}}

DESCRIPCIÓN DE LA PROBLEMÁTICA ORGANIZACIONAL:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("💼🚀 Consultor GenAI de Transformación Digital y Estrategia Corporativa")
st.markdown("""
Esta plataforma de **Consultoría de Negocio Algorítmica, Portafolio de Innovación y Planificación de Hojas de Ruta Tecnológicas** asiste a CEOs, Directores de Operaciones, Consultores de TI y Oficinas de Transformación (PMO).
Su motor procesa problemáticas de negocio complejas para **diseñar un diagnóstico pericial, sugerir el stack de software exacto, calcular matrices de ROI y proyectar el roadmap de despliegue corporativo**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Declaración de la Fricción Organizacional u Oportunidad de Negocio")
    text_input = st.text_area(
        "Describe las ineficiencias operacionales, el retraso tecnológico actual de los equipos, los sistemas heredados o las metas de digitalización que busca la empresa:",
        height=180,
        placeholder="Ej: Nuestra cadena de clínicas médicas procesa manualmente 2.000 citas de pacientes a la semana por teléfono y WhatsApp. Los operadores pasan horas transcribiendo síntomas y buscando huecos libres en una agenda local obsoleta. Las quejas por demoras en la atención han subido un 35% y los médicos reportan agotamiento debido a que la distribución de turnos es ineficiente..."
    )
    
    st.markdown("**Calibración de la Ambición Tecnológica del Comité:**")
    perfil_riesgo = st.slider(
        "Aversión al riesgo y presupuesto disponible (Madurez Tecnológica):",
        0, 100, 50,
        help="Ajustar hacia 0 restringe las recomendaciones a soluciones comerciales de bajo coste e implantación rápida. Ajustar hacia 100 empuja al consultor a diseñar arquitecturas disruptivas basadas en IA Generativa personalizada, agentes autónomos end-to-end y pipelines avanzados multi-cloud."
    )
    
    run = st.button("🚀 Generar Estrategia de Transformación")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Atención al Cliente, Logística y Contratos en Seguros):**")
    st.info("""«DESAFÍO OPERATIVO - COMPAÑÍA DE SEGUROS MEDIANA:
- PROBLEMÁTICA GENERAL: Nuestro departamento legal y de reclamaciones tarda una media de 14 días en revisar los contratos de pólizas y responder a las disputas de los asegurados. Todo el proceso requiere que analistas seniors abran correos con fotos de accidentes, revisen manualmente el documento PDF de la póliza de 80 páginas firmado originalmente y dictaminen si la reclamación está cubierta o no.

- IMPACTO EN NEGOCIO: La competencia directa procesa las reclamaciones estándar en menos de 48 horas mediante aplicaciones móviles modernas. Estamos perdiendo un 12% de clientes en los procesos de renovación anual debido a la lentitud administrativa y los costes de personal interno están disparados por la cantidad de horas extras requeridas.»""")

st.markdown("---")

"""Ejemplo: un departamento de Componentes Transversales de una gran administración pública tiene que hacer triage de los correos de soporte y operaciones que recibe por Outlook (unos 40 diarios). Son o bien correos de soporte, 
o bien correos de notificación de OTRS o correos con cambios de Redmine Transversal. Como salida tiene que informarse de la importancia del contenido del correo y se trata de una 
un nuevo soporte o operación crear una tarea en Redmine. 
"""

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Modelando retornos de inversión financiera, seleccionando stacks de software e hilando el roadmap estratégico por fases..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al procesar el dictamen de transformación estratégica (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Estrategia General de Transformación Digital y Diagnóstico de IA Concluidos")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_scoring_estrategico_porcentaje", data.get("matriz_scoring_estrategico", data))
    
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

    val_roi = limpiar_y_escalar_grafico(matriz.get("roi_estimado"))
    val_complejidad = limpiar_y_escalar_grafico(matriz.get("complejidad_implementacion"))
    val_impacto = limpiar_y_escalar_grafico(matriz.get("impacto_operativo"))

    # Ajuste dinámico ex-ante basado en el slider de ambición y riesgo
    if perfil_riesgo != 50:
        factor_riesgo = (perfil_riesgo - 50) / 100.0
        if factor_riesgo > 0:  # Mayor inversión, mayor impacto y complejidad
            val_complejidad = max(0.0, min(100.0, val_complejidad + (val_complejidad * factor_riesgo * 1.1)))
            val_impacto = max(0.0, min(100.0, val_impacto + (val_impacto * factor_riesgo)))
        else:  # Enfoque conservador
            val_complejidad = max(0.0, min(100.0, val_complejidad - (val_complejidad * abs(factor_riesgo) * 1.3)))
            val_roi = max(0.0, min(100.0, val_roi - (val_roi * abs(factor_riesgo) * 0.4)))

    # Renderizado de KPIs del Dashboard de Negocio
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="ROI Proyectado (Eficiencia/Financiero)", 
            value=f"{val_roi:.1f}%",
            delta="Alto Retorno" if val_roi > 65 else "Retorno Moderado",
            delta_color="normal" if val_roi > 65 else "off",
            help="Previsión del beneficio financiero y optimización de costes frente a la inversión inicial del stack de software."
        )
    with c2:
        st.metric(
            label="Complejidad de la Implantación", 
            value=f"{val_complejidad:.1f}%",
            delta="Esfuerzo Tecnológico Alto" if val_complejidad > 60 else "Baja Fricción Técnica",
            delta_color="inverse" if val_complejidad > 60 else "normal",
            help="Nivel estimado de dificultad en integraciones de sistemas, migración de datos y curva de capacitación interna."
        )
    with c3:
        st.metric(
            label="Impacto en Eficiencia Operativa", 
            value=f"{val_impacto:.1f}%",
            delta="Transformación Radical" if val_impacto > 60 else "Optimización Incremental",
            delta_color="normal" if val_impacto > 60 else "off",
            help="Capacidad de las soluciones automáticas recomendadas para erradicar retrasos, cuellos de botella e impulsar el crecimiento."
        )

    st.markdown("---")

    # Distribución de la Interfaz: Mapa Coste-Beneficio vs Diagnóstico Situacional
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Matriz de Coste, Complejidad e Impacto de Soluciones")
        
        # Generación de gráfico de cuadrante mediante Plotly para priorización estratégica
        fig = go.Figure()
        
        # Cuadrante de fondo para guiar la toma de decisiones corporativas
        fig.add_shape(type="rect", x0=0, y0=50, x1=50, y1=100, fillcolor="rgba(46, 204, 113, 0.1)", line_width=0) # Quick Wins
        fig.add_shape(type="rect", x0=50, y0=50, x1=100, y1=100, fillcolor="rgba(52, 152, 219, 0.1)", line_width=0) # Proyectos Estratégicos
        fig.add_shape(type="rect", x0=0, y0=0, x1=50, y1=50, fillcolor="rgba(149, 165, 166, 0.1)", line_width=0) # Bajo Valor
        fig.add_shape(type="rect", x0=50, y0=0, x1=100, y1=50, fillcolor="rgba(231, 76, 60, 0.1)", line_width=0) # Descartar / Alto Riesgo

        fig.add_trace(go.Scatter(
            x=[val_complejidad],
            y=[val_impacto],
            mode='markers+text',
            text=["📍 Estrategia Consolidada"],
            textposition="top center",
            marker=dict(
                size=[max(20, val_roi * 0.4)],
                color=['#1f4788'],
                opacity=[0.9],
                line=dict(color='Black', width=1.5)
            ),
            hoverinfo="text",
            hovertext=f"Impacto: {val_impacto:.1f}%<br>Complejidad: {val_complejidad:.1f}%<br>Score ROI: {val_roi:.1f}%"
        ))

        fig.update_layout(
            xaxis=dict(title="Complejidad de Despliegue (Dificultad)", range=[0, 105], gridcolor="WhiteSmoke"),
            yaxis=dict(title="Impacto en el Negocio (Valor)", range=[0, 105], gridcolor="WhiteSmoke"),
            plot_bgcolor='white',
            height=300,
            margin=dict(l=40, r=20, t=10, b=10)
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Diagnóstico Pericial del Consultor")
        st.info(data.get("diagnostico_situacional"))

    # Automatizaciones recomendadas y catálogo de herramientas concretas
    st.markdown("---")
    st.subheader("🛠️ Catálogo de Automatizaciones Recomendadas y Stack Tecnológico")
    soluciones = data.get("automatizaciones_y_herramientas_concretas", [])
    
    if soluciones:
        cols_sol = st.columns(len(soluciones))
        for idx, item in enumerate(soluciones):
            with cols_sol[idx]:
                st.markdown(f"""
                <div style="border: 1px solid #e1e8ed; border-top: 4px solid #2ecc71; padding: 15px; border-radius: 5px; min-height: 160px; background-color: #fafbfc;">
                    <h5 style="color:#27ae60; margin:0 0 4px 0;">🎯 {item.get('solucion', 'Solución Proyectada')}</h5>
                    <p style="color:#2c3e50; font-size:13px; margin:0 0 8px 0;"><b>Stack:</b> {item.get('herramientas', 'Software')}</p>
                    <span style="background-color:#e8f8f5; color:#117a65; font-size:11px; padding:3px 8px; border-radius:10px; font-weight:bold;">💰 Coste: {item.get('coste_estimado', 'N/A')}</span>
                    <span style="background-color:#eef2f7; color:#34495e; font-size:11px; padding:3px 8px; border-radius:10px; font-weight:bold; margin-left:5px;">⏱️ {item.get('tiempo_meses', 0)} meses</span>
                </div>
                """, unsafe_allow_html=True)

    # Roadmap de implantación secuencial
    st.markdown("---")
    st.subheader("⛓️ Roadmap de Transformación Digital y Despliegue Corporativo")
    roadmap = data.get("roadmap_de_implantacion_secuencial", [])
    if len(roadmap) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #34495e; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#34495e; margin:0 0 8px 0;">⚡ Fase I: Corto Plazo (Quick Wins)</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{roadmap[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #34495e; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#34495e; margin:0 0 8px 0;">⚙️ Fase II: Medio Plazo (Integración)</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{roadmap[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #34495e; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#34495e; margin:0 0 8px 0;">🚀 Fase III: Largo Plazo (Escalamiento)</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{roadmap[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Riesgos y dependencias críticas
    st.markdown("---")
    st.subheader("👁️ Gestión de Riesgos y Dependencias Críticas del Proyecto")
    st.warning(data.get("riesgos_y_dependencias_criticas", data.get("risgos_y_dependencias_criticas", "No se catalogaron dependencias complejas bajo este marco estratégico.")))

    # Exportación del reporte consultivo para Comités de Dirección o C-Level
    st.markdown("---")
    st.download_button(
        "📥 Exportar Informe Consultivo de Transformación Digital (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="plan_estrategico_transformacion_digital.json",
        mime="application/json"
    )