import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# إعداد الصفحة وتطبيق الستايل الاحترافي المتكامل
st.set_page_config(page_title="EcoTrack | الذكاء المستدام", page_icon="⚡", layout="wide")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght=400;600;700;900&family=Tajawal:wght=400;500;700&display=swap');
    
    /* 1. الخلفية العامة وتنسيقات النصوص */
    html, body, [class*="css"], .stApp {
        font-family: 'Tajawal', sans-serif;
        text-align: right;
        direction: rtl;
        background-color: #0a1128 !important; 
        color: #f8fafc !important;
    }
    
    h1, h2, h3, h4, h5, h6, p, span {
        color: #f8fafc !important;
    }

    /* 2. تخصيص الـ Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0d1527 !important;
        border-left: 1px solid rgba(0, 210, 255, 0.1);
    }
    
    [data-testid="stSidebar"] .stRadio label p {
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 16px !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
        color: #00D2FF !important;
        font-size: 15px !important;
        font-weight: bold !important;
    }

    /* 3. الأزرار الذكية */
    .stButton>button {
        background-color: #00D2FF !important; 
        color: #0a1128 !important;            
        font-weight: 900 !important;
        font-size: 16px !important;
        border-radius: 12px !important;
        border: 2px solid transparent !important;
        padding: 12px 24px !important;
        width: 100%;
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    .stButton>button:hover {
        background-color: #00A86B !important;  
        color: #ffffff !important;             
        border: 2px solid #00ff9d !important;  
        box-shadow: 0 0 30px #00A86B, 0 0 60px rgba(0, 168, 107, 0.6) !important; 
        transform: translateY(-3px) scale(1.02) !important; 
    }

    /* 4. حقول الإدخال وحقل الرفع */
    input, textarea, [data-baseweb="base-input"], 
    [data-testid="stFileUploader"], [data-testid="stFileUploaderDropzone"] {
        background-color: #1e293b !important;  
        color: #ffffff !important;
        border: 1px solid rgba(0, 210, 255, 0.3) !important;
        border-radius: 14px !important;
    }
    
    /* زر الرفع السماوي */
    [data-testid="stFileUploaderDropzone"] button {
        background-color: #00D2FF !important;
        color: #0a1128 !important;
        font-weight: bold !important;
        border-radius: 8px !important;
        border: none !important;
        box-shadow: 0 0 10px rgba(0, 210, 255, 0.3) !important;
    }
    
    [data-testid="stFileUploaderDropzone"] button:hover {
        background-color: #00A86B !important;
        color: white !important;
        box-shadow: 0 0 15px rgba(0, 168, 107, 0.5) !important;
    }
    
    label, [data-testid="stWidgetLabel"] p {
        color: #00D2FF !important;
        font-weight: bold !important;
        font-size: 16px !important;
        margin-bottom: 8px !important;
    }

    /* 5. كروت المؤشرات العلوية مع تفعيل تأثير التوهج عند مرور السهم عليها */
    .metric-container {
        display: flex;
        gap: 15px;
        margin-bottom: 25px;
    }
    .metric-card {
        background: rgba(255, 255, 255, 0.02) !important;
        border: 1px solid rgba(0, 210, 255, 0.2) !important;
        backdrop-filter: blur(12px);
        padding: 20px;
        border-radius: 20px;
        flex: 1;
        text-align: center;
        box-shadow: 0 0 15px rgba(0, 210, 255, 0.05);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    .metric-card:hover {
        border: 1px solid #00ff9d !important; 
        background: rgba(0, 168, 107, 0.1) !important; 
        box-shadow: 0 0 30px rgba(0, 168, 107, 0.75), 0 0 10px rgba(0, 210, 255, 0.3) !important; 
        transform: translateY(-4px) scale(1.01); 
    }
    
    /* كرت التحذير */
    .premium-alert {
        background: rgba(245, 158, 11, 0.1);
        border: 1px solid #f59e0b;
        box-shadow: 0 0 15px rgba(245, 158, 11, 0.2);
        padding: 20px;
        border-radius: 20px;
        margin-bottom: 20px;
    }
    .premium-alert p, .premium-alert h4 {
        color: #ffedd5 !important;
    }

    /* فقاعات الشات */
    .chat-bubble-user {
        background-color: #1e293b;
        padding: 14px 18px;
        border-radius: 18px 18px 0px 18px;
        margin-bottom: 12px;
        max-width: 80%;
        float: left;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .chat-bubble-ai {
        background: linear-gradient(135deg, rgba(0, 168, 107, 0.2) 0%, rgba(0, 210, 255, 0.1) 100%);
        border: 1px solid #00A86B;
        padding: 14px 18px;
        border-radius: 18px 18px 18px 0px;
        margin-bottom: 12px;
        max-width: 80%;
        float: right;
    }
    
    /* ✨ إرجاع الستايل الأصلي والكامل لصندوق حالة المرشد البصري */
    .avatar-interactive-box {
        background: radial-gradient(circle at top, rgba(0, 210, 255, 0.15), transparent) !important;
        border: 1px solid rgba(0, 210, 255, 0.3) !important;
        border-radius: 24px !important;
        padding: 30px !important;
        text-align: center !important;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------- Sidebar and Music -------------------
st.sidebar.markdown("<h2 style='color: #00A86B; font-family:\"Cairo\"; margin-bottom: 5px;'>📌 شريط التحكم</h2>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='font-size:13px; color:#94a3b8; margin-bottom:2px;'>🎵 تشغيل الموسيقى الخلفية:</p>", unsafe_allow_html=True)
st.sidebar.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3", format="audio/mp3", loop=True)
st.sidebar.write("---")

menu = st.sidebar.radio(
    "اختر الشاشة الفعّالة:",
    ["📊 المراقبة والتحليل الحي", "💬 استشارات الفواتير الذكية", "🤖 مركز الإرشاد البصري والأتمتة"]
)

# ------------------- Header -------------------
col_h1, col_h2 = st.columns([4, 1])
with col_h1:
    st.markdown("<h1 style='color: #00A86B; font-family:\"Cairo\"; text-shadow: 0 0 10px rgba(0,168,107,0.5); margin-bottom:0;'>⚡ EcoTrack Premium</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 15px; margin-top:5px;'>نظام الإدارة الذكية المتكامل لكفاءة الطاقة واستدامة الفواتير</p>", unsafe_allow_html=True)
with col_h2:
    st.markdown("<br>", unsafe_allow_html=True)
    st.success("🟢 متصل بالعداد الذكي")

st.write("---")

# ------------------- Dashboard Metrics -------------------
st.markdown("""
<div class="metric-container">
    <div class="metric-card">
        <span style="font-size: 24px;">💵</span>
        <h5 style="color: #94a3b8; margin: 5px 0;">الفاتورة المتوقعة</h5>
        <h2 style="color: #00D2FF; margin:0; text-shadow: 0 0 10px rgba(0,210,255,0.4);">184.50 ر.س</h2>
    </div>
    <div class="metric-card">
        <span style="font-size: 24px;">🌱</span>
        <h5 style="color: #94a3b8; margin: 5px 0;">كمية التوفير النشط</h5>
        <h2 style="color: #00A86B; margin:0; text-shadow: 0 0 10px rgba(0,168,107,0.4);">-32.40 ر.س</h2>
    </div>
    <div class="metric-card">
        <span style="font-size: 24px;">📈</span>
        <h5 style="color: #94a3b8; margin: 5px 0;">مستوى كفاءة المنزل</h5>
        <h2 style="color: #a855f7; margin:0; text-shadow: 0 0 10px rgba(168,85,247,0.4);">94% (ممتاز)</h2>
    </div>
</div>
""", unsafe_allow_html=True)

# ==================== Screens Logics ====================
if menu == "📊 المراقبة والتحليل الحي":
    col_left, col_right = st.columns([1, 1])
    with col_left:
        st.markdown("""
        <div class="premium-alert">
            <h4 style="font-family:'Cairo';">⚠️ رصد هدر مستمر</h4>
            <p style="font-size: 15px; margin: 5px 0;">تم رصد تشغيل <b>تكييف الصالة الرئيسية</b> لمدة 4 ساعات متواصلة دون وجود حركة بشرية مرصودة.</p>
        </div>
        """, unsafe_allow_html=True)
        
        df_energy = pd.DataFrame({
            "الساعة": ["12AM", "4AM", "8AM", "12PM", "4PM", "8PM"], 
            "الاحمال (kW)": [1.2, 0.8, 2.5, 5.8, 6.2, 4.1]
        })
        fig = px.area(df_energy, x="الساعة", y="الاحمال (kW)", title="📊 منحنى الاستهلاك والأحمال اللحظي", color_discrete_sequence=['#00A86B'])
        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#94a3b8")
        st.plotly_chart(fig, use_container_width=True)
        
    with col_right:
        st.markdown("<h4 style='margin-bottom:10px;'>🌿 تحليل كفاءة غرف المنزل</h4>", unsafe_allow_html=True)
        df_rooms = pd.DataFrame({
            "الغرفة": ["المطبخ", "الصالة", "غرفة النوم", "المجالس"],
            "الاستهلاك %": [40, 35, 15, 10]
        })
        fig_pie = px.pie(df_rooms, values="الاستهلاك %", names="الغرفة", color_discrete_sequence=['#00A86B', '#00D2FF', '#a855f7', '#64748b'])
        fig_pie.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#94a3b8")
        st.plotly_chart(fig_pie, use_container_width=True)

elif menu == "💬 استشارات الفواتير الذكية":
    st.markdown("### 🧠 المستشار الذكي لتحليل الفواتير")
    st.file_uploader("📂 اسحبي فاتورة الكهرباء هنا كملف (PDF)", type=["pdf"])
    st.write("---")
    
    sim_input = st.text_input("💬 اسألي مستشارك الذكي (مثال: لماذا فاتورتي مرتفعة؟):")
    if sim_input:
        st.markdown(f"""
        <div style="width: 100%; display: inline-block; margin-bottom: 15px;">
            <div class="chat-bubble-user"><b>👤 أنتِ:</b><br>{sim_input}</div>
        </div>
        <div style="width: 100%; display: inline-block;">
            <div class="chat-bubble-ai">
                <b style="color: #00D2FF; font-family:'Cairo';">🤖 مرشد EcoTrack الذكي:</b><br>
                أهلاً بكِ! قمت بتحليل نمط فاتورتك المرفوعة، ووجدت أن <b>32% من الاستهلاك</b> يتركز في فترة الذروة النهارية.
            </div>
        </div>
        """, unsafe_allow_html=True)

elif menu == "🤖 مركز الإرشاد البصري والأتمتة":
    col_av1, col_av2 = st.columns(2)
    with col_av1:
        st.markdown("#### 👁️ حالة المُرشد البصري التفاعلي")
        # الصندوق رجع بالكامل داخل كود الرندرة
        st.markdown("""
        <div class="avatar-interactive-box">
            <span style="font-size: 65px; display: block;">🤖</span>
            <h4 style="color: #00D2FF; margin: 10px 0 5px 0; font-family:'Cairo';">المساعد البصري النشط</h4>
            <p style="color: #64748b; font-size: 13.5px; margin: 0;">يقوم الآن بمسح كفاءة الطاقة للأجهزة المتصلة بالمنزل</p>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
        if st.button("🔄 قراءة توجيه المُرشد اللحظي"):
            st.info("📝 **تحديث المُرشد البصري:** تم خفض أحمال الإضاءة تلقائياً اليوم بمقدار 4 كيلوواط.")
            
    with col_av2:
        st.markdown("#### 🔗 تفعيل خطط الأتمتة والترشيد الفوري")
        st.write("")
        if st.button("⚡ إطلاق خطة الطوارئ لتقنين الاستهلاك"):
            with st.spinner("جاري بث أوامر الأتمتة الذكية للمنزل..."):
                st.error("💡 أتمتة: تم خفض سطوع إضاءة الممرات بنسبة 40%.")
                st.balloons()