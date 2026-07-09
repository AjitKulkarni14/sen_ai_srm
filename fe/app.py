import streamlit as st
import requests


BASE_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="SenAI CRM Intelligence",
    layout="wide"
)

st.title("SenAI CRM Intelligence System")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Threads",
        "AI Reasoning"
    ]
)

if page == "Dashboard":
    # LOAD DASHBOARD STATS
    response = requests.get(
        f"{BASE_URL}/dashboard/stats"
    )

    stats = response.json()


    # METRICS
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Emails",
            stats["total_emails"]
        )

    with col2:
        st.metric(
            "Spam Emails",
            stats["spam_emails"]
        )

    with col3:
        st.metric(
            "Security Incidents",
            stats["security_incidents"]
        )

    with col4:
        st.metric(
            "Critical Cases",
            stats["critical_cases"]
        )


    st.divider()


    # CATEGORY BREAKDOWN
    st.subheader("Category Breakdown")

    response = requests.get(
        f"{BASE_URL}/analytics/category-breakdown"
    )

    category_data = response.json()

    st.bar_chart(
        category_data["category_breakdown"]
    )

elif page == "Threads":

    st.header("Thread Viewer")

    contact_email = st.text_input(
        "Enter customer email"
    )

    if st.button("Load Threads"):

        response = requests.get(
            f"{BASE_URL}/threads/{contact_email}"
        )

        if response.status_code != 200:

            st.error("No threads found")

        else:

            data = response.json()

            for thread in data["threads"]:

                with st.expander(
                    f"{thread['subject']} ({thread['thread_id']})"
                ):

                    for email in thread["emails"]:

                        st.markdown(
                            f"""
                            ### {email['subject']}

                            **Category:** {email['category']}

                            **Urgency:** {email['urgency']}

                            **Sentiment:** {email['sentiment_score']}

                            **Message:**
                            {email['body']}
                            """
                        )

                        st.divider()

elif page == "AI Reasoning":

    st.header("AI Agent Reasoning")

    email_id = st.number_input(
        "Enter Email ID",
        min_value=1,
        step=1
    )

    if st.button("Run Agent"):

        response = requests.post(
            f"{BASE_URL}/agent/dry-run/{email_id}"
        )

        if response.status_code != 200:

            st.error("Email not found")

        else:

            data = response.json()

            st.subheader("Email")

            st.write(
                f"Subject: {data['subject']}"
            )

            st.write(
                f"Category: {data['category']}"
            )

            st.divider()

            st.subheader("Agent Thoughts")

            for thought in data["thoughts"]:

                st.info(thought)

            st.divider()

            st.subheader("Planned Actions")

            for action in data["actions"]:

                st.success(action)

            st.divider()

            st.subheader("Retrieved Knowledge")

            for chunk in data["rag_results"]:

                with st.expander(
                    chunk["source"]
                ):

                    st.write(chunk["text"])