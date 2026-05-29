import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Продажі | Старий Млин", page_icon="💰", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

sales = pd.read_csv("data/sales.csv")
sales["date"] = pd.to_datetime(sales["date"])

revenue = sales["revenue"].sum()
profit = sales["profit"].sum()
orders = sales["orders"].sum()
avg_check = int(sales["avg_check"].mean())

# HEADER
st.markdown("""
<div style='background: linear-gradient(135deg, #1a1a2e, #16213e); padding: 30px; border-radius: 20px; margin-bottom: 24px; border: 1px solid #ff6b6b33;'>
    <h1 style='color:white; margin:0; font-size:2.2rem;'>💰 Аналіз продажів</h1>
    <p style='color:#888; margin:6px 0 0 0;'>Ресторан «Старий Млин» • Квітень 2026</p>
</div>
""", unsafe_allow_html=True)

# KPI
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Загальний дохід", f"{revenue:,} грн", "+13%")
c2.metric("📈 Загальний прибуток", f"{profit:,} грн", "+15%")
c3.metric("🧾 Замовлень", orders, "+8%")
c4.metric("🛒 Середній чек", f"{avg_check} грн", "+2%")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["📈 Динаміка", "📊 Порівняння", "🏆 Рекорди", "📋 Таблиця"])

with tab1:
    col_a, col_b = st.columns(2)

    with col_a:
        fig_rev = px.area(sales, x="date", y="revenue", title="Дохід по днях",
                          color_discrete_sequence=["#ff6b6b"])
        fig_rev.update_traces(fill="tozeroy", fillcolor="rgba(255,107,107,0.15)", line_width=3)
        fig_rev.update_layout(paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B", font_color="white",
                               xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"))
        st.plotly_chart(fig_rev, use_container_width=True)

    with col_b:
        fig_prof = px.area(sales, x="date", y="profit", title="Прибуток по днях",
                           color_discrete_sequence=["#4ade80"])
        fig_prof.update_traces(fill="tozeroy", fillcolor="rgba(74,222,128,0.15)", line_width=3)
        fig_prof.update_layout(paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B", font_color="white",
                                xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"))
        st.plotly_chart(fig_prof, use_container_width=True)

    fig_orders = px.bar(sales, x="date", y="orders", title="Замовлення по днях",
                        color="orders", color_continuous_scale="Reds")
    fig_orders.update_layout(paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B", font_color="white",
                              xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"),
                              coloraxis_showscale=False)
    st.plotly_chart(fig_orders, use_container_width=True)

with tab2:
    fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
    fig_combo.add_trace(go.Bar(x=sales["date"], y=sales["revenue"], name="Дохід",
                               marker_color="#ff6b6b", opacity=0.75), secondary_y=False)
    fig_combo.add_trace(go.Scatter(x=sales["date"], y=sales["profit"], name="Прибуток",
                                   line=dict(color="#4ade80", width=3), mode="lines+markers"), secondary_y=True)
    fig_combo.update_layout(title="Дохід vs Прибуток", paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
                             font_color="white", legend=dict(bgcolor="#1B1B1B"),
                             xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"))
    st.plotly_chart(fig_combo, use_container_width=True)

    fig_check = px.line(sales, x="date", y="avg_check", title="Середній чек по днях",
                        markers=True, color_discrete_sequence=["#60a5fa"])
    fig_check.update_traces(line_width=3, marker_size=8)
    fig_check.update_layout(paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B", font_color="white",
                             xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"))
    st.plotly_chart(fig_check, use_container_width=True)

with tab3:
    best = sales.loc[sales["revenue"].idxmax()]
    worst = sales.loc[sales["revenue"].idxmin()]
    best_orders = sales.loc[sales["orders"].idxmax()]

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,#1a2e1a,#162e16); border:1px solid #4ade8044; border-radius:16px; padding:24px;'>
            <h3 style='color:#4ade80; margin:0;'>🏆 Найкращий день</h3>
            <p style='color:white; font-size:1.5rem; font-weight:800; margin:8px 0;'>{best['date'].strftime('%d.%m.%Y')}</p>
            <p style='color:#888; margin:0;'>Дохід: <span style='color:#4ade80;'>{best['revenue']:,} грн</span></p>
            <p style='color:#888; margin:0;'>Замовлень: <span style='color:white;'>{best['orders']}</span></p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,#2e1a1a,#2e1616); border:1px solid #ff6b6b44; border-radius:16px; padding:24px;'>
            <h3 style='color:#ff6b6b; margin:0;'>📉 Найгірший день</h3>
            <p style='color:white; font-size:1.5rem; font-weight:800; margin:8px 0;'>{worst['date'].strftime('%d.%m.%Y')}</p>
            <p style='color:#888; margin:0;'>Дохід: <span style='color:#ff6b6b;'>{worst['revenue']:,} грн</span></p>
            <p style='color:#888; margin:0;'>Замовлень: <span style='color:white;'>{worst['orders']}</span></p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    r1, r2, r3 = st.columns(3)
    r1.metric("Максимальний дохід за день", f"{sales['revenue'].max():,} грн")
    r2.metric("Максимальний прибуток за день", f"{sales['profit'].max():,} грн")
    r3.metric("Найбільше замовлень за день", best_orders["orders"])

with tab4:
    st.dataframe(
        sales.sort_values("revenue", ascending=False).style.background_gradient(
            subset=["revenue", "profit"], cmap="Reds"),
        use_container_width=True
    )
    csv = sales.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Завантажити CSV", csv, "sales.csv", "text/csv")
