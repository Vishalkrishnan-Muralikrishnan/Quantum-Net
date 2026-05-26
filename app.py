import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import networkx as nx
from pyvis.network import Network
import tempfile

st.set_page_config(page_title="QuantumNet", page_icon="🌐", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#030712,#0f172a,#111827);
    color: white;
    overflow-x: hidden;
}
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}
h1,h2,h3 {
    color: #22d3ee;
}
.card {
    background: rgba(255,255,255,0.05);
    border-radius: 18px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌐 QuantumNet")
st.caption("Interactive Quantum Internet Security Simulator")

with st.expander("📘 About This Project"):
    st.write("""
This project simulates how future quantum communication systems may securely transfer information using BB84-inspired quantum key distribution.

It demonstrates:
- secure quantum communication
- eavesdropping detection
- quantum state disturbance
- future cybersecurity systems
""")

st.markdown("## ⚙ Simulation Controls")

c1, c2, c3 = st.columns(3)

with c1:
    num_bits = st.slider("Number of Qubits", 8, 128, 32)

with c2:
    scenario = st.selectbox(
        "Scenario",
        [
            "International Banking",
            "Military Satellite",
            "Medical Data Transfer"
        ]
    )

with c3:
    attack = st.radio(
        "Transmission Mode",
        ["Secure Channel", "Intercepted Channel"]
    )

run = st.button("🚀 Launch Simulation", use_container_width=True)

context = {
    "International Banking": "Banks exchange secure encryption keys internationally.",
    "Military Satellite": "Defense systems communicate through quantum-secured satellites.",
    "Medical Data Transfer": "Hospitals securely transfer sensitive patient information."
}

st.info(context[scenario])

# Quantum Functions

def generate_bits(n):
    return np.random.randint(0, 2, n)


def generate_bases(n):
    return np.random.choice(['+', 'x'], n)


def encode(bits, bases):
    qubits = []

    for bit, base in zip(bits, bases):
        qc = QuantumCircuit(1)

        if bit == 1:
            qc.x(0)

        if base == 'x':
            qc.h(0)

        qubits.append(qc)

    return qubits


def measure(qubits, bases):
    results = []

    for qc, base in zip(qubits, bases):
        temp = qc.copy()

        if base == 'x':
            temp.h(0)

        state = Statevector.from_instruction(temp)
        probs = state.probabilities()

        results.append(np.random.choice([0, 1], p=probs))

    return np.array(results)

if run:

    eve = attack == "Intercepted Channel"

    alice_bits = generate_bits(num_bits)
    alice_bases = generate_bases(num_bits)

    qubits = encode(alice_bits, alice_bases)

    if eve:
        eve_bases = generate_bases(num_bits)
        eve_results = measure(qubits, eve_bases)
        qubits = encode(eve_results, eve_bases)

    bob_bases = generate_bases(num_bits)
    bob_results = measure(qubits, bob_bases)

    matching = alice_bases == bob_bases

    alice_key = alice_bits[matching]
    bob_key = bob_results[matching]

    errors = np.sum(alice_key != bob_key)

    error_rate = (errors / len(alice_key)) * 100 if len(alice_key) else 0

    secure = error_rate < 15

    if secure:
        st.success("✅ Secure communication established")
    else:
        st.error("⚠ Interception detected through quantum disturbance")

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Key Length", len(alice_key))
    m2.metric("Errors", int(errors))
    m3.metric("Error Rate", f"{error_rate:.2f}%")
    m4.metric("Security", "SAFE" if secure else "BREACHED")

    st.markdown("## 🚨 Threat Analysis")

    if eve:
        st.warning("""
An attacker intercepted the quantum transmission.

The act of measurement disturbed the quantum states, increasing mismatch rates between sender and receiver.

Result:
- compromised key rejected
- secure session terminated
- new key required
""")
    else:
        st.success("No abnormal quantum disturbance detected.")

    st.markdown("## 📊 Quantum Probability Visualization")

    probabilities = []

    for i in range(min(16, len(qubits))):
        state = Statevector.from_instruction(qubits[i])
        probs = state.probabilities()
        probabilities.append(probs[1])

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[f"Q{i}" for i in range(len(probabilities))],
            y=probabilities
        )
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("## 🌐 Quantum Network Map")

    G = nx.Graph()

    if scenario == "International Banking":
        sender = "Dubai Bank"
        receiver = "London Bank"
    elif scenario == "Military Satellite":
        sender = "Defense HQ"
        receiver = "Satellite Relay"
    else:
        sender = "City Hospital"
        receiver = "Research Center"

    G.add_node(sender)
    G.add_node("Quantum Channel")
    G.add_node(receiver)

    if eve:
        G.add_node("Attacker")
        G.add_edge(sender, "Attacker")
        G.add_edge("Attacker", "Quantum Channel")
    else:
        G.add_edge(sender, "Quantum Channel")

    G.add_edge("Quantum Channel", receiver)

    net = Network(height="500px", width="100%", bgcolor="#0f172a", font_color="white")

    for node in G.nodes:
        net.add_node(node, label=node)

    for edge in G.edges:
        net.add_edge(edge[0], edge[1])

    with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as temp_file:
        net.save_graph(temp_file.name)
        html_content = open(temp_file.name, 'r', encoding='utf-8').read()

    components.html(html_content, height=520)

    st.markdown("## ⚔ Classical vs Quantum Security")

    left, right = st.columns(2)

    with left:
        st.markdown("""
<div class='card'>
<h3>Classical Security</h3>
<ul>
<li>Messages may be copied silently</li>
<li>Security based on computational complexity</li>
<li>Harder to detect interception</li>
</ul>
</div>
""", unsafe_allow_html=True)

    with right:
        st.markdown("""
<div class='card'>
<h3>Quantum Security</h3>
<ul>
<li>Measurement disturbs quantum states</li>
<li>Interception becomes detectable</li>
<li>Security enforced through physics</li>
</ul>
</div>
""", unsafe_allow_html=True)

    st.markdown("## 🔑 Final Shared Key")

    st.code(''.join(map(str, alice_key.tolist())))

else:

    st.markdown("""
<div class='card'>
<h2>🚀 How to Use QuantumNet</h2>

1. Select a real-world scenario.
2. Choose secure or intercepted channel.
3. Launch the simulation.
4. Observe how quantum communication responds.

This demonstrates how future quantum communication systems may detect interception attempts through quantum state disturbance.
</div>
""", unsafe_allow_html=True)
