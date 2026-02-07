import streamlit as st
import requests
from requests.auth import HTTPBasicAuth
import json
from datetime import datetime

# Page config
st.set_page_config(page_title="Transferencia de Saldo Vonage", layout="wide")

# Custom CSS for enhanced UI
st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    hr {
        margin: 2rem 0;
        border-color: #e0e0e0;
    }

    [data-testid="metric-container"] {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #e9ecef;
    }

    .stButton > button[kind="primary"] {
        background-color: #0066cc;
        font-size: 16px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'credentials_validated' not in st.session_state:
    st.session_state.credentials_validated = False
if 'preset_amounts' not in st.session_state:
    st.session_state.preset_amounts = [5, 10, 25, 50, 100]

# Helper Functions
def validate_credentials(api_key, api_secret):
    """Validate API credentials"""
    try:
        url = "https://rest.nexmo.com/account/get-balance"
        response = requests.get(url, auth=HTTPBasicAuth(api_key, api_secret), timeout=5)
        return response.status_code == 200
    except:
        return False

# Main Title
st.title("💰 Gestor de Transferencias de Saldo Vonage")

# ===== CREDENTIALS SECTION =====
with st.container():
    if not st.session_state.credentials_validated:
        st.subheader("🔐 Credenciales API")
        col1, col2 = st.columns(2)
        with col1:
            api_key = st.text_input("API Key", key="api_key_input", placeholder="Ingresa tu Vonage API Key")
        with col2:
            api_secret = st.text_input("API Secret", type="password", key="api_secret_input", placeholder="Ingresa tu API Secret")

        col3, col4 = st.columns([3, 1])
        with col3:
            remember = st.checkbox("Recordar en esta sesión", value=True)
        with col4:
            if st.button("🔓 Conectar", type="primary", use_container_width=True):
                if api_key and api_secret:
                    with st.spinner("Validando credenciales..."):
                        if validate_credentials(api_key, api_secret):
                            st.session_state.credentials_validated = True
                            st.session_state.api_key = api_key
                            st.session_state.api_secret = api_secret
                            st.success("✅ Autenticación exitosa!")
                            st.rerun()
                        else:
                            st.error("❌ Credenciales inválidas. Verifica tu API Key y Secret.")
                else:
                    st.warning("⚠️ Por favor ingresa ambas credenciales.")
        st.divider()
    else:
        col1, col2 = st.columns([10, 1])
        with col1:
            st.success(f"✅ Autenticado • API Key: ...{st.session_state.api_key[-6:]}")
        with col2:
            if st.button("🔒", help="Cerrar sesión"):
                st.session_state.credentials_validated = False
                st.rerun()
        st.divider()

# Only show main features if authenticated
if st.session_state.credentials_validated:
    api_key = st.session_state.api_key
    api_secret = st.session_state.api_secret

    # ===== MAIN TRANSFER SECTION =====
    st.header("💸 Transferir Saldo")

    # From Account
    st.markdown("**Desde Cuenta**")
    from_account = st.text_input(
        "API Key de la cuenta origen",
        placeholder="Ingresa el API Key",
        key="from_account_input"
    )

    st.write("")

    # To Account
    st.markdown("**Hacia Cuenta**")
    to_account = st.text_input(
        "API Key de la cuenta destino",
        placeholder="Ingresa el API Key",
        key="to_account_input"
    )

    st.write("")

    # Amount Selection
    st.markdown("**Cantidad a Transferir**")

    # Preset buttons
    cols = st.columns(len(st.session_state.preset_amounts) + 1)

    for idx, preset in enumerate(st.session_state.preset_amounts):
        with cols[idx]:
            if st.button(f"${preset}", key=f"preset_{preset}", use_container_width=True):
                st.session_state.selected_amount = float(preset)
                st.rerun()

    with cols[-1]:
        if st.button("Otro", key="preset_custom", use_container_width=True):
            st.session_state.selected_amount = None

    # Amount input
    default_amount = st.session_state.get('selected_amount')

    col_amt, col_ref = st.columns([1, 2])
    with col_amt:
        amount = st.number_input(
            "Monto ($)",
            value=default_amount,
            step=0.01,
            key="amount_input"
        )

    with col_ref:
        reference = st.text_input(
            "Referencia (opcional)",
            placeholder="ej: Asignación mensual",
            key="reference_input"
        )

    st.write("")

    # Transfer Button
    if st.button("🚀 Transferir Fondos", type="primary", use_container_width=True, key="transfer_btn"):
        if not from_account or not to_account:
            st.error("⚠️ Debes ingresar ambas cuentas (origen y destino)")
        elif not amount or amount <= 0:
            st.error("⚠️ La cantidad debe ser mayor a cero")
        else:
            with st.spinner("💸 Procesando transferencia..."):
                try:
                    url = f"https://api.nexmo.com/accounts/{from_account}/balance-transfers"

                    payload = {
                        "from": from_account,
                        "to": to_account,
                        "amount": amount
                    }

                    if reference:
                        payload["reference"] = reference

                    response = requests.post(
                        url,
                        auth=HTTPBasicAuth(api_key, api_secret),
                        headers={"Content-Type": "application/json"},
                        json=payload,
                        timeout=10
                    )

                    if response.status_code == 200:
                        result = response.json()
                        st.success("✅ ¡Transferencia Completada Exitosamente!")

                        # Inline summary
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("ID", f"...{result.get('id', 'N/A')[-8:]}")
                        with col2:
                            st.metric("Monto", f"${result.get('amount', 0):.2f}")
                        with col3:
                            st.metric("Estado", "Completada")
                        with col4:
                            created = result.get("created_at", "N/A")[:10]
                            st.metric("Fecha", created)

                        # Full details
                        with st.expander("📄 Detalles Completos", expanded=True):
                            st.json(result)
                            st.code(result.get('id'), language=None)
                            st.caption("💡 ID de transferencia (puedes copiarlo)")

                    else:
                        st.error(f"❌ Transferencia Fallida (Código: {response.status_code})")

                        # Specific error guidance
                        if response.status_code == 401 or response.status_code == 403:
                            st.warning("🔐 Error de autenticación. Verifica tus credenciales.")
                        elif response.status_code == 404:
                            st.warning("🔍 Cuenta no encontrada. Verifica los API Keys.")
                        elif response.status_code == 422:
                            st.warning("⚠️ Datos inválidos. Verifica que la cuenta tenga saldo suficiente.")

                        with st.expander("🔧 Detalles Técnicos"):
                            st.code(response.text)

                except requests.exceptions.Timeout:
                    st.error("❌ Tiempo de espera agotado")
                    st.info("💡 Intenta nuevamente. Si el problema persiste, verifica tu conexión.")

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    with st.expander("🔧 Detalles del Error"):
                        st.code(str(e))

    st.divider()

    # ===== BALANCE CHECK SECTION =====
    with st.expander("💵 Consultar Saldo de Cuenta", expanded=False):
        st.markdown("Consulta el saldo actual de cualquier cuenta.")

        col1, col2 = st.columns(2)
        with col1:
            balance_api_key = st.text_input(
                "API Key",
                placeholder="Ingresa el API Key de la cuenta",
                key="balance_api_key"
            )
        with col2:
            balance_api_secret = st.text_input(
                "API Secret",
                type="password",
                placeholder="Ingresa el API Secret",
                key="balance_api_secret"
            )

        if st.button("💵 Consultar Saldo", type="primary", use_container_width=True):
            if not balance_api_key or not balance_api_secret:
                st.error("⚠️ Debes ingresar API Key y API Secret")
            else:
                with st.spinner("💵 Obteniendo saldo..."):
                    try:
                        url = "https://rest.nexmo.com/account/get-balance"
                        response = requests.get(
                            url,
                            auth=HTTPBasicAuth(balance_api_key, balance_api_secret),
                            timeout=10
                        )

                        if response.status_code == 200:
                            result = response.json()
                            balance = float(result.get("value", 0))

                            st.success("✅ Saldo Obtenido")

                            emoji = "🟢" if balance > 50 else "🟡" if balance > 10 else "🔴"
                            st.metric(f"{emoji} Saldo Actual", f"${balance:.2f}")

                            with st.expander("📋 Respuesta Completa"):
                                st.json(result)
                        else:
                            st.error(f"❌ Error al obtener saldo (Código: {response.status_code})")
                            if response.status_code == 401 or response.status_code == 403:
                                st.warning("🔐 Credenciales inválidas. Verifica el API Key y Secret.")
                            st.code(response.text)

                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")

else:
    st.info("👆 Por favor ingresa tus credenciales API arriba para comenzar.")

# Footer
st.divider()
st.caption("🔒 Tus credenciales se almacenan solo durante esta sesión y no se guardan permanentemente.")
