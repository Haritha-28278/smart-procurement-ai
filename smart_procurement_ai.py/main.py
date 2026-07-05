import streamlit as st
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Procurement AI Agent",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background-color: #f4f6f9;
}
.main-title {
    font-size: 36px;
    font-weight: bold;
    color: #1f4b99;
}
.sub-title {
    font-size: 18px;
    color: #555;
}
.card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
}
.success-box {
    background-color: #e6f4ea;
    padding: 15px;
    border-radius: 10px;
    color: #0f5132;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<div class='main-title'>🤖 Smart Procurement AI Agent</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>AI based Vendor Selection & Price Recommendation System</div><br>", unsafe_allow_html=True)

# ---------------- DUMMY VENDOR DATA ----------------
vendors = [
    {"name": "Vendor A", "price": 450, "rating": 4.6, "delivery": "3 Days"},
    {"name": "Vendor B", "price": 420, "rating": 4.2, "delivery": "5 Days"},
    {"name": "Vendor C", "price": 480, "rating": 4.8, "delivery": "2 Days"},
]

# ---------------- USER INPUT ----------------
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📦 Procurement Requirement")

    product = st.text_input("Product Name")
    quantity = st.number_input("Quantity", min_value=1, step=1)
    budget = st.number_input("Budget per item (₹)", min_value=1)

    submit = st.button("🔍 Analyze & Recommend")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- AI AGENT LOGIC ----------------
if submit:
    if product.strip() == "":
        st.warning("⚠️ Enter the product name")
    elif budget <= 0:
        st.warning("⚠️ Enter a valid budget")
    else:
        st.subheader("🧠 AI Agent Analysis")

        suitable_vendors = []

        for v in vendors:
            if v["price"] <= budget:
                suitable_vendors.append(v)

        if len(suitable_vendors) == 0:
            st.error("❌ No vendor is suitable for the given budget")
        else:
            best_vendor = sorted(
                suitable_vendors,
                key=lambda x: (x["price"], -x["rating"])
            )[0]

            total_cost = best_vendor["price"] * quantity

            st.markdown("<div class='success-box'>", unsafe_allow_html=True)
            st.write(f"✅ **Recommended Vendor:** {best_vendor['name']}")
            st.write(f"💰 **Price per item:** ₹{best_vendor['price']}")
            st.write(f"⭐ **Rating:** {best_vendor['rating']}")
            st.write(f"🚚 **Delivery Time:** {best_vendor['delivery']}")
            st.write(f"📊 **Total Cost:** ₹{total_cost}")
            st.write(f"🕒 **Analysis Time:** {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
            st.markdown("</div>", unsafe_allow_html=True)


# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("© 2026 Smart Procurement AI Agent | Built with Python & Streamlit")
