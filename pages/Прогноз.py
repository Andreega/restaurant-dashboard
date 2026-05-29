import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import timedelta

st.set_page_config(page_title="Прогноз | Старий Млин", page_icon="🔮", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

sales = pd.read_csv("data/sales.csv")
guests = pd.read_csv("data/guests.csv")
sales["date"] = pd.to_datetime(sales["date"])
guests["date"] = pd.to_datetime(guests["date"])

# Прогноз лінійний
days = np.arange(len(sales))
rev_coef = np.polyfit(days, sales["revenue"], 1)
prof_coef = np.polyfit(days, sales["profit"], 1)
guest_coef = np.polyfit(days, guests["guests"], 1)
orders_coef = np.polyfit(days, sales["orders"], 1)

future_days = np.arange(len(sales), len(sales) + 30)
future_dates = [sales["date"].max() + timedelta(days=i+1) for i in range(30)]

future_revenue = np.polyval(rev_coef, future_days)
future_profit = np.polyval(prof_coef, future_days)
future_guests = np.polyval(guest_coef, future_days)
future_orders = np.polyval(orders_coef, future_days)

monthly_rev = int(future_revenue.sum())
monthly_prof = int(future_profit.sum())
avg_guests_f = int(future_guests.mean())
avg_orders_f = int(future_orders.mean())

current_rev = sales["revenue"].sum()
current_prof = sales["profit"].sum()

rev_growth = round((monthly_rev - current_rev) / current_rev * 100, 1)
prof_growth = round((monthly_prof - current_prof) / current_prof * 100, 1)
guest_growth = avg_guests_f - int(guests["guests"].mean())

# HEADER
st.markdown("""
<div style='background: linear-gradient(135deg, #1a1a2e, #2e1a2e); padding: 30px; border-radius: 20px; margin-bottom: 24px; border: 1px solid #a855f733;'>
    <h1 style='color:white; margin:0; font-size:2.2rem;'>🔮 Прогноз на травень 2026</h1>
    <p style='color:#888; margin:6px 0 0 0;'>Ресторан «Старий Млин» • Лінійна модель прогнозування</p>
</div>
""", unsafe_allow_html=True)

# KPI
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Прогноз доходу (місяць)", f"{monthly_rev:,} грн", f"+{rev_growth}%")
c2.metric("📈 Прогноз прибутку (місяць)", f"{monthly_prof:,} грн", f"+{prof_growth}%")
c3.metric("👥 Прогноз гостей/день", avg_guests_f, f"+{guest_growth}")
c4.metric("🧾 Прогноз замовлень/день", avg_orders_f, f"+{avg_orders_f - int(sales['orders'].mean())}")

st.divider()

tab1, tab2, tab3 = st.tabs(["📈 Графіки прогнозу", "📋 Таблиця прогнозу", "💡 Рекомендації"])

with tab1:
    # Revenue forecast
    fig_rev = go.Figure()
    fig_rev.add_trace(go.Scatter(
        x=sales["date"], y=sales["revenue"],
        name="📊 Факт", line=dict(color="#ff6b6b", width=3),
        mode="lines+markers", marker_size=6
    ))
    fig_rev.add_trace(go.Scatter(
        x=future_dates, y=future_revenue,
        name="🔮 Прогноз", line=dict(color="#ff6b6b", width=2, dash="dot"),
        fill="tozeroy", fillcolor="rgba(255,107,107,0.08)"
    ))
    fig_rev.add_vline(x=str(sales["date"].max()), line_dash="dash", line_color="#555",
                      annotation_text="Сьогодні", annotation_font_color="#888")

    fig_rev.update_layout(
        title="Прогноз доходу",
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", legend=dict(bgcolor="#1B1B1B"),
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_rev, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        # Profit forecast
        fig_prof = go.Figure()
        fig_prof.add_trace(go.Scatter(
            x=sales["date"], y=sales["profit"],
            name="📊 Факт", line=dict(color="#4ade80", width=3), mode="lines+markers", marker_size=6
        ))
        fig_prof.add_trace(go.Scatter(
            x=future_dates, y=future_profit,
            name="🔮 Прогноз", line=dict(color="#4ade80", width=2, dash="dot"),
            fill="tozeroy", fillcolor="rgba(74,222,128,0.08)"
        ))
        fig_prof.update_layout(
            title="Прогноз прибутку",
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", legend=dict(bgcolor="#1B1B1B"),
            xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(fig_prof, use_container_width=True)

    with col2:
        # Guest forecast
        fig_g = go.Figure()
        fig_g.add_trace(go.Scatter(
            x=guests["date"], y=guests["guests"],
            name="📊 Факт", line=dict(color="#60a5fa", width=3), mode="lines+markers", marker_size=6
        ))
        fig_g.add_trace(go.Scatter(
            x=future_dates, y=future_guests,
            name="🔮 Прогноз", line=dict(color="#60a5fa", width=2, dash="dot"),
            fill="tozeroy", fillcolor="rgba(96,165,250,0.08)"
        ))
        fig_g.update_layout(
            title="Прогноз відвідуваності",
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", legend=dict(bgcolor="#1B1B1B"),
            xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(fig_g, use_container_width=True)

with tab2:
    forecast_df = pd.DataFrame({
        "📅 Дата": [d.strftime("%d.%m.%Y") for d in future_dates],
        "💰 Дохід (грн)": future_revenue.astype(int),
        "📈 Прибуток (грн)": future_profit.astype(int),
        "👥 Гості": future_guests.astype(int),
        "🧾 Замовлення": future_orders.astype(int)
    })
    st.dataframe(forecast_df, use_container_width=True)
    csv = forecast_df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Завантажити прогноз CSV", csv, "forecast.csv", "text/csv")

with tab3:
    st.markdown("""
    <div style='display:grid; grid-template-columns:1fr 1fr; gap:16px;'>
    """, unsafe_allow_html=True)

    recs = [
        ("✅", "#4ade80", "Очікується зростання", f"Прогноз показує +{rev_growth}% доходу та +{prof_growth}% прибутку у травні."),
        ("👥", "#60a5fa", "Збільшити персонал", "Рекомендується додати 1-2 офіціантів у вечірні зміни через очікуване зростання відвідуваності."),
        ("☕", "#fbbf24", "Розширити меню напоїв", "Напої мають найвищу маржинальність. Додавання сезонних позицій збільшить прибуток."),
        ("📣", "#f97316", "Маркетингова кампанія", "Запустити акцію у вихідні для залучення більшої кількості гостей у денний час."),
        ("🏷️", "#a855f7", "Програма лояльності", "Впровадити картки постійного клієнта для збільшення повторних відвідувань."),
        ("📦", "#ff6b6b", "Оптимізувати закупки", "Переглянути умови з постачальниками для зниження собівартості основних страв."),
    ]

    for icon, color, title, text in recs:
        st.markdown(f"""
        <div style='background:#1a1a1a; border:1px solid {color}33; border-radius:14px; padding:18px; margin-bottom:12px;'>
            <div style='color:{color}; font-weight:700; font-size:1rem; margin-bottom:6px;'>{icon} {title}</div>
            <div style='color:#ccc; font-size:0.9rem;'>{text}</div>
        </div>
        """, unsafe_allow_html=True)

    st.info("ℹ️ Прогноз базується на лінійному тренді квітня 2026. Для точніших результатів рекомендується накопичити дані за 3+ місяці.")
