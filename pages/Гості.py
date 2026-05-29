import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Гості | Старий Млин", page_icon="👥", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

guests = pd.read_csv("data/guests.csv")
guests["date"] = pd.to_datetime(guests["date"])

guest_count = guests["guests"].sum()
avg_guests = int(guests["guests"].mean())
max_guests = guests["guests"].max()
min_guests = guests["guests"].min()
morning_total = guests["morning"].sum()
afternoon_total = guests["afternoon"].sum()
evening_total = guests["evening"].sum()

# HEADER
st.markdown("""
<div style='background: linear-gradient(135deg, #1a1a2e, #16213e); padding: 30px; border-radius: 20px; margin-bottom: 24px; border: 1px solid #60a5fa33;'>
    <h1 style='color:white; margin:0; font-size:2.2rem;'>👥 Аналіз гостей</h1>
    <p style='color:#888; margin:6px 0 0 0;'>Ресторан «Старий Млин» • Квітень 2026</p>
</div>
""", unsafe_allow_html=True)

# KPI
c1, c2, c3, c4 = st.columns(4)
c1.metric("👥 Всього гостей", f"{guest_count:,}", "+9%")
c2.metric("📅 Середньо на день", avg_guests, "+2")
c3.metric("🔝 Максимум за день", max_guests)
c4.metric("📉 Мінімум за день", min_guests)

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📈 Трафік", "🕐 По часу доби", "📊 Порівняння", "📋 Таблиця"])

with tab1:
    fig_main = go.Figure()
    fig_main.add_trace(go.Scatter(
        x=guests["date"], y=guests["guests"],
        fill="tozeroy", name="Гості",
        line=dict(color="#60a5fa", width=3),
        fillcolor="rgba(96,165,250,0.15)",
        mode="lines+markers", marker_size=8
    ))
    fig_main.update_layout(
        title="Загальний трафік гостей",
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", height=400,
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_main, use_container_width=True)

    # Heatmap-style bar
    fig_bar = px.bar(
        guests, x="date", y="guests",
        color="guests", color_continuous_scale="Blues",
        title="Відвідуваність по днях"
    )
    fig_bar.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", coloraxis_showscale=False,
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with tab2:
    fig_hours = go.Figure()
    fig_hours.add_trace(go.Scatter(
        x=guests["date"], y=guests["morning"],
        mode="lines+markers", name="🌅 Ранок",
        line=dict(color="#fbbf24", width=2), marker_size=7
    ))
    fig_hours.add_trace(go.Scatter(
        x=guests["date"], y=guests["afternoon"],
        mode="lines+markers", name="☀️ Обід",
        line=dict(color="#f97316", width=2), marker_size=7
    ))
    fig_hours.add_trace(go.Scatter(
        x=guests["date"], y=guests["evening"],
        mode="lines+markers", name="🌙 Вечір",
        line=dict(color="#a855f7", width=2), marker_size=7
    ))
    fig_hours.update_layout(
        title="Гості по частинах дня",
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", legend=dict(bgcolor="#1B1B1B"),
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_hours, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        fig_pie = px.pie(
            values=[morning_total, afternoon_total, evening_total],
            names=["🌅 Ранок", "☀️ Обід", "🌙 Вечір"],
            hole=0.55, title="Розподіл по часу доби",
            color_discrete_sequence=["#fbbf24", "#f97316", "#a855f7"]
        )
        fig_pie.update_layout(paper_bgcolor="#1B1B1B", font_color="white")
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        fig_period = px.bar(
            x=["🌅 Ранок", "☀️ Обід", "🌙 Вечір"],
            y=[morning_total, afternoon_total, evening_total],
            title="Сумарно по часу доби",
            color=["Ранок", "Обід", "Вечір"],
            color_discrete_sequence=["#fbbf24", "#f97316", "#a855f7"]
        )
        fig_period.update_layout(
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", showlegend=False,
            xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(fig_period, use_container_width=True)

with tab3:
    st.subheader("🔑 Ключові показники")
    m1, m2, m3 = st.columns(3)
    m1.metric("🌅 Ранкових гостей (всього)", morning_total)
    m2.metric("☀️ Обідніх гостей (всього)", afternoon_total)
    m3.metric("🌙 Вечірніх гостей (всього)", evening_total)

    best_day = guests.loc[guests["guests"].idxmax()]
    best_evening = guests.loc[guests["evening"].idxmax()]

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,#1a1a2e,#16213e); border:1px solid #60a5fa44; border-radius:16px; padding:24px;'>
            <h3 style='color:#60a5fa; margin:0;'>🏆 Найбільше гостей</h3>
            <p style='color:white; font-size:1.5rem; font-weight:800; margin:8px 0;'>{best_day['date'].strftime('%d.%m.%Y')}</p>
            <p style='color:#888; margin:0;'>Гостей: <span style='color:#60a5fa; font-weight:700;'>{best_day['guests']}</span></p>
            <p style='color:#888; margin:0;'>Вечір: <span style='color:#a855f7;'>{best_day['evening']}</span> | Обід: <span style='color:#f97316;'>{best_day['afternoon']}</span></p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,#1e1a2e,#1a1628); border:1px solid #a855f744; border-radius:16px; padding:24px;'>
            <h3 style='color:#a855f7; margin:0;'>🌙 Рекордний вечір</h3>
            <p style='color:white; font-size:1.5rem; font-weight:800; margin:8px 0;'>{best_evening['date'].strftime('%d.%m.%Y')}</p>
            <p style='color:#888; margin:0;'>Вечірніх гостей: <span style='color:#a855f7; font-weight:700;'>{best_evening['evening']}</span></p>
            <p style='color:#888; margin:0;'>Всього того дня: <span style='color:white;'>{best_evening['guests']}</span></p>
        </div>
        """, unsafe_allow_html=True)

with tab4:
    st.dataframe(guests, use_container_width=True)
    csv = guests.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Завантажити CSV", csv, "guests.csv", "text/csv")
