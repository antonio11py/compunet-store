import streamlit as st
import urllib.parse

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Compunet Tienda", page_icon="🛒", layout="wide")

# --- CSS PARA HACERLA VER COMO TIENDA ---
st.markdown("""
<style>
    .producto-card {
        border: 1px solid #ddd;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        background-color: white;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.05);
    }
    .precio {
        font-size: 24px;
        color: #2e7d32;
        font-weight: bold;
    }
    .emoji-img {
        font-size: 50px;
    }
    /* Ocultar elementos de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- DATOS DE LA EMPRESA ---
# ⚠️ CAMBIA ESTE NÚMERO POR EL TUYO (Incluye el código de país sin el +, ejemplo Ecuador: 593...)
NUMERO_WHATSAPP = "593995169197"

# --- CATÁLOGO DE PRODUCTOS (Independiente del inventario) ---
productos = [
    {"id": 1, "nombre": "Agua Individual 600ml", "precio": 0.50, "emoji": "🥤", "categoria": "Agua"},
    {"id": 2, "nombre": "Pack de Agua (12 Unid.)", "precio": 3.50, "emoji": "📦", "categoria": "Agua"},
    {"id": 3, "nombre": "Recarga de Botellón", "precio": 2.00, "emoji": "🔵", "categoria": "Agua"},
    {"id": 4, "nombre": "Botellón Nuevo (Lleno)", "precio": 8.00, "emoji": "💧", "categoria": "Agua"},
    {"id": 5, "nombre": "Cloro Desinfectante 1L", "precio": 1.00, "emoji": "✨", "categoria": "Limpieza"},
    {"id": 6, "nombre": "Jabón Líquido 500ml", "precio": 2.00, "emoji": "🧼", "categoria": "Limpieza"},
    {"id": 7, "nombre": "Detergente en Polvo 1Kg", "precio": 2.50, "emoji": "🧺", "categoria": "Limpieza"},
    {"id": 8, "nombre": "Papel Higiénico (Pack 4)", "precio": 1.50, "emoji": "🧻", "categoria": "Limpieza"}
]

# --- INICIALIZAR EL CARRITO EN LA SESIÓN ---
if 'carrito' not in st.session_state:
    st.session_state.carrito = {}

def agregar_al_carrito(id_prod):
    if id_prod in st.session_state.carrito:
        st.session_state.carrito[id_prod] += 1
    else:
        st.session_state.carrito[id_prod] = 1
    st.toast("🛒 Producto agregado al carrito")

def vaciar_carrito():
    st.session_state.carrito = {}

# ==========================================
# 🛒 BARRA LATERAL: EL CARRITO DE COMPRAS
# ==========================================
with st.sidebar:
    st.header("🛒 Tu Pedido")

    if not st.session_state.carrito:
        st.info("Tu carrito está vacío.")
    else:
        total = 0
        resumen_pedido = ""

        for id_prod, cantidad in st.session_state.carrito.items():
            # Buscar el producto en la lista
            prod = next((p for p in productos if p['id'] == id_prod), None)
            if prod:
                subtotal = prod['precio'] * cantidad
                total += subtotal
                st.write(f"**{cantidad}x** {prod['nombre']} - ${subtotal:.2f}")
                # Guardar texto para WhatsApp
                resumen_pedido += f"▫️ {cantidad}x {prod['nombre']} ($ {subtotal:.2f})\n"

        st.divider()
        st.markdown(f"### Total: ${total:.2f}")

        st.write("---")
        st.markdown("**Datos para el envío:**")
        cliente_nombre = st.text_input("Tu Nombre")
        cliente_direccion = st.text_input("Dirección de entrega")

        # Generar Link de WhatsApp
        if st.session_state.carrito and cliente_nombre and cliente_direccion:
            mensaje = f"👋 *Hola Compunet, quiero hacer el siguiente pedido:*\n\n"
            mensaje += resumen_pedido
            mensaje += f"\n*💰 Total a pagar:* ${total:.2f}\n"
            mensaje += f"\n*👤 Cliente:* {cliente_nombre}"
            mensaje += f"\n*📍 Dirección:* {cliente_direccion}"

            # Codificamos el texto para que funcione en una URL
            mensaje_codificado = urllib.parse.quote(mensaje)
            link_wsp = f"https://wa.me/{NUMERO_WHATSAPP}?text={mensaje_codificado}"

            st.markdown(
                f"""
                <a href="{link_wsp}" target="_blank">
                    <button style="width:100%; background-color:#25D366; color:white; border:none; padding:15px; border-radius:10px; font-size:16px; font-weight:bold; cursor:pointer;">
                        🟢 Enviar Pedido por WhatsApp
                    </button>
                </a>
                """,
                unsafe_allow_html=True
            )
        elif st.session_state.carrito:
            st.warning("⚠️ Ingresa tu nombre y dirección para habilitar el botón de pedido.")

        if st.button("🗑️ Vaciar Carrito", use_container_width=True):
            vaciar_carrito()
            st.rerun()

# ==========================================
# 🏠 PÁGINA PRINCIPAL: CATÁLOGO
# ==========================================
st.title("🛒 Bienvenido a Compunet Store")
st.markdown("Pide tu agua y productos de limpieza a domicilio fácilmente. ¡Agrega al carrito y haz tu pedido por WhatsApp!")
st.divider()

# --- SECCIÓN AGUA ---
st.subheader("💧 Agua Purificada")
agua_prods = [p for p in productos if p['categoria'] == 'Agua']
cols_agua = st.columns(4)

for i, p in enumerate(agua_prods):
    with cols_agua[i % 4]:
        with st.container():
            st.markdown(f'<div class="producto-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="emoji-img">{p["emoji"]}</div>', unsafe_allow_html=True)
            st.markdown(f"**{p['nombre']}**")
            st.markdown(f'<div class="precio">${p["precio"]:.2f}</div>', unsafe_allow_html=True)
            if st.button("➕ Agregar", key=f"btn_{p['id']}", use_container_width=True):
                agregar_al_carrito(p['id'])
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- SECCIÓN LIMPIEZA ---
st.subheader("✨ Limpieza y Hogar")
limp_prods = [p for p in productos if p['categoria'] == 'Limpieza']
cols_limp = st.columns(4)

for i, p in enumerate(limp_prods):
    with cols_limp[i % 4]:
        with st.container():
            st.markdown(f'<div class="producto-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="emoji-img">{p["emoji"]}</div>', unsafe_allow_html=True)
            st.markdown(f"**{p['nombre']}**")
            st.markdown(f'<div class="precio">${p["precio"]:.2f}</div>', unsafe_allow_html=True)
            if st.button("➕ Agregar", key=f"btn_l_{p['id']}", use_container_width=True):
                agregar_al_carrito(p['id'])
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)