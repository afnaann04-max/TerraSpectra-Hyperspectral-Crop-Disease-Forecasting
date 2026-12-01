
import streamlit as st

st.markdown("""
<style>
[data-testid="stSidebarNav"],
[data-testid="stSidebarNav"] *,
section[data-testid="stSidebar"] > div:first-child > div:first-child {
    /* Keep the sidebar layout intact */
}

[data-testid="stSidebarNav"] {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
}
</style>
""", unsafe_allow_html=True)


def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="padding: 10px 0 18px 0;">
            <h2 style="color:white; margin-bottom:5px;">
                🌿 TerraSpectra
            </h2>
            <p style="color:#b8cec2; font-size:14px;">
                Research & Analytics Platform
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()
        st.markdown("### Navigation")

        st.page_link("app.py", label="Home", icon="🏠")
        st.page_link("pages/2_Dataset_Information.py",
                     label="Dataset Information", icon="🧪")
        st.page_link("pages/3_Dataset_Comparison.py",
                     label="Dataset Comparison", icon="📊")
        st.page_link("pages/4_Investigation_Findings.py",
                     label="Investigation Findings", icon="🔍")
        st.page_link("pages/5_Methodology.py",
                     label="Methodology", icon="⚙️")
        st.page_link("pages/6_Limitations_and_References.py",
                     label="Limitations & References", icon="📚")

        st.divider()
        st.caption("TerraSpectra | 2026")
