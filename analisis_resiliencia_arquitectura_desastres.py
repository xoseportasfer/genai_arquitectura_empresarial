# =========================================================================
# 🏢🌋 ANALIZADOR DE RESILIENCIA ANTE DESASTRES TECNOLÓGICOS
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
    page_title="Infrastructure Resilience & Disaster Recovery Stress Auditor",
    page_icon="🏢",
    layout="wide"
)

# =========================================================================
# INICIALIZACIÓN DEL LLM
# =========================================================================

@st.cache_resource
def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.01  # Rigor analítico extremo, cero tolerancia a la alucinación en auditorías de riesgo
    )

# =========================================================================
# PARSER Y EXTRACTOR JSON NATIVO COMPLETO
# =========================================================================

def extract_json(raw: str):
    raw_str = str(raw).strip()
    start_idx = raw_str.find('{')
    end_idx = raw_str.rfind('}')
    if start_idx == -1 or end_idx == -1 or start_idx > end_idx:
        raise ValueError("No se detectó una estructura JSON válida en el analizador de resiliencia.")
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
# PROMPT DE ANÁLISIS DE ESTRÉS CONCEPTUAL EN BCP/DRP
# =========================================================================

PROMPT = """Actúas como un Arquitecto de Infraestructura Principal, Ingeniero SRE Senior y Auditor de Continuidad de Negocio bajo el estándar ISO 22301. Tu tarea exclusiva es auditar las políticas de BCP/DRP, manuales operativos y topologías de servidores proporcionados para identificar vulnerabilidades estructurales y simular escenarios extremos de desastre técnico.

Debes evaluar la resiliencia bajo tres vectores críticos de redundancia:
1. Redundancia de Cómputo e Infraestructura de Datos (Puntuación de 0 a 100. Robustez ante caídas totales de zonas de disponibilidad, fallas de hardware en cascada, acoplamientos estrechos en bases de datos y efectividad de replicaciones síncronas/asíncronas).
2. Viabilidad Procedimental y Operativa del DRP (Puntuación de 0 a 100. Claridad del manual ante el factor caos. Evalúa si los pasos documentados dependen de credenciales maestras centralizadas, accesos de red que caerían en el siniestro, o intervenciones manuales altamente complejas no automatizadas).
3. Robustez de Métricas Clave (RTO/RPO) (Evaluación del riesgo de incumplimiento del Objetivo de Tiempo de Recuperación y Objetivo de Punto de Recuperación estipulados por el negocio frente a la infraestructura real disponible).

Genera estrictamente un objeto JSON con las siguientes claves:

1. dictamen_estres_resiliencia: "Dictamen pericial forense sobre la continuidad del negocio. Expón la cadena latente de fallas en cascada si un clúster principal colapsa, evalúa el impacto en los ANS (SLAs) corporativos y califica la madurez de la infraestructura frente a ciberataques, caídas de la nube o catástrofes físicas."

2. matriz_scoring_resiliencia_porcentaje: {{
    "redundancia_infraestructura": 0.0,
    "viabilidad_procedimental_drp": 0.0,
    "probabilidad_cumplimiento_rto_rpo": 0.0
   }}

3. puntos_unicos_de_fallo_spojs_ocultos: "Aislamiento detallado y cualitativo de los SPOFs estructurales detectados (ej. un balanceador de carga no replicado, un único administrador de claves SSH inaccesible fuera de la VPN corporativa caída, buckets de backup en la misma cuenta raíz comprometida, bases de datos compartidas sin read-replicas cross-region)."

4. contramedidas_y_arquitectura_mitigacion: ["Intervención de ingeniería o enmienda de política DRP 1", "Intervención de ingeniería o enmienda de política DRP 2", "Intervención de ingeniería o enmienda de política DRP 3"]

FORMATO DE SALIDA EXACTO (Devuelve exclusivamente este JSON sin texto explicativo fuera del bloque):
{{
  "dictamen_estres_resiliencia": "...",
  "matriz_scoring_resiliencia_porcentaje": {{
    "redundancia_infraestructura": 0.0,
    "viabilidad_procedimental_drp": 0.0,
    "probabilidad_cumplimiento_rto_rpo": 0.0
  }},
  "puntos_unicos_de_fallo_spojs_ocultos": "...",
  "contramedidas_y_arquitectura_mitigacion": ["...", "...", "..."]
}}

TEXTO DE LA POLÍTICA BCP/DRP Y ARQUITECTURA DE SERVIDORES A AUDITAR:
{text}"""

# =========================================================================
# INTERFAZ DE USUARIO (STREAMLIT)
# =========================================================================

st.title("🏢🌋 Analizador de Resiliencia de la Infraestructura ante Desastres Tecnológicos")
st.markdown("""
Esta plataforma de **Ingeniería Forense de Sistemas Distribuidos, Auditoría ISO 22301 y Estrategia de Mitigación Catastrófica** asiste a equipos de DevOps, SRE, Directores de Ciberseguridad (CISOs) y Gestores de Riesgos Operacionales.
Su motor de NLP realiza un análisis de estrés conceptual sobre planes de continuidad de negocio para **desenmascarar dependencias circulares, Puntos Únicos de Fallo (SPOFs) ocultos y validar la viabilidad real del RTO/RPO**.
""")

col_left, col_right = st.columns([1.1, 0.9])

with col_left:
    st.subheader("📋 Topología del Sistema, Políticas de Backup y Plan de Recuperación (DRP)")
    text_input = st.text_area(
        "Inserta el mapa de distribución de servidores (nubes, regiones), estrategias de replicación de bases de datos y los pasos de contingencia ante caídas totales:",
        height=180,
        placeholder="Ej: Toda nuestra base de datos relacional corre en AWS us-east-1 con snapshots diarios almacenados en un bucket S3 estándar de la misma región. El plan DRP establece que si us-east-1 cae por completo, el equipo SRE creará manualmente una nueva instancia desde la consola web corporativa ingresando con autenticación Single Sign-On..."
    )
    
    st.markdown("**Calibración de la Magnitud del Siniestro Simulado:**")
    severidad_caos = st.slider(
        "Grado de degradación sistémica (Escenario de Estrés):",
        0, 100, 50,
        help="Aumentar este parámetro incrementa la hostilidad del escenario simulado por el LLM (ej. añade caídas simultáneas de redes de telecomunicaciones, secuestro masivo por ransomware de cuentas compartidas o indisponibilidad de proveedores críticos), lo que pondrá a prueba la solidez procedimental pura."
    )
    
    run = st.button("🚀 Iniciar Simulación de Estrés y Auditoría")

with col_right:
    st.markdown(" ")
    st.caption("**Caso de estudio sugerido (Acoplamiento de Región y Dependencia Circular):**")
    st.info("""«ARQUITECTURA DE PRODUCCIÓN Y PLAN DRP - CORE FINANCIERO:
Nuestra plataforma de transacciones opera en la nube de Google Cloud en la región europea 'europe-west1'. Contamos con un clúster Kubernetes (GKE) autoescalable y una base de datos PostgreSQL gestionada (Cloud SQL). Los backups automáticos se ejecutan cada 12 horas y se escriben en Google Cloud Storage en la misma zona de disponibilidad. 

En caso de una indisponibilidad crítica de la región, el plan de continuidad dictamina que el Director de Operaciones (quien posee las llaves de cifrado en un token físico guardado en la oficina central) levantará un clúster de respaldo en la región 'europe-west4' utilizando un script Bash que lee la última configuración almacenada en nuestro repositorio privado de GitLab, el cual corre en una máquina virtual alojada dentro de la misma infraestructura de 'europe-west1'. Nuestro objetivo declarado de negocio es un RTO < 30 minutos y un RPO < 2 horas.»""")

st.markdown("---")

# =========================================================================
# LÓGICA DE EJECUCIÓN Y RENDERIZADO
# =========================================================================

if run and text_input:
    with st.spinner("Simulando colapso de infraestructuras, trazando dependencias circulares y evaluando la viabilidad de los tiempos de recuperación de datos..."):
        llm = load_llm()
        response = llm.invoke([
            HumanMessage(content=PROMPT.format(text=text_input))
        ])
        raw = response.content

        try:
            data = extract_json(raw)
        except Exception as e:
            st.error("Error al procesar la auditoría de resiliencia (Estructura JSON inválida).")
            st.code(raw)
            st.stop()

    st.success("Análisis de Estrés de Infraestructura y Resiliencia Concluido")

    # =========================================================================
    # EXTRACCIÓN Y NORMALIZACIÓN DE ESCALA
    # =========================================================================
    matriz = data.get("matriz_scoring_resiliencia_porcentaje", 
                      data.get("matriz_scoring_resiliencia", data))
    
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

    val_redundancia = limpiar_y_escalar_grafico(matriz.get("redundancia_infraestructura"))
    val_drp = limpiar_y_escalar_grafico(matriz.get("viabilidad_procedimental_drp"))
    val_rto = limpiar_y_escalar_grafico(matriz.get("probabilidad_cumplimiento_rto_rpo", matriz.get("cumplimiento_rto_rpo")))

    # Blindaje ante anomalía de tipado o llaves modificadas por el LLM
    if None in [val_redundancia, val_drp, val_rto]:
        st.error("🚨 Las métricas cuánticas de continuidad operativa no pudieron formatearse numéricamente.")
        st.json(data)
        st.stop()

    # Ajuste dinámico ex-ante basado en el control de severidad de caos
    if severidad_caos != 50:
        factor_caos = (severidad_caos - 50) / 100.0
        val_drp = max(0.0, min(100.0, val_drp - (val_drp * factor_caos)))
        val_rto = max(0.0, min(100.0, val_rto - (val_rto * factor_caos * 1.5)))

    # Renderizado de KPIs de Tolerancia a Fallos
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            label="Redundancia de Infraestructura", 
            value=f"{val_redundancia:.1f}%",
            delta="Arquitectura Tolerante" if val_redundancia > 65 else "Peligro de Apagón Total",
            delta_color="normal" if val_redundancia > 65 else "inverse",
            help="Capacidad física y de redes para absorber la pérdida total de clústeres, regiones o zonas de disponibilidad."
        )
    with c2:
        st.metric(
            label="Viabilidad Procedimental DRP", 
            value=f"{val_drp:.1f}%",
            delta="Manual Robusto ante Caos" if val_drp > 60 else "Plan Inviable en Crisis",
            delta_color="normal" if val_drp > 60 else "inverse",
            help="Nivel de claridad, autonomía y desacoplamiento de las acciones requeridas por el equipo humano bajo estrés."
        )
    with c3:
        st.metric(
            label="Probabilidad de Cumplir RTO/RPO", 
            value=f"{val_rto:.1f}%",
            delta="Tiempos Viables" if val_rto > 60 else "Riesgo Crítico de Pérdida",
            delta_color="normal" if val_rto > 60 else "inverse",
            help="Probabilidad matemática y técnica estimada de recuperar la operación dentro de los límites de tiempo pactados con el negocio."
        )

    st.markdown("---")

    # Distribución Visual de la Interfaz: Gráfico Horizontal vs Dictamen Técnico
    col_chart, col_text = st.columns([1, 1])

    with col_chart:
        st.subheader("📊 Perfil del Espectro de Continuidad de Negocio")
        
        pilares_resiliencia = ['Redundancia de Capas', 'Viabilidad del Plan', 'Viabilidad RTO/RPO']
        valores_grafico = [val_redundancia, val_drp, val_rto]
        
        fig = go.Figure(go.Bar(
            y=pilares_resiliencia,
            x=valores_grafico,
            orientation='h',
            marker=dict(
                color=['rgba(192, 57, 43, 0.8)', 'rgba(230, 126, 34, 0.8)', 'rgba(41, 128, 185, 0.8)'],
                line=dict(color=['rgb(150, 40, 27)', 'rgb(211, 84, 0)', 'rgb(31, 71, 136)'], width=1.5)
            )
        ))

        fig.update_layout(
            plot_bgcolor='white',
            height=300,
            margin=dict(l=40, r=20, t=10, b=10),
            xaxis=dict(title="Índice de Robustez / Seguridad (%)", range=[0, 105], gridcolor="WhiteSmoke"),
            yaxis=dict(gridcolor="WhiteSmoke")
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_text:
        st.subheader("📋 Dictamen Técnico Forense de Resiliencia")
        st.info(data.get("dictamen_estres_resiliencia"))

    # Puntos únicos de fallo aislados
    st.markdown("---")
    st.subheader("👁️ Puntos Únicos de Fallo (SPOFs) y Dependencias Circulares Ocultas")
    st.warning(data.get("puntos_unicos_de_fallo_spojs_ocultos", data.get("puntos_unicos_de_fallo_spofs_ocultos", "No se detectaron SPOFs críticos bajo este marco.")))

    # Contramedidas y enmiendas de arquitectura
    st.markdown("---")
    st.subheader("🛡️ Plan de Contramedidas y Remediación de Arquitectura")
    st.markdown("Intervenciones sugeridas de alta ingeniería de infraestructura para mitigar los SPOFs detectados:")
    
    contramedidas = data.get("contramedidas_y_arquitectura_mitigacion", [])
    if len(contramedidas) >= 3:
        cm1, cm2, cm3 = st.columns(3)
        with cm1:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #c0392b; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#96281b; margin:0 0 8px 0;">🌐 Desacoplamiento Cross-Region</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{contramedidas[0]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm2:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #c0392b; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#96281b; margin:0 0 8px 0;">🔄 Automatización Runbooks</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{contramedidas[1]}</p>
            </div>
            """, unsafe_allow_html=True)
        with cm3:
            st.markdown(f"""
            <div style="border: 1px solid #e1e8ed; border-top: 4px solid #c0392b; padding: 15px; border-radius: 5px; min-height: 140px; background-color: #fafbfc;">
                <h5 style="color:#96281b; margin:0 0 8px 0;">🔑 Cripto-Resiliencia Aislada</h5>
                <p style="color:#5d6d7e; font-size:13px; margin:0; line-height:1.4;">{contramedidas[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    # Exportación del reporte técnico para comités de mitigación, auditorías SRE o C-Level
    st.markdown("---")
    st.download_button(
        "📥 Exportar Informe Pericial de Resiliencia e Impacto DRP (JSON)",
        json.dumps(data, indent=2, ensure_ascii=False),
        file_name="auditoria_resiliencia_infraestructura.json",
        mime="application/json"
    )