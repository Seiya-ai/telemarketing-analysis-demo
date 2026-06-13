import pandas as pd
import plotly.express as px
import streamlit as st


# ==================================================
# 0. 基本設定
# ==================================================

st.set_page_config(
    page_title="営業データ分析デモ",
    page_icon="📞",
    layout="wide",
)

WITHIN_1_HOUR = "受付後1時間以内に架電"
OVER_1_HOUR = "受付後1時間超で架電"


# ==================================================
# 1. CSS
# ==================================================

st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.4rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        font-size: 1.05rem;
        color: #666;
        margin-bottom: 1.2rem;
    }

    .section-title {
        font-size: 1.5rem;
        font-weight: 700;
        margin-top: 2rem;
        margin-bottom: 0.8rem;
        border-left: 6px solid #4F8BF9;
        padding-left: 0.8rem;
    }

    .insight-card {
        background-color: #f8f9fb;
        padding: 1.2rem 1.4rem;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        margin-bottom: 1rem;
        line-height: 1.8;
    }

    .highlight-card {
        background: linear-gradient(135deg, #eef4ff 0%, #f8fbff 100%);
        padding: 1.4rem;
        border-radius: 16px;
        border: 1px solid #dbeafe;
        margin-bottom: 1rem;
        line-height: 1.8;
    }

    .warning-card {
        background-color: #fff7ed;
        padding: 1.2rem 1.4rem;
        border-radius: 14px;
        border: 1px solid #fed7aa;
        margin-bottom: 1rem;
        line-height: 1.8;
    }

    .detail-title {
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 1.4rem;
        margin-bottom: 0.7rem;
        color: #111827;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# 2. 公開用に再構成した固定データ
#    元ExcelやCSVは不要です。
# ==================================================

SUMMARY = {
    "analysis_customer_count": 68_400,
    "within_1h_count": 24_900,
    "over_1h_count": 43_500,
    "within_1h_order_rate": 0.047,
    "over_1h_order_rate": 0.028,
    "analysis_period_label": "約12か月",
}

PRODUCT_DATA = pd.DataFrame(
    {
        "初回架電タイミング": [
            WITHIN_1_HOUR,
            WITHIN_1_HOUR,
            WITHIN_1_HOUR,
            OVER_1_HOUR,
            OVER_1_HOUR,
            OVER_1_HOUR,
        ],
        "商材": [
            "生活インフラサービス",
            "通信サービス",
            "複数サービス",
            "生活インフラサービス",
            "通信サービス",
            "複数サービス",
        ],
        "有効受注率": [
            0.034,
            0.009,
            0.004,
            0.020,
            0.005,
            0.002,
        ],
    }
)

TIME_BAND_DATA = pd.DataFrame(
    {
        "初回架電時間帯": [
            "10-12",
            "10-12",
            "12-14",
            "12-14",
            "14-16",
            "14-16",
            "16-18",
            "16-18",
            "18-20",
            "18-20",
            "20-22",
            "20-22",
        ],
        "初回架電タイミング": [
            WITHIN_1_HOUR,
            OVER_1_HOUR,
        ] * 6,
        "受注率": [
            0.056,
            0.032,
            0.046,
            0.028,
            0.043,
            0.030,
            0.050,
            0.027,
            0.046,
            0.026,
            0.041,
            0.035,
        ],
        "件数": [
            1_850,
            12_400,
            3_250,
            9_600,
            2_650,
            5_750,
            3_950,
            9_450,
            3_900,
            7_700,
            260,
            390,
        ],
    }
)

WITHIN_RATE_DATA = pd.DataFrame(
    {
        "初回架電時間帯": [
            "10-12",
            "12-14",
            "14-16",
            "16-18",
            "18-20",
            "20-22",
        ],
        "1時間以内架電率": [
            0.401,
            0.263,
            0.318,
            0.304,
            0.349,
            0.132,
        ],
        "件数": [
            14_250,
            12_850,
            8_400,
            13_400,
            11_600,
            650,
        ],
    }
)

TIME_BAND_ORDER = ["10-12", "12-14", "14-16", "16-18", "18-20", "20-22"]


# ==================================================
# 3. タイトル
# ==================================================

st.markdown(
    '<div class="main-title">📞 BtoC営業データ分析デモ</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">反響受付後の初回架電タイミングが受注率に与える影響</div>',
    unsafe_allow_html=True,
)

st.info(
    "本デモは、実務で行った分析資料をもとに、"
    "企業名・リスト名・商材名・期間・件数・数値を再構成した公開用サンプルです。"
)


# ==================================================
# 4. KPI
# ==================================================

within_rate = SUMMARY["within_1h_order_rate"]
over_rate = SUMMARY["over_1h_order_rate"]
rate_diff = within_rate - over_rate

expected_increment_in_period = round(
    SUMMARY["over_1h_count"] * rate_diff
)
expected_increment_per_year = round(
    expected_increment_in_period * 0.98
)


def kpi_card(title: str, value: str, sub_text: str = "") -> None:
    st.markdown(
        f"""
        <div style="
            padding: 1rem 1.1rem;
            border-radius: 14px;
            border: 1px solid #e5e7eb;
            background-color: #ffffff;
            min-height: 145px;
        ">
            <div style="
                font-size: 0.85rem;
                color: #374151;
                line-height: 1.55;
                margin-bottom: 0.7rem;
                font-weight: 600;
            ">
                {title}
            </div>
            <div style="
                font-size: 2rem;
                font-weight: 700;
                color: #111827;
                margin-bottom: 0.45rem;
            ">
                {value}
            </div>
            <div style="
                display: inline-block;
                font-size: 0.8rem;
                color: #6b7280;
                background-color: #f3f4f6;
                border-radius: 999px;
                padding: 0.25rem 0.6rem;
            ">
                {sub_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


col1, col2, col3, col4 = st.columns(4)

with col1:
    kpi_card(
        "分析対象顧客件数",
        f"{SUMMARY['analysis_customer_count']:,}件",
        "公開用に再構成",
    )

with col2:
    kpi_card(
        "受付後1時間以内に初回架電した場合の受注率",
        f"{within_rate:.1%}",
        f"対象件数 約{SUMMARY['within_1h_count']:,}件",
    )

with col3:
    kpi_card(
        "1時間超で初回架電した場合の受注率",
        f"{over_rate:.1%}",
        f"対象件数 約{SUMMARY['over_1h_count']:,}件",
    )

with col4:
    kpi_card(
        "受注率差分",
        f"+{rate_diff * 100:.1f}ポイント",
        "1時間以内 − 1時間超",
    )


# ==================================================
# 5. 要約
# ==================================================

st.markdown(
    '<div class="section-title">分析結果の要約</div>',
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="highlight-card">
    <b>結論：</b><br>
    受付後 <b>1時間以内に初回架電できているか</b> が、
    有効受注率に影響している可能性があります。<br><br>

    公開用に再構成した数値では、受付後1時間以内に初回架電した場合の受注率は
    <b>{within_rate:.1%}</b>、1時間超で初回架電した場合は
    <b>{over_rate:.1%}</b> です。<br>
    差分は <b>{rate_diff * 100:.1f}ポイント</b> です。
    </div>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# 6. 詳細分析
# ==================================================

st.markdown(
    '<div class="section-title">詳細分析</div>',
    unsafe_allow_html=True,
)

# ------------------------------
# 詳細分析1：商材別
# ------------------------------

st.markdown(
    '<div class="detail-title">詳細分析1：商材別の有効受注率</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="insight-card">
    各商材カテゴリにおいて、受付後1時間以内に初回架電したケースの方が、
    有効受注率が高い傾向です。
    </div>
    """,
    unsafe_allow_html=True,
)

product_plot = PRODUCT_DATA.copy()
product_plot["有効受注率（%）"] = product_plot["有効受注率"] * 100

fig_product = px.bar(
    product_plot,
    x="初回架電タイミング",
    y="有効受注率（%）",
    color="商材",
    barmode="group",
    text="有効受注率（%）",
    title="商材別：初回架電タイミング別の有効受注率",
    category_orders={
        "初回架電タイミング": [WITHIN_1_HOUR, OVER_1_HOUR],
        "商材": [
            "生活インフラサービス",
            "通信サービス",
            "複数サービス",
        ],
    },
)

fig_product.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside",
)

fig_product.update_layout(
    height=520,
    yaxis_ticksuffix="%",
    margin=dict(t=80, r=220, b=60, l=60),
)

st.plotly_chart(
    fig_product,
    use_container_width=True,
    key="product_chart",
)

# ------------------------------
# 詳細分析2：時間帯別受注率
# ------------------------------

st.markdown(
    '<div class="detail-title">詳細分析2：時間帯別の受注率</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="insight-card">
    多くの時間帯で、受付後1時間以内に架電したグループの受注率が高くなっています。
    時間帯そのものよりも、受付から初回架電までの経過時間が重要である可能性があります。
    </div>
    """,
    unsafe_allow_html=True,
)

time_plot = TIME_BAND_DATA.copy()
time_plot["受注率（%）"] = time_plot["受注率"] * 100
time_plot["ラベル"] = (
    time_plot["受注率（%）"].round(1).astype(str)
    + "%<br>n="
    + time_plot["件数"].map("{:,}".format)
)

fig_time = px.bar(
    time_plot,
    x="初回架電時間帯",
    y="受注率（%）",
    color="初回架電タイミング",
    barmode="group",
    text="ラベル",
    title="時間帯別：受注率の比較",
    category_orders={
        "初回架電時間帯": TIME_BAND_ORDER,
        "初回架電タイミング": [WITHIN_1_HOUR, OVER_1_HOUR],
    },
)

fig_time.update_traces(
    textposition="outside",
    cliponaxis=False,
)

fig_time.update_layout(
    height=560,
    xaxis=dict(
        type="category",
        categoryorder="array",
        categoryarray=TIME_BAND_ORDER,
    ),
    yaxis=dict(
        ticksuffix="%",
        range=[0, 8],
    ),
    margin=dict(t=90, r=260, b=70, l=70),
)

st.plotly_chart(
    fig_time,
    use_container_width=True,
    key="time_band_order_rate_chart",
)

# ------------------------------
# 詳細分析3：時間帯別1時間以内架電率
# ------------------------------

st.markdown(
    '<div class="detail-title">詳細分析3：初回架電時間帯別の1時間以内架電率</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="insight-card">
    件数が多く、かつ1時間以内架電率が低い時間帯は、
    優先的に改善対象となります。
    </div>
    """,
    unsafe_allow_html=True,
)

within_plot = WITHIN_RATE_DATA.copy()
within_plot["1時間以内架電率（%）"] = within_plot["1時間以内架電率"] * 100
within_plot["ラベル"] = (
    within_plot["1時間以内架電率（%）"].round(1).astype(str)
    + "%<br>n="
    + within_plot["件数"].map("{:,}".format)
)

fig_within = px.bar(
    within_plot,
    x="初回架電時間帯",
    y="1時間以内架電率（%）",
    text="ラベル",
    title="初回架電時間帯別：受付後1時間以内架電率",
    category_orders={
        "初回架電時間帯": TIME_BAND_ORDER,
    },
)

fig_within.update_traces(
    textposition="outside",
    cliponaxis=False,
)

fig_within.update_layout(
    height=520,
    xaxis=dict(
        type="category",
        categoryorder="array",
        categoryarray=TIME_BAND_ORDER,
    ),
    yaxis=dict(
        ticksuffix="%",
        range=[0, 50],
    ),
    margin=dict(t=90, r=120, b=70, l=70),
)

st.plotly_chart(
    fig_within,
    use_container_width=True,
    key="within_rate_chart",
)


# ==================================================
# 7. 重点課題
# ==================================================

st.markdown(
    '<div class="section-title">重点課題</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="warning-card">
    <b>最大の課題：</b><br>
    受付後1時間以内に初回架電できていないケースでは、
    有効受注率が低下する傾向があります。<br><br>

    特に <b>20時から22時</b> は、
    対象件数が多い一方で1時間以内架電率が低く、
    優先的な改善対象と考えられます。
    </div>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# 8. 改善施策
# ==================================================

st.markdown(
    '<div class="section-title">改善施策</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    - 受付後 **30分〜1時間以内** に初回架電する運用を徹底する
    - **20時から22時** に担当者を重点配置する
    - 「1時間超過見込みリスト」を可視化し、対応遅れを検知する
    - 受付からの経過時間で優先順位を付ける
    """
)


# ==================================================
# 9. 期待効果
# ==================================================

st.markdown(
    '<div class="section-title">期待効果</div>',
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="highlight-card">
    <b>期待効果：</b><br>
    1時間超で初回架電している案件を1時間以内へ改善できた場合、
    公開用の再構成値では、分析期間内に
    <b>約{expected_increment_in_period:,}件</b> の受注増加余地があります。<br><br>

    年間換算では、
    <b>約{expected_increment_per_year:,}件/年</b> の改善余地です。<br><br>

    試算根拠：<br>
    1時間超案件数 約<b>{SUMMARY['over_1h_count']:,}件</b> ×
    受注率差分 <b>{rate_diff * 100:.1f}ポイント</b><br><br>

    ※ 分析対象：匿名化したBtoC反響営業データ<br>
    ※ 分析期間：{SUMMARY['analysis_period_label']}
    </div>
    """,
    unsafe_allow_html=True,
)
