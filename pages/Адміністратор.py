import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Адміністратор | Старий Млин", page_icon="⚙", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if not st.session_state.get("logged"):
    st.error("🔐 Потрібна авторизація. Поверніться на головну сторінку.")
    st.stop()

sales = pd.read_csv("data/sales.csv")
guests = pd.read_csv("data/guests.csv")
menu = pd.read_csv("data/menu.csv")
expenses = pd.read_csv("data/expenses.csv")
menu["dish_profit"] = (menu["price"] - menu["cost"]) * menu["sold"]

revenue = sales["revenue"].sum()
profit = sales["profit"].sum()
total_expenses = expenses["amount"].sum()
clean_profit = revenue - total_expenses
guest_count = guests["guests"].sum()
avg_check = int(sales["avg_check"].mean())
orders = sales["orders"].sum()

# HEADER
st.markdown("""
<div style='background: linear-gradient(135deg, #1a1a1a, #222); padding: 30px; border-radius: 20px; margin-bottom: 24px; border: 1px solid #ff6b6b44;'>
    <div style='display:flex; align-items:center; gap:16px;'>
        <div style='font-size:2.5rem;'>⚙</div>
        <div>
            <h1 style='color:white; margin:0; font-size:2.2rem;'>Панель адміністратора</h1>
            <p style='color:#888; margin:4px 0 0 0;'>Ресторан «Старий Млин» • Повний контроль</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["📊 KPI", "➕ Дані", "👨‍🍳 Персонал", "🪑 Столи", "📦 Склад", "📁 Файли"])

# ---- TAB 1: KPI ----
with tab1:
    st.subheader("📊 Ключові показники")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("💰 Загальний дохід", f"{revenue:,} грн", "+13%")
    k2.metric("✅ Чистий прибуток", f"{clean_profit:,} грн", "+18%")
    k3.metric("👥 Кількість гостей", f"{guest_count:,}", "+9%")
    k4.metric("🛒 Середній чек", f"{avg_check} грн", "+2%")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        kpi_data = pd.DataFrame({
            "Показник": ["Дохід", "Витрати", "Чистий прибуток", "Маржа", "Гості", "Замовлення", "Середній чек"],
            "Значення": [f"{revenue:,} грн", f"{total_expenses:,} грн", f"{clean_profit:,} грн",
                        f"{round(clean_profit/revenue*100,1)}%", guest_count, orders, f"{avg_check} грн"],
            "Статус": ["✅", "⚠️", "✅", "✅", "✅", "✅", "✅"]
        })
        st.dataframe(kpi_data, use_container_width=True)

    with col2:
        st.subheader("📡 Стан систем")
        systems = [
            ("✅", "#4ade80", "Database", "Online"),
            ("✅", "#4ade80", "Analytics", "Active"),
            ("✅", "#4ade80", "AI Module", "Connected"),
            ("✅", "#4ade80", "Backup", "Completed"),
            ("⚠️", "#fbbf24", "Load", "High after 18:00"),
        ]
        for icon, color, name, status in systems:
            st.markdown(f"""
            <div style='background:#1a1a1a; border:1px solid {color}33; border-radius:10px; padding:12px 16px; margin-bottom:8px; display:flex; justify-content:space-between; align-items:center;'>
                <span style='color:white; font-weight:600;'>{icon} {name}</span>
                <span style='color:{color}; font-size:0.85rem;'>{status}</span>
            </div>
            """, unsafe_allow_html=True)

# ---- TAB 2: FORMS ----
with tab2:
    col_f1, col_f2 = st.columns(2)

    with col_f1:
        st.subheader("💰 Додати продаж")
        with st.form("sales_form"):
            sale_date = st.date_input("📅 Дата")
            s1, s2 = st.columns(2)
            sale_orders = s1.number_input("🧾 Замовлення", 0)
            sale_revenue = s2.number_input("💰 Дохід (грн)", 0)
            s3, s4 = st.columns(2)
            sale_profit = s3.number_input("📈 Прибуток (грн)", 0)
            sale_avg = s4.number_input("🛒 Середній чек (грн)", 0)
            if st.form_submit_button("💾 Зберегти продаж", use_container_width=True):
                st.success("✅ Продаж успішно додано!")

    with col_f2:
        st.subheader("👥 Додати гостей")
        with st.form("guest_form"):
            guest_date = st.date_input("📅 Дата")
            guest_total = st.number_input("👥 Всього гостей", 0)
            g1, g2, g3 = st.columns(3)
            morning = g1.number_input("🌅 Ранок", 0)
            afternoon = g2.number_input("☀️ Обід", 0)
            evening = g3.number_input("🌙 Вечір", 0)
            if st.form_submit_button("💾 Зберегти гостей", use_container_width=True):
                st.success("✅ Гостей успішно додано!")

    st.divider()
    st.subheader("🍴 Управління меню")
    col_m1, col_m2 = st.columns([1, 2])
    with col_m1:
        selected_cat = st.selectbox("Категорія", menu["category"].unique())
    filtered_menu = menu[menu["category"] == selected_cat]
    st.dataframe(filtered_menu, use_container_width=True)

# ---- TAB 3: STAFF ----
with tab3:
    st.subheader("👨‍🍳 Управління персоналом")

    employees = {
        "Іван Петренко": {"role": "Офіціант", "shift": "День", "tables": 28, "rating": 4.9, "sales": 21500},
        "Марія Коваль": {"role": "Адміністратор", "shift": "Вечір", "tables": 31, "rating": 4.8, "sales": 24200},
        "Олег Бондар": {"role": "Кухар", "shift": "День", "tables": 22, "rating": 4.7, "sales": 18900},
        "Наталія Шевченко": {"role": "Бармен", "shift": "Вечір", "tables": 35, "rating": 5.0, "sales": 27800},
    }

    emp = st.selectbox("Оберіть працівника", list(employees.keys()))
    data = employees[emp]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("👔 Посада", data["role"])
    col2.metric("🪑 Обслужено столів", data["tables"])
    col3.metric("⭐ Рейтинг", data["rating"])
    col4.metric("💰 Продажі", f"{data['sales']:,} грн")

    st.divider()

    emp_df = pd.DataFrame([
        {"Працівник": name, "Посада": d["role"], "Зміна": d["shift"],
         "Столів": d["tables"], "Рейтинг": d["rating"], "Продажі": f"{d['sales']:,} грн"}
        for name, d in employees.items()
    ])
    st.dataframe(emp_df, use_container_width=True)

    st.divider()
    st.subheader("📈 Рейтинг персоналу")
    fig_staff = px.bar(
        x=list(employees.keys()),
        y=[d["sales"] for d in employees.values()],
        color=[d["rating"] for d in employees.values()],
        color_continuous_scale="Greens",
        title="Продажі по працівниках"
    )
    fig_staff.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", coloraxis_showscale=False,
        xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_staff, use_container_width=True)

# ---- TAB 4: TABLES ----
with tab4:
    st.subheader("🪑 Статус столів ресторану")

    tables = {
        "Стіл №1": {"seats": 2, "occupied": True, "guest": "Іван", "time": "18:30"},
        "Стіл №2": {"seats": 2, "occupied": False, "guest": "-", "time": "-"},
        "Стіл №3": {"seats": 4, "occupied": True, "guest": "Марія", "time": "19:00"},
        "Стіл №4": {"seats": 4, "occupied": True, "guest": "Олег", "time": "19:15"},
        "Стіл №5": {"seats": 6, "occupied": False, "guest": "-", "time": "-"},
        "Стіл №6": {"seats": 6, "occupied": True, "guest": "Сімейне", "time": "18:00"},
        "VIP Стіл": {"seats": 8, "occupied": False, "guest": "-", "time": "-"},
    }

    occupied = sum(1 for t in tables.values() if t["occupied"])

    o1, o2, o3 = st.columns(3)
    o1.metric("🔴 Зайнято", occupied)
    o2.metric("🟢 Вільно", len(tables) - occupied)
    o3.metric("📊 Завантаженість", f"{round(occupied/len(tables)*100)}%")

    st.divider()

    cols = st.columns(4)
    for i, (name, info) in enumerate(tables.items()):
        with cols[i % 4]:
            color = "#ff6b6b" if info["occupied"] else "#4ade80"
            status = "🔴 Зайнято" if info["occupied"] else "🟢 Вільно"
            guest_info = f"👤 {info['guest']} • 🕐 {info['time']}" if info["occupied"] else "Доступний"
            st.markdown(f"""
            <div style='background:#1a1a1a; border:2px solid {color}44; border-radius:14px; padding:16px; margin-bottom:12px; text-align:center;'>
                <div style='font-size:1.8rem;'>🪑</div>
                <div style='color:white; font-weight:700; margin:6px 0 4px;'>{name}</div>
                <div style='color:#888; font-size:0.8rem; margin-bottom:6px;'>{info['seats']} місць</div>
                <div style='color:{color}; font-size:0.85rem; font-weight:600;'>{status}</div>
                <div style='color:#666; font-size:0.75rem; margin-top:4px;'>{guest_info}</div>
            </div>
            """, unsafe_allow_html=True)

    st.divider()
    st.subheader("📅 Бронювання")
    bookings = pd.DataFrame({
        "Ім'я": ["Іван", "Марія", "Олег", "Наталія"],
        "Стіл": [2, 5, 1, "VIP"],
        "Час": ["18:00", "19:30", "20:00", "21:00"],
        "Гостей": [2, 4, 3, 6],
        "Статус": ["✅ Підтверджено", "✅ Підтверджено", "⏳ Очікує", "✅ Підтверджено"]
    })
    st.dataframe(bookings, use_container_width=True)

# ---- TAB 5: INVENTORY ----
with tab5:
    st.subheader("📦 Склад ресторану")

    inventory = pd.DataFrame({
        "Продукт": ["Кава", "Молоко", "М'ясо", "Сир", "Овочі", "Борошно", "Яйця", "Вершки"],
        "Залишок": [12, 8, 15, 6, 20, 25, 30, 10],
        "Мін. норма": [10, 15, 10, 10, 15, 20, 20, 12],
        "Одиниця": ["кг", "л", "кг", "кг", "кг", "кг", "шт", "л"]
    })
    inventory["Статус"] = inventory.apply(
        lambda r: "⚠️ Мало" if r["Залишок"] < r["Мін. норма"] else "✅ OK", axis=1
    )

    st.dataframe(inventory, use_container_width=True)

    low_stock = inventory[inventory["Статус"] == "⚠️ Мало"]
    if len(low_stock) > 0:
        for _, row in low_stock.iterrows():
            st.warning(f"⚠️ **{row['Продукт']}** — залишок {row['Залишок']} {row['Одиниця']} (норма: {row['Мін. норма']})")

    fig_inv = px.bar(
        inventory, x="Продукт", y="Залишок",
        color="Статус", title="Залишки на складі",
        color_discrete_map={"✅ OK": "#4ade80", "⚠️ Мало": "#ff6b6b"}
    )
    fig_inv.update_layout(
        paper_bgcolor="#1B1B1B", plot_bgcolor="#1B1B1B",
        font_color="white", xaxis=dict(gridcolor="#2a2a2a"), yaxis=dict(gridcolor="#2a2a2a")
    )
    st.plotly_chart(fig_inv, use_container_width=True)

# ---- TAB 6: FILES ----
with tab6:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📥 Експорт даних")
        for label, df, filename in [
            ("продажі", sales, "sales.csv"),
            ("гості", guests, "guests.csv"),
            ("меню", menu, "menu.csv"),
            ("витрати", expenses, "expenses.csv"),
        ]:
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(f"⬇ Завантажити {label} (CSV)", csv, filename, "text/csv")

    with col2:
        st.subheader("📤 Завантаження файлу")
        uploaded = st.file_uploader("Оберіть CSV або Excel файл", type=["csv", "xlsx"])
        if uploaded:
            st.success(f"✅ Файл **{uploaded.name}** завантажено!")
            if uploaded.name.endswith(".csv"):
                df_up = pd.read_csv(uploaded)
                st.dataframe(df_up.head(10), use_container_width=True)

    st.divider()
    st.subheader("🟢 Live статус системи")
    s1, s2, s3 = st.columns(3)
    s1.success("✅ Система стабільна")
    s2.info("🪑 Активних столів: 4")
    s3.warning("⚡ Пік після 18:00")
