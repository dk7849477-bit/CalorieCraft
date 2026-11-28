import streamlit as st
import pandas as pd
import plotly.express as px

# --- НАСТРОЙКИ СТРАНИЦЫ ---
st.set_page_config(
    page_title="CalorieCraft — Здоровое питание и баланс белка",
    page_icon="🥗",
    layout="wide"
)

# --- СТИЛИЗАЦИЯ ИНТЕРФЕЙСА И ВЕРХНЕГО МЕНЮ ---
st.markdown("""
    <style>
    button[data-baseweb="tab"] {
        padding-left: 24px !important;
        padding-right: 24px !important;
    }
    button[data-baseweb="tab"] p {
        font-size: 16px !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.6px;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #2E7D32 !important;
        height: 3px !important;
    }
    div[data-testid="stMetric"] {
        background-color: #F4F9F4;
        border: 1px solid #C8E6C9;
        padding: 15px 20px;
        border-radius: 12px;
    }
    </style>
""", unsafe_allow_html=True)

# --- ШАПКА САЙТА ---
st.title("🥗 CalorieCraft")
st.caption("Научный подход к здоровому питанию, балансу белка и построению рациона")

# --- ВЕРХНЯЯ НАВИГАЦИЯ ---
tab_main, tab_loss, tab_gain, tab_calc = st.tabs(list((
    "ГЛАВНАЯ",
    "РАЦИОН ДЛЯ ПОХУДЕНИЯ",
    "РАЦИОН ДЛЯ НАБОРА МАССЫ",
    "КАЛЬКУЛЯТОР БЕЛКА"
)))
# ==============================================================================
# 0. ГЛАВНАЯ СТРАНИЦА (ОТКРЫТА ПРИ ВХОДЕ НА САЙТ)
# ==============================================================================
with tab_main:
    st.header("Почему правильное питание и достаток белка — фундамент здоровья?")
    
    st.markdown("""
    Правильное питание — это не жёсткие ограничения и отказ от любимой еды, а **сбалансированное поступление энергии и строительных нутриентов**, 
    необходимых каждой клетке нашего тела. Главную роль в этом процессе играет **белок (протеин)** — основной строительный материал 
    для мышц, кожи, гормонов, ферментов и иммунной системы.
    """)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.success(
            "🧬 **Строительный материал**\n\n"
            "Аминокислоты из белка ежедневно обновляют мышечные волокна, связки, кожу и клетки крови. "
            "Без него организм начинает разрушать собственные ткани."
        )
    with col2:
        st.info(
            "🛡️ **Иммунитет и гормоны**\n\n"
            "Антитела, защищающие нас от вирусов, а также важнейшие гормоны (инсулин, гормон роста) "
            "имеют белковую природу."
        )
    with col3:
        st.warning(
            "🔥 **Контроль аппетита и энергии**\n\n"
            "Белок дольше всего переваривается, даёт стабильное чувство сытости и требует до 25–30% "
            "собственной калорийности только на своё усвоение."
        )

    st.markdown("---")
    st.subheader("📊 Наглядный баланс здорового рациона")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        plate_df = pd.DataFrame({
            "Компонент тарелки": list((
                "Овощи, зелень и клетчатка (50%)",
                "Полноценный белок (25%)",
                "Сложные углеводы и полезные жиры (25%)"
            )),
            "Доля (%)": list((50, 25, 25))
        })
        fig_plate = px.pie(
            plate_df,
            values="Доля (%)",
            names="Компонент тарелки",
            hole=0.45,
            title="🍽️ Принцип идеальной тарелки (каждый приём пищи)",
            color_discrete_sequence=list(("#43A047", "#EF5350", "#FFA726"))
        )
        fig_plate.update_traces(textinfo="percent+label", textposition="inside")
        fig_plate.update_layout(showlegend=False, height=400, margin=dict(t=50, b=20, l=20, r=20))
        st.plotly_chart(fig_plate, use_container_width=True)

    with chart_col2:
        protein_roles = pd.DataFrame({
            "Функция в организме": list((
                "Мышцы и опорно-двигательный аппарат",
                "Ферменты и обмен веществ",
                "Иммунная защита (антитела)",
                "Кожа, волосы, ногти и коллаген",
                "Транспорт кислорода и гормоны"
            )),
            "Значимость (%)": list((40, 25, 15, 10, 10))
        })
        fig_roles = px.bar(
            protein_roles,
            x="Значимость (%)",
            y="Функция в организме",
            orientation="h",
            title="💪 Куда организм направляет белок из пищи",
            color="Значимость (%)",
            color_continuous_scale="Greens"
        )
        fig_roles.update_layout(
            showlegend=False,
            coloraxis_showscale=False,
            height=400,
            margin=dict(t=50, b=20, l=20, r=20),
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_roles, use_container_width=True)
# ==============================================================================
# 1. ВКЛАДКА: РАЦИОН ДЛЯ ПОХУДЕНИЯ (ПЕРСОНАЛЬНЫЙ РАСЧЁТ)
# ==============================================================================
with tab_loss:
    st.header("📉 Персональный рацион для здорового похудения")
    st.write(
        "Укажите ваши параметры — система рассчитает безопасный дефицит калорий (−18% от нормы расхода), "
        "повышенную норму белка для защиты мышц и подстроит граммовки меню под вас."
    )

    # Поля ввода параметров пользователя
    lc1, lc2, lc3 = st.columns(3)
    with lc1:
        l_weight = st.number_input("Ваш вес (кг):", min_value=35.0, max_value=220.0, value=75.0, step=0.5, key="loss_w")
        l_height = st.number_input("Ваш рост (см):", min_value=120, max_value=230, value=175, step=1, key="loss_h")
    with lc2:
        l_age = st.number_input("Ваш возраст (лет):", min_value=18, max_value=100, value=30, step=1, key="loss_a")
        l_gender = st.radio("Ваш пол:", list(("Мужской", "Женский")), horizontal=True, key="loss_g")
    with lc3:
        l_activity = st.selectbox("Уровень активности:", list((
            "Минимальный (сидячая работа)",
            "Лёгкий (1–3 тренировки в неделю)",
            "Средний (3–5 тренировок в неделю)",
            "Высокий (активный спорт каждый день)"
        )), index=1, key="loss_act")

    # Расчёт базового обмена (Миффлин-Сан Жеор)
    if l_gender == "Мужской":
        l_bmr = (10 * l_weight) + (6.25 * l_height) - (5 * l_age) + 5
        min_safe_cal = 1500
    else:
        l_bmr = (10 * l_weight) + (6.25 * l_height) - (5 * l_age) - 161
        min_safe_cal = 1200

    act_multipliers = {
        "Минимальный (сидячая работа)": 1.2,
        "Лёгкий (1–3 тренировки в неделю)": 1.375,
        "Средний (3–5 тренировок в неделю)": 1.55,
        "Высокий (активный спорт каждый день)": 1.725
    }
    l_tdee = l_bmr * act_multipliers[l_activity]
    # Дефицит 18%, но не ниже безопасного физиологического минимума
    l_target_cal = max(round(l_tdee * 0.82), min_safe_cal)

    # Расчёт БЖУ для похудения (высокий белок)
    l_protein = round(l_weight * 1.7)
    l_fats = round((l_target_cal * 0.27) / 9)
    l_carbs = max(round((l_target_cal - (l_protein * 4) - (l_fats * 9)) / 4), 50)

    # Коэффициент масштабирования порций относительно базового меню 1650 ккал
    k_loss = l_target_cal / 1650.0

    st.markdown("---")
    lm1, lm2, lm3, lm4 = st.columns(4)
    lm1.metric("🔥 Ваша норма на похудение", f"{l_target_cal} ккал", f"Поддержание: {round(l_tdee)} ккал")
    lm2.metric("🥩 Белки в день", f"{l_protein} г", "Защита мышц")
    lm3.metric("🥑 Жиры в день", f"{l_fats} г", "Гормональный баланс")
    lm4.metric("🌾 Углеводы в день", f"{l_carbs} г", "Энергия без срывов")

    st.markdown("---")
    l_col1, l_col2 = st.columns(list((1.2, 1)))

    # Динамический расчёт калорий по приёмам пищи
    cal_b = round(l_target_cal * 0.26)
    cal_l = round(l_target_cal * 0.34)
    cal_s = round(l_target_cal * 0.14)
    cal_d = l_target_cal - (cal_b + cal_l + cal_s)

    with l_col1:
        st.subheader(f"🥗 Ваше меню на день (~{l_target_cal} ккал)")
        st.info(
            f"**🍳 Завтрак (~{cal_b} ккал)**\n\n"
            f"Омлет из {max(2, round(2 * k_loss))} яиц и 2 белков со шпинатом и помидорами, "
            f"цельнозерновой хлеб ({round(40 * k_loss)} г), авокадо ({round(45 * k_loss)} г)."
        )
        st.info(
            f"**🍲 Обед (~{cal_l} ккал)**\n\n"
            f"Филе грудки индейки на гриле ({round(160 * k_loss)} г), "
            f"отварная гречка или киноа ({round(150 * k_loss)} г в готовом виде), салат из свежих овощей с оливковым маслом ({round(10 * k_loss)} г)."
        )
        st.info(
            f"**🍏 Перекус (~{cal_s} ккал)**\n\n"
            f"Греческий йогурт 2% ({round(200 * k_loss)} г) с ягодами ({round(80 * k_loss)} г) и миндалём ({max(5, round(10 * k_loss))} г)."
        )
        st.info(
            f"**🐟 Ужин (~{cal_d} ккал)**\n\n"
            f"Запечённая треска или лосось ({round(170 * k_loss)} г) с брокколи и цветной капустой на пару ({round(220 * k_loss)} г)."
        )

    with l_col2:
        st.subheader("📊 Распределение калорий по приёмам пищи")
        loss_df = pd.DataFrame({
            "Приём пищи": list(("Завтрак", "Обед", "Перекус", "Ужин")),
            "Калории": list((cal_b, cal_l, cal_s, cal_d))
        })
        fig_loss = px.bar(
            loss_df,
            x="Приём пищи",
            y="Калории",
            text="Калории",
            color="Приём пищи",
            title=f"Ваш план калорийности ({l_target_cal} ккал/день)",
            color_discrete_sequence=list(("#66BB6A", "#2E7D32", "#A5D6A7", "#388E3C"))
        )
        fig_loss.update_traces(textposition="outside")
        fig_loss.update_layout(showlegend=False, height=430, yaxis_range=list((0, max(cal_l * 1.3, 400))))
        st.plotly_chart(fig_loss, use_container_width=True)
# ==============================================================================
# 2. ВКЛАДКА: РАЦИОН ДЛЯ НАБОРА МАССЫ (ПЕРСОНАЛЬНЫЙ РАСЧЁТ)
# ==============================================================================
with tab_gain:
    st.header("📈 Персональный рацион для набора мышечной массы")
    st.write(
        "Укажите ваши параметры — система рассчитает умеренный профицит калорий (+15% к норме расхода) "
        "для роста мышц с минимумом жира и автоматически подберёт объём порций."
    )

    # Поля ввода параметров пользователя
    gc1, gc2, gc3 = st.columns(3)
    with gc1:
        g_weight = st.number_input("Ваш вес (кг):", min_value=35.0, max_value=220.0, value=70.0, step=0.5, key="gain_w")
        g_height = st.number_input("Ваш рост (см):", min_value=120, max_value=230, value=178, step=1, key="gain_h")
    with gc2:
        g_age = st.number_input("Ваш возраст (лет):", min_value=18, max_value=100, value=25, step=1, key="gain_a")
        g_gender = st.radio("Ваш пол:", list(("Мужской", "Женский")), horizontal=True, key="gain_g")
    with gc3:
        g_activity = st.selectbox("Уровень активности:", list((
            "Минимальный (сидячая работа)",
            "Лёгкий (1–3 тренировки в неделю)",
            "Средний (3–5 тренировок в неделю)",
            "Высокий (активный спорт каждый день)"
        )), index=2, key="gain_act")

    # Расчёт базового обмена
    if g_gender == "Мужской":
        g_bmr = (10 * g_weight) + (6.25 * g_height) - (5 * g_age) + 5
    else:
        g_bmr = (10 * g_weight) + (6.25 * g_height) - (5 * g_age) - 161

    act_multipliers_g = {
        "Минимальный (сидячая работа)": 1.2,
        "Лёгкий (1–3 тренировки в неделю)": 1.375,
        "Средний (3–5 тренировок в неделю)": 1.55,
        "Высокий (активный спорт каждый день)": 1.725
    }
    g_tdee = g_bmr * act_multipliers_g[g_activity]
    # Профицит +15% для качественного набора
    g_target_cal = round(g_tdee * 1.15)

    # Расчёт БЖУ для набора массы
    g_protein = round(g_weight * 1.9)
    g_fats = round((g_target_cal * 0.25) / 9)
    g_carbs = round((g_target_cal - (g_protein * 4) - (g_fats * 9)) / 4)

    # Коэффициент масштабирования порций относительно базового меню 2750 ккал
    k_gain = g_target_cal / 2750.0

    st.markdown("---")
    gm1, gm2, gm3, gm4 = st.columns(4)
    gm1.metric("🔥 Ваша норма на набор", f"{g_target_cal} ккал", f"Профицит: +{g_target_cal - round(g_tdee)} ккал")
    gm2.metric("🥩 Белки в день", f"{g_protein} г", "Строительный материал")
    gm3.metric("🥑 Жиры в день", f"{g_fats} г", "Восстановление")
    gm4.metric("🌾 Углеводы в день", f"{g_carbs} г", "Энергия для роста")

    st.markdown("---")
    g_col1, g_col2 = st.columns(list((1.2, 1)))

    g_cal_b = round(g_target_cal * 0.25)
    g_cal_l = round(g_target_cal * 0.31)
    g_cal_s = round(g_target_cal * 0.17)
    g_cal_d = g_target_cal - (g_cal_b + g_cal_l + g_cal_s)

    with g_col1:
        st.subheader(f"🥩 Ваше меню на день (~{g_target_cal} ккал)")
        st.warning(
            f"**🥣 Завтрак (~{g_cal_b} ккал)**\n\n"
            f"Овсяная каша ({round(80 * k_gain)} г сухой крупы) на молоке с бананом ({round(120 * k_gain)} г) "
            f"и арахисовой пастой ({round(15 * k_gain)} г) + {max(2, round(3 * k_gain))} варёных яйца."
        )
        st.warning(
            f"**🍝 Обед (~{g_cal_l} ккал)**\n\n"
            f"Паста из твёрдых сортов пшеницы ({round(220 * k_gain)} г готовой) с говяжьим фаршем или курицей ({round(180 * k_gain)} г) в томатном соусе и овощами."
        )
        st.warning(
            f"**🥤 Полдник / После тренировки (~{g_cal_s} ккал)**\n\n"
            f"Творог 5% ({round(200 * k_gain)} г) с мёдом ({round(15 * k_gain)} г) и бананом ({round(100 * k_gain)} г)."
        )
        st.warning(
            f"**🍗 Ужин (~{g_cal_d} ккал)**\n\n"
            f"Запечённый лосось или бедро индейки ({round(200 * k_gain)} г) с бурым рисом ({round(180 * k_gain)} г готового) и овощным салатом."
        )

    with g_col2:
        st.subheader("📊 Соотношение ваших БЖУ в граммах")
        gain_df = pd.DataFrame({
            "Макронутриент": list((f"Углеводы ({g_carbs} г)", f"Белки ({g_protein} г)", f"Жиры ({g_fats} г)")),
            "Граммы в день": list((g_carbs, g_protein, g_fats))
        })
        fig_gain = px.pie(
            gain_df,
            values="Граммы в день",
            names="Макронутриент",
            hole=0.42,
            title=f"Баланс нутриентов ({g_target_cal} ккал/день)",
            color_discrete_sequence=list(("#FFA726", "#EF5350", "#42A5F5"))
        )
        fig_gain.update_traces(textinfo="label+percent", textposition="inside")
        fig_gain.update_layout(showlegend=False, height=430)
        st.plotly_chart(fig_gain, use_container_width=True)
# ==============================================================================
# 3. ВКЛАДКА: КАЛЬКУЛЯТОР БЕЛКА
# ==============================================================================
with tab_calc:
    st.header("🧮 Персональный калькулятор дневной нормы белка")
    st.write("Введите ваши параметры, чтобы узнать оптимальное количество белка в день с учётом роста, веса, возраста и цели.")

    in_col1, in_col2 = st.columns(2)
    with in_col1:
        weight = st.number_input("Ваш текущий вес (кг):", min_value=30.0, max_value=220.0, value=70.0, step=0.5)
        height = st.number_input("Ваш рост (см):", min_value=120, max_value=230, value=175, step=1)
        age = st.number_input("Ваш возраст (лет):", min_value=14, max_value=100, value=28, step=1)

    with in_col2:
        gender = st.radio("Пол:", list(("Мужской", "Женский")), horizontal=True)
        activity = st.selectbox("Уровень физической активности:", list((
            "Низкий (сидячий образ жизни, без тренировок)",
            "Умеренный (фитнес / прогулки 2–3 раза в неделю)",
            "Высокий (силовые или кардио тренировки 4–6 раз в неделю)"
        )))
        goal = st.selectbox("Главная цель:", list((
            "Поддержание здоровья и формы",
            "Похудение (сохранение мышц на дефиците)",
            "Набор мышечной массы"
        )))

    height_m = height / 100
    bmi = weight / (height_m ** 2)
    if bmi > 28:
        ideal_weight = 24 * (height_m ** 2)
        calc_weight = ideal_weight + 0.25 * (weight - ideal_weight)
    else:
        calc_weight = weight

    coeff = 1.2
    if "Умеренный" in activity:
        coeff += 0.3
    elif "Высокий" in activity:
        coeff += 0.5

    if "Похудение" in goal:
        coeff += 0.3
    elif "Набор" in goal:
        coeff += 0.4

    if gender == "Женский":
        coeff -= 0.1

    age_note = "В вашем возрасте усвоение белка находится на оптимальном уровне."
    if age >= 50:
        coeff *= 1.12
        age_note = "После 50 лет снижается чувствительность мышц к аминокислотам, поэтому норма увеличена на 12% для защиты от потери мышечной массы."
    elif age < 21:
        coeff *= 1.05
        age_note = "В молодом возрасте организм активно растёт и восстанавливается, поэтому заложен небольшой запас (+5%)."

    daily_protein = round(calc_weight * coeff)
    min_protein = round(daily_protein * 0.9)
    max_protein = round(daily_protein * 1.1)
    per_meal = round(daily_protein / 3.5)

    st.markdown("---")

    res1, res2, res3 = st.columns(3)
    res1.metric("🎯 Ваша норма белка в день", f"{daily_protein} г", f"Диапазон: {min_protein}–{max_protein} г")
    res2.metric("🍽️ Оптимально за 1 приём пищи", f"~{per_meal} г", "При 3–4 приёмах пищи в день")
    res3.metric("⚖️ Ваш индекс массы тела (ИМТ)", f"{bmi:.1f}", "Учтён в формуле расчёта")

    st.info(f"💡 **Учёт возраста ({age} лет):** {age_note}")

    g_chart1, g_chart2 = st.columns(2)

    with g_chart1:
        comp_df = pd.DataFrame({
            "Уровень потребления": list((
                "Минимум ВОЗ (чтобы не болеть)",
                "Средний рацион обычного человека",
                "ВАША ИНДИВИДУАЛЬНАЯ НОРМА"
            )),
            "Грамм белка в день": list((round(calc_weight * 0.8), round(calc_weight * 1.0), daily_protein))
        })
        fig_comp = px.bar(
            comp_df,
            x="Уровень потребления",
            y="Грамм белка в день",
            text="Грамм белка в день",
            color="Уровень потребления",
            title="📊 Сравнение вашей нормы с базовыми показателями",
            color_discrete_sequence=list(("#B0BEC5", "#90CAF9", "#2E7D32"))
        )
        fig_comp.update_traces(textposition="outside")
        fig_comp.update_layout(showlegend=False, height=380, yaxis_range=list((0, max(daily_protein * 1.3, 120))))
        st.plotly_chart(fig_comp, use_container_width=True)

    with g_chart2:
        sources_df = pd.DataFrame({
            "Продукт (на 100 г)": list((
                "Куриная грудка / индейка",
                "Тунец / горбуша",
                "Творог 5%",
                "Говядина постная",
                "Яйца куриные (2 шт)",
                "Чечевица / нут (сухие)"
            )),
            "Белок (г)": list((23, 21, 18, 20, 13, 24))
        })
        fig_sources = px.bar(
            sources_df,
            x="Белок (г)",
            y="Продукт (на 100 г)",
            orientation="h",
            text="Белок (г)",
            title="🥩 Топ продуктов для набора вашей нормы (на 100 г)",
            color="Белок (г)",
            color_continuous_scale="Tealgrn"
        )
        fig_sources.update_traces(textposition="outside")
        fig_sources.update_layout(
            showlegend=False,
            coloraxis_showscale=False,
            height=380,
            xaxis_range=list((0, 30)),
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_sources, use_container_width=True)

    st.markdown("---")
    st.subheader("📖 Как правильно потреблять белок в течение дня?")
    st.markdown("""
    * **Распределяйте белок равномерно.** Организм эффективнее всего использует белок для восстановления тканей, когда вы получаете по **25–40 г белка за каждый основной приём пищи** (завтрак, обед, ужин), а не съедаете всю норму за один раз вечером.
    * **Сочетайте животные и растительные источники.** Животный белок (мясо, рыба, яйца, молочные продукты) содержит полный набор незаменимых аминокислот, а растительный (бобовые, крупы, орехи, тофу) обогащает рацион клетчаткой и витаминами.
    * **Не забывайте о воде и овощах.** При увеличении доли белка в рационе важно пить достаточно чистой воды и добавлять свежие овощи или зелень к каждому приёму пищи для комфортного пищеварения.
    * **Регулярность важнее идеальных цифр.** Отклонение в пределах **±10–15 г** от вашей дневной нормы абсолютно нормально — ориентируйтесь на средний показатель за неделю.
    """)
