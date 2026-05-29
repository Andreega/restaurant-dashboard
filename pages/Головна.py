import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime

st.set_page_config(page_title="Головна | Старий Млин", page_icon="🍽", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

# ---------- DATA ----------
sales = pd.read_csv("data/sales.csv")
guests = pd.read_csv("data/guests.csv")
menu = pd.read_csv("data/menu.csv")
expenses = pd.read_csv("data/expenses.csv")

sales["date"] = pd.to_datetime(sales["date"])
guests["date"] = pd.to_datetime(guests["date"])

revenue = sales["revenue"].sum()
profit = sales["profit"].sum()
orders = sales["orders"].sum()
guest_count = guests["guests"].sum()
avg_check = int(sales["avg_check"].mean())
total_expenses = expenses["amount"].sum()
clean_profit = revenue - total_expenses
menu["dish_profit"] = (menu["price"] - menu["cost"]) * menu["sold"]
margin = round(clean_profit / revenue * 100, 1)

# ---------- HEADER ----------
st.markdown(f"""
<div style='background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
     padding: 36px 32px; border-radius: 24px; margin-bottom: 28px;
     border: 1px solid #ffffff11; position: relative; overflow: hidden;'>
    <div style='position:absolute; top:-40px; right:-40px; width:200px; height:200px;
         background: radial-gradient(circle, #ff6b6b22, transparent); border-radius:50%;'></div>
    <div style='position:absolute; bottom:-60px; left:30%; width:300px; height:300px;
         background: radial-gradient(circle, #60a5fa11, transparent); border-radius:50%;'></div>
    <div style='position:relative;'>
        <div style='display:flex; align-items:center; gap:16px; margin-bottom:12px;'>
            <span style='font-size:2.8rem;'>🍽</span>
            <div>
                <h1 style='color:white; margin:0; font-size:2.4rem; font-weight:900; letter-spacing:-1px;'>Старий Млин</h1>
                <p style='color:#aaa; margin:4px 0 0 0; font-size:1rem;'>Аналітичний дашборд ресторану</p>
            </div>
        </div>
        <div style='display:flex; gap:24px; margin-top:16px;'>
            <div style='background:#ffffff0d; border:1px solid #ffffff15; border-radius:10px; padding:8px 16px;'>
                <span style='color:#4ade80; font-weight:700;'>🟢 Ресторан працює</span>
            </div>
            <div style='background:#ffffff0d; border:1px solid #ffffff15; border-radius:10px; padding:8px 16px;'>
                <span style='color:#aaa;'>📅 Квітень 2026</span>
            </div>
            <div style='background:#ffffff0d; border:1px solid #ffffff15; border-radius:10px; padding:8px 16px;'>
                <span style='color:#aaa;'>⭐ Рейтинг: 4.8</span>
            </div>
            <div style='background:#ffffff0d; border:1px solid #ffffff15; border-radius:10px; padding:8px 16px;'>
                <span style='color:#aaa;'>🕐 10:00 – 23:00</span>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------- KPI ROW ----------
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("👥 Гості", f"{guest_count:,}", "+9%")
c2.metric("🧾 Замовлення", orders, "+8%")
c3.metric("💰 Дохід", f"{revenue:,} грн", "+13%")
c4.metric("📈 Прибуток", f"{profit:,} грн", "+15%")
c5.metric("🛒 Середній чек", f"{avg_check} грн", "+2%")

st.divider()

# ---------- AI LIVE CARDS ----------
st.markdown("### 🔥 Live аналітика")
ai1, ai2, ai3, ai4 = st.columns(4)

cards = [
    ("#ff6b6b", "📈", "Прогноз продажів", f"Очікується +18% доходу у вихідні"),
    ("#4ade80", "🍴", "Хіт меню", f"{menu.loc[menu['sold'].idxmax(), 'dish']} — лідер продажів"),
    ("#60a5fa", "👥", "Пік відвідуваності", "Найбільше гостей після 18:00"),
    ("#fbbf24", "💰", "Маржа місяця", f"{margin}% чистого прибутку"),
]

for col, (color, icon, title, text) in zip([ai1, ai2, ai3, ai4], cards):
    with col:
        st.markdown(f"""
        <div style='background: linear-gradient(145deg, #1e1e1e, #161616);
             border: 1px solid {color}33; border-left: 3px solid {color};
             border-radius: 14px; padding: 18px; height: 100px;'>
            <div style='color:{color}; font-size:1.3rem;'>{icon} <span style='font-weight:700; font-size:0.95rem;'>{title}</span></div>
            <div style='color:#ccc; font-size:0.85rem; margin-top:8px;'>{text}</div>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# ---------- CHARTS ROW 1 ----------
left, right = st.columns(2)

with left:
    fig_rev = go.Figure()
    fig_rev.add_trace(go.Scatter(
        x=sales["date"], y=sales["revenue"],
        fill="tozeroy", name="Дохід",
        line=dict(color="#ff6b6b", width=3),
        fillcolor="rgba(255,107,107,0.12)",
        mode="lines+markers", marker_size=7
    ))
    fig_rev.update_layout(
        title="💰 Динаміка доходу",
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", showlegend=False,
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"),
        margin=dict(t=40, b=20)
    )
    st.plotly_chart(fig_rev, use_container_width=True)

with right:
    fig_guests = px.bar(
        guests, x="date", y="guests",
        title="👥 Відвідуваність",
        color="guests", color_continuous_scale="Blues"
    )
    fig_guests.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", coloraxis_showscale=False,
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"),
        margin=dict(t=40, b=20)
    )
    st.plotly_chart(fig_guests, use_container_width=True)

# ---------- CHARTS ROW 2 ----------
col1, col2, col3 = st.columns(3)

with col1:
    pie_menu = px.pie(
        menu, names="category", values="sold",
        hole=0.55, title="🍽 Категорії меню",
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    pie_menu.update_layout(paper_bgcolor="#1B1B1B", font_color="white", margin=dict(t=40, b=0))
    st.plotly_chart(pie_menu, use_container_width=True)

with col2:
    top5 = menu.sort_values("sold", ascending=False).head(5)
    fig_top = px.bar(
        top5, x="sold", y="dish", orientation="h",
        title="🏆 ТОП-5 страв",
        color="sold", color_continuous_scale="Oranges"
    )
    fig_top.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", coloraxis_showscale=False,
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"),
        margin=dict(t=40, b=20)
    )
    st.plotly_chart(fig_top, use_container_width=True)

with col3:
    pie_exp = px.pie(
        expenses, names="category", values="amount",
        hole=0.55, title="💸 Структура витрат",
        color_discrete_sequence=px.colors.sequential.Blues_r
    )
    pie_exp.update_layout(paper_bgcolor="#1B1B1B", font_color="white", margin=dict(t=40, b=0))
    st.plotly_chart(pie_exp, use_container_width=True)

st.divider()

# ---------- REVENUE + PROFIT COMBO ----------
fig_combo = make_subplots(specs=[[{"secondary_y": True}]])
fig_combo.add_trace(go.Bar(
    x=sales["date"], y=sales["revenue"],
    name="💰 Дохід", marker_color="#ff6b6b", opacity=0.65
), secondary_y=False)
fig_combo.add_trace(go.Scatter(
    x=sales["date"], y=sales["profit"],
    name="📈 Прибуток", line=dict(color="#4ade80", width=3),
    mode="lines+markers", marker_size=8
), secondary_y=True)
fig_combo.update_layout(
    title="📊 Дохід та Прибуток",
    paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
    font_color="white", legend=dict(bgcolor="#1B1B1B", orientation="h", y=1.1),
    xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a"),
    margin=dict(t=60, b=20)
)
st.plotly_chart(fig_combo, use_container_width=True)

st.divider()

# ---------- BOTTOM ROW ----------
bot1, bot2, bot3 = st.columns(3)

with bot1:
    st.subheader("🪑 Статус столів")
    tables = [
        ("Стіл №1", True), ("Стіл №2", False),
        ("Стіл №3", True), ("Стіл №4", True),
        ("Стіл №5", False), ("VIP Стіл", False),
    ]
    for name, occupied in tables:
        color = "#ff6b6b" if occupied else "#4ade80"
        status = "🔴 Зайнято" if occupied else "🟢 Вільно"
        st.markdown(f"""
        <div style='background:#1a1a1a; border:1px solid {color}33; border-radius:10px;
             padding:10px 14px; margin-bottom:6px; display:flex; justify-content:space-between;'>
            <span style='color:white; font-weight:600;'>🪑 {name}</span>
            <span style='color:{color}; font-size:0.85rem;'>{status}</span>
        </div>
        """, unsafe_allow_html=True)

with bot2:
    st.subheader("📅 Бронювання")
    bookings = pd.DataFrame({
        "Ім'я": ["Іван", "Марія", "Олег", "Наталія"],
        "Стіл": [2, 5, 1, "VIP"],
        "Час": ["18:00", "19:30", "20:00", "21:00"],
        "Статус": ["✅", "✅", "⏳", "✅"]
    })
    st.dataframe(bookings, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("🌦 Live дані")
    w1, w2 = st.columns(2)
    w1.metric("🌡 Температура", "22°C")
    w2.metric("📊 Заповненість", "67%")
    w1.metric("📱 Онлайн броні", "12")
    w2.metric("🪑 Активних столів", "4")

with bot3:
    st.subheader("📍 Про ресторан")
    st.markdown("""
    <div style='background:#1a1a1a; border:1px solid #2a2a2a; border-radius:14px; padding:20px;'>
        <div style='color:white; font-size:1.2rem; font-weight:800; margin-bottom:12px;'>🍽 Старий Млин</div>
        <div style='color:#888; margin-bottom:8px;'>📍 м. Броди, Львівська область</div>
        <div style='color:#888; margin-bottom:8px;'>🍴 Українська кухня</div>
        <div style='color:#fbbf24; margin-bottom:8px;'>⭐⭐⭐⭐⭐ Рейтинг: 4.8</div>
        <div style='color:#888; margin-bottom:8px;'>🕒 Графік: 10:00 – 23:00</div>
        <div style='color:#888; margin-bottom:8px;'>📞 +38 (067) 123-45-67</div>
        <div style='border-top:1px solid #2a2a2a; margin-top:12px; padding-top:12px;'>
            <div style='color:#4ade80; font-size:0.85rem;'>✅ Є парковка • ✅ Банкети • ✅ WiFi</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.subheader("🔔 Сповіщення")
    st.warning("⚠️ Закінчується молоко на складі")
    st.success("✅ Фінансовий звіт оновлено")
    st.info("ℹ️ Очікується пік після 18:00")

