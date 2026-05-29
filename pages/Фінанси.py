import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Фінанси | Старий Млин", page_icon="📈", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

sales = pd.read_csv("data/sales.csv")
expenses = pd.read_csv("data/expenses.csv")
sales["date"] = pd.to_datetime(sales["date"])

revenue = sales["revenue"].sum()
profit = sales["profit"].sum()
total_expenses = expenses["amount"].sum()
clean_profit = revenue - total_expenses
margin = round(clean_profit / revenue * 100, 1)
expense_ratio = round(total_expenses / revenue * 100, 1)

# HEADER
st.markdown("""
<div style='background: linear-gradient(135deg, #1a2e20, #162818); padding: 30px; border-radius: 20px; margin-bottom: 24px; border: 1px solid #4ade8033;'>
    <h1 style='color:white; margin:0; font-size:2.2rem;'>📈 Фінансовий аналіз</h1>
    <p style='color:#888; margin:6px 0 0 0;'>Ресторан «Старий Млин» • Квітень 2026</p>
</div>
""", unsafe_allow_html=True)

# KPI
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Загальний дохід", f"{revenue:,} грн", "+13%")
c2.metric("💸 Загальні витрати", f"{total_expenses:,} грн")
c3.metric("✅ Чистий прибуток", f"{clean_profit:,} грн", "+18%")
c4.metric("📊 Маржа прибутку", f"{margin}%", "+2.1%")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["💸 Витрати", "📈 Динаміка", "⚖️ Баланс", "📋 Деталі"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        pie_exp = px.pie(
            expenses, names="category", values="amount",
            hole=0.55, title="Структура витрат",
            color_discrete_sequence=px.colors.sequential.Blues_r
        )
        pie_exp.update_layout(paper_bgcolor="#1B1B1B", font_color="white")
        st.plotly_chart(pie_exp, use_container_width=True)

    with col2:
        bar_exp = px.bar(
            expenses.sort_values("amount", ascending=True),
            x="amount", y="category", orientation="h",
            title="Витрати по категоріях",
            color="amount", color_continuous_scale="Blues"
        )
        bar_exp.update_layout(
            paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
            font_color="white", coloraxis_showscale=False,
            xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
        )
        st.plotly_chart(bar_exp, use_container_width=True)

    # Expense cards
    st.divider()
    cols = st.columns(len(expenses))
    for col, (_, row) in zip(cols, expenses.iterrows()):
        pct = round(row["amount"] / total_expenses * 100, 1)
        with col:
            st.markdown(f"""
            <div style='background:#1a1a1a; border:1px solid #2a2a2a; border-radius:14px; padding:16px; text-align:center;'>
                <div style='color:#888; font-size:0.75rem; margin-bottom:6px;'>{row['category']}</div>
                <div style='color:white; font-weight:800; font-size:1.1rem;'>{row['amount']:,} грн</div>
                <div style='color:#60a5fa; font-size:0.85rem;'>{pct}%</div>
            </div>
            """, unsafe_allow_html=True)

with tab2:
    fig_dyn = make_subplots(rows=2, cols=1, shared_xaxes=True,
                            subplot_titles=("Дохід (грн)", "Прибуток (грн)"), vertical_spacing=0.1)
    fig_dyn.add_trace(go.Scatter(
        x=sales["date"], y=sales["revenue"], fill="tozeroy",
        name="Дохід", line=dict(color="#ff6b6b", width=3),
        fillcolor="rgba(255,107,107,0.15)"
    ), row=1, col=1)
    fig_dyn.add_trace(go.Scatter(
        x=sales["date"], y=sales["profit"], fill="tozeroy",
        name="Прибуток", line=dict(color="#4ade80", width=3),
        fillcolor="rgba(74,222,128,0.15)"
    ), row=2, col=1)
    fig_dyn.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", height=500, legend=dict(bgcolor="#1B1B1B"),
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"),
        xaxis2=dict(gridcolor="#2a2a2a"), yaxis2=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_dyn, use_container_width=True)

with tab3:
    # Waterfall chart
    fig_waterfall = go.Figure(go.Waterfall(
        name="Баланс",
        orientation="v",
        measure=["absolute", "relative", "relative", "relative", "relative", "relative", "relative", "total"],
        x=["Дохід"] + list(expenses["category"]) + ["Чистий прибуток"],
        y=[revenue] + [-a for a in expenses["amount"]] + [clean_profit],
        connector={"line": {"color": "#444"}},
        increasing={"marker": {"color": "#4ade80"}},
        decreasing={"marker": {"color": "#ff6b6b"}},
        totals={"marker": {"color": "#60a5fa"}}
    ))
    fig_waterfall.update_layout(
        title="Водоспад фінансів",
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_waterfall, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        if clean_profit > 0:
            st.success(f"✅ Бізнес прибутковий! Чистий прибуток: **{clean_profit:,} грн**")
        else:
            st.error(f"❌ Збитки: **{clean_profit:,} грн**")
        st.info(f"📊 Витрати становлять **{expense_ratio}%** від доходу")

    with col2:
        biggest = expenses.loc[expenses["amount"].idxmax()]
        st.warning(f"⚠️ Найбільша стаття витрат: **{biggest['category']}** — {biggest['amount']:,} грн ({round(biggest['amount']/total_expenses*100,1)}%)")
        st.info("💡 Рекомендується збільшити продажі напоїв для покращення маржі")

with tab4:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📋 Витрати по категоріях")
        expenses_display = expenses.copy()
        expenses_display["% від загального"] = (expenses["amount"] / total_expenses * 100).round(1)
        st.dataframe(expenses_display, use_container_width=True)

    with col2:
        st.subheader("📊 Зведений звіт")
        summary = pd.DataFrame({
            "Показник": ["Дохід", "Витрати", "Валовий прибуток", "Маржа", "Витрати/Дохід"],
            "Значення": [f"{revenue:,} грн", f"{total_expenses:,} грн",
                        f"{clean_profit:,} грн", f"{margin}%", f"{expense_ratio}%"],
            "Статус": ["✅", "⚠️", "✅" if clean_profit > 0 else "❌", "✅", "✅"]
        })
        st.dataframe(summary, use_container_width=True)

    csv = sales.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Завантажити звіт CSV", csv, "finance_report.csv", "text/csv")
