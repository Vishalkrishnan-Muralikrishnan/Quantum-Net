import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import networkx as nx
from pyvis.network import Network
import tempfile
import streamlit.components.v1 as components
import random
from math import cos, sin, pi

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="QuantumMind",
    page_icon="🧠",
    layout="wide"
)

# -------------------------------------------------------
# ADVANCED COLORFUL UI
# -------------------------------------------------------

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.stApp {
    background:
    radial-gradient(circle at top left,#ff7b00 0%,transparent 25%),
    radial-gradient(circle at top right,#ff006e 0%,transparent 25%),
    radial-gradient(circle at bottom left,#8338ec 0%,transparent 25%),
    linear-gradient(135deg,#140d0d,#1a1a2e,#111827);
    color: white;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

h1 {
    font-size: 4rem !important;
    font-weight: 700 !important;
    background: linear-gradient(90deg,#ff9e00,#ff006e,#8338ec);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

h2,h3 {
    color: #ffb703;
}

.card {
    background: rgba(255,255,255,0.07);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 24px;
    padding: 25px;
    box-shadow: 0px 0px 30px rgba(255,120,0,0.15);
    margin-bottom: 20px;
}

.metric-card {
    background: linear-gradient(
        135deg,
        rgba(255,119,0,0.15),
        rgba(131,56,236,0.15)
    );

    border-radius: 22px;
    padding: 20px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.08);
}

.insight-box {
    background: rgba(255,255,255,0.05);
    border-left: 6px solid #ff9e00;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 15px;
}

.stButton>button {
    background: linear-gradient(90deg,#ff7b00,#ff006e);
    color: white;
    border-radius: 18px;
    border: none;
    padding: 0.8rem 1.4rem;
    font-weight: bold;
    width: 100%;
    transition: 0.3s ease;
}

.stButton>button:hover {
    transform: scale(1.02);
    box-shadow: 0px 0px 20px rgba(255,100,0,0.5);
}

[data-testid="stMetricValue"] {
    color: #ffffff;
}

</style>
""",
    unsafe_allow_html=True
)
# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

st.title("🧠 QuantumMind")

st.caption(
    "Quantum Probability Decision Intelligence Simulator"
)

# -------------------------------------------------------
# HERO SECTION
# -------------------------------------------------------

st.markdown(
    """
<div class='card'>

<h2>⚛ What is QuantumMind?</h2>

QuantumMind explores how quantum probability
models may represent human decision-making
under uncertainty better than classical systems.

Instead of treating beliefs as fixed values,
QuantumMind models them as evolving probabilistic states.

Inspired by:
<b>Quantum Cognition</b>

</div>
""",
    unsafe_allow_html=True
)

# -------------------------------------------------------
# CONTROLS
# -------------------------------------------------------

st.markdown("## ⚙ Cognitive Simulation Controls")

c1, c2, c3, c4 = st.columns(4)

with c1:
    emotion = st.selectbox(
        "Emotional State",
        [
            "Neutral",
            "Fearful",
            "Optimistic",
            "Confused",
            "Aggressive"
        ]
    )

with c2:
    context_order = st.selectbox(
        "Information Order",
        [
            "Science First",
            "Politics First",
            "Finance First"
        ]
    )

with c3:
    uncertainty = st.slider(
        "Uncertainty Level",
        0.0,
        1.0,
        0.45
    )

with c4:
    social_pressure = st.slider(
        "Social Influence",
        0.0,
        1.0,
        0.55
    )

run = st.button(
    "🚀 Simulate Cognitive State"
)
# -------------------------------------------------------
# QUANTUM COGNITION ENGINE
# -------------------------------------------------------

emotion_map = {
    "Neutral": 0.5,
    "Fearful": 0.75,
    "Optimistic": 0.25,
    "Confused": 0.9,
    "Aggressive": 0.65
}

context_map = {
    "Science First": 0.2,
    "Politics First": 0.7,
    "Finance First": 0.5
}

if run:

    emotional_bias = emotion_map[emotion]
    context_bias = context_map[context_order]

    # Classical Model

    classical_probability = (
        0.4 * emotional_bias +
        0.3 * uncertainty +
        0.3 * social_pressure
    )

    classical_probability = min(
        max(classical_probability, 0),
        1
    )

    # Quantum-style interference

    phase = (
        emotional_bias +
        context_bias +
        uncertainty
    ) * pi

    quantum_probability = (
        classical_probability +
        0.25 * cos(phase) +
        0.15 * sin(2 * phase)
    )

    quantum_probability = min(
        max(quantum_probability, 0),
        1
    )

    interference_strength = abs(
        quantum_probability -
        classical_probability
    )
    # -------------------------------------------------------
    # ALERTS
    # -------------------------------------------------------

    if interference_strength > 0.25:

        st.warning(
            "⚠ Strong cognitive interference detected."
        )

    elif interference_strength > 0.1:

        st.info(
            "ℹ Moderate contextual influence detected."
        )

    else:

        st.success(
            "✅ Stable cognitive state detected."
        )

    # -------------------------------------------------------
    # METRICS
    # -------------------------------------------------------

    st.markdown("## 📊 Cognitive State Metrics")

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric(
            "Classical Prediction",
            f"{classical_probability * 100:.1f}%"
        )

    with m2:
        st.metric(
            "Quantum Prediction",
            f"{quantum_probability * 100:.1f}%"
        )

    with m3:
        st.metric(
            "Interference Strength",
            f"{interference_strength * 100:.1f}%"
        )

    with m4:

        stability = (
            "Stable"
            if interference_strength < 0.15
            else "Volatile"
        )

        st.metric(
            "Belief State",
            stability
        )
            # -------------------------------------------------------
    # BELIEF VISUALIZATION
    # -------------------------------------------------------

    st.markdown(
        "## 🌌 Belief State Visualization"
    )

    theta = np.linspace(0, 2*np.pi, 300)

    radius = (
        1
        + 0.3*np.sin(theta*3 + phase)
        + 0.2*np.cos(theta*5)
    )

    x = radius * np.cos(theta)
    y = radius * np.sin(theta)

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            fill='toself',
            mode='lines',
            name='Quantum Belief State'
        )
    )

    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=550,
        title='Dynamic Quantum Belief State Field'
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
        # -------------------------------------------------------
    # CLASSICAL VS QUANTUM
    # -------------------------------------------------------

    st.markdown(
        "## ⚔ Classical vs Quantum Decision Modeling"
    )

    compare = pd.DataFrame({
        'Model': ['Classical', 'Quantum'],
        'Probability': [
            classical_probability,
            quantum_probability
        ]
    })

    fig2 = px.bar(
        compare,
        x='Model',
        y='Probability',
        text='Probability'
    )

    fig2.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=450
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )
        # -------------------------------------------------------
    # INTERPRETATION PANEL
    # -------------------------------------------------------

    st.markdown(
        "## 🧠 AI Cognitive Interpretation"
    )

    interpretation = []

    if emotion == "Fearful":

        interpretation.append(
            "Fear-based contexts increased uncertainty."
        )

    if social_pressure > 0.7:

        interpretation.append(
            "Strong external influence altered beliefs."
        )

    if uncertainty > 0.7:

        interpretation.append(
            "High uncertainty created unstable cognition."
        )

    if context_order == "Politics First":

        interpretation.append(
            "Political priming affected decision pathways."
        )

    if not interpretation:

        interpretation.append(
            "Belief states remained relatively stable."
        )

    for line in interpretation:

        st.markdown(
            f'''
<div class="insight-box">
{line}
</div>
''',
            unsafe_allow_html=True
        )
            # -------------------------------------------------------
    # TIMELINE
    # -------------------------------------------------------

    st.markdown(
        "## 📈 Belief Evolution Timeline"
    )

    time = np.arange(0, 20)

    belief = []

    current = classical_probability

    for t in time:

        fluctuation = (
            0.08*np.sin(t + phase)
            + random.uniform(-0.03, 0.03)
        )

        current += fluctuation

        current = min(
            max(current, 0),
            1
        )

        belief.append(current)

    fig3 = go.Figure()

    fig3.add_trace(
        go.Scatter(
            x=time,
            y=belief,
            mode='lines+markers',
            name='Belief State'
        )
    )

    fig3.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=450,
        title='Evolution of Cognitive Belief State'
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

else:

    st.markdown(
        '''
<div class="card">

<h2>🧠 How QuantumMind Works</h2>

1. Select emotional/contextual states
2. Simulate probabilistic cognition
3. Compare classical vs quantum prediction
4. Observe contextual interference

QuantumMind explores quantum cognition —
an emerging field using quantum probability
to model complex human reasoning.

</div>
''',
        unsafe_allow_html=True
    )
