import streamlit as st
import json
from datetime import datetime

st.set_page_config(page_title="Changelog Generator", layout="wide")
st.title("🚀 AI-Powered Changelog Generator")
st.markdown("### Transform engineering work into compelling customer narratives")

# Input sections
col1, col2 = st.columns(2)

with col1:
    st.subheader("Release Info")
    version = st.text_input("Version", value="v1.2.3")
    product_name = st.text_input("Product Name", value="MyAwesomeProduct")
    tone = st.selectbox("Tone", ["Professional", "Friendly", "Technical", "Exciting"], index=0)

with col2:
    st.subheader("Input Data")
    pr_list = st.text_area("Merged PRs (one per line or JSON)", height=150, 
                          placeholder="PR-123: Fix login bug\nPR-124: Add new dashboard")
    tickets = st.text_area("Jira Tickets (one per line or JSON)", height=150,
                          placeholder="TICKET-456: Improve performance")

if st.button("Generate Changelog", type="primary"):
    if not pr_list or not tickets:
        st.error("Please provide PRs and Tickets data")
    else:
        with st.spinner("Analyzing changes and crafting narratives..."):
            # Simulated processing
            changelog = {
                "version": version,
                "product": product_name,
                "date": datetime.now().strftime("%B %d, %Y"),
                "technical_changelog": {
                    "breaking_changes": [
                        {"description": "Example breaking change", "migration": "Update your code like this: ..."}
                    ],
                    "added": ["New API endpoint: def new_feature()"],
                    "changed": ["Improved error handling"],
                    "fixed": ["Root cause: ..."]
                },
                "product_changelog": [
                    {"headline": "Faster loading for large datasets", "benefit": "Users can now analyze bigger data without waiting."}
                ],
                "executive_summary": "This release focuses on performance and usability...",
                "communications": {
                    "slack": "🚀 New release!",
                    "email_subjects": ["Exciting updates in " + version],
                    "social": "Check out our latest features! #ProductName",
                    "docs_banner": "What's new in this release..."
                }
            }
            
            st.success("Changelog generated successfully!")
            
            # Display sections
            tab1, tab2, tab3, tab4 = st.tabs(["Technical", "Product", "Executive", "Communications"])
            
            with tab1:
                st.json(changelog["technical_changelog"])
            
            with tab2:
                for item in changelog["product_changelog"]:
                    st.markdown(f"**{item['headline']}**\n{item['benefit']}")
            
            with tab3:
                st.write(changelog["executive_summary"])
            
            with tab4:
                comm = changelog["communications"]
                st.subheader("Slack Announcement")
                st.code(comm["slack"])
                st.subheader("Email Subjects")
                for subj in comm["email_subjects"]:
                    st.write(subj)
                st.subheader("Social Post")
                st.write(comm["social"])
                st.subheader("Docs Banner")
                st.write(comm["docs_banner"])
            
            # Download button
            st.download_button("Download Full JSON", json.dumps(changelog, indent=2), 
                             file_name=f"changelog_{version}.json")

# LinkedIn sentences example
st.sidebar.header("LinkedIn Post Ideas")
st.sidebar.markdown("""
**Suggested LinkedIn Posts:**

1. "Thrilled to announce the latest release of {product}! We've supercharged performance and added features our customers have been requesting. Check out the full changelog. #ProductLaunch #Innovation"

2. "Big updates rolling out today for {product} v{version}! Faster, more reliable, and packed with new capabilities. What are you most excited about? 👇 #TechUpdates"

3. "Our team has been hard at work delivering meaningful improvements. From bug fixes to new features, this release makes {product} even better for our users."
""".format(product=product_name, version=version))
