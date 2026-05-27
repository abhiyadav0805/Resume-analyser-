import streamlit as st
import mysql.connector


def app():
    st.set_page_config(page_title="Profile", page_icon="👤")

    # Initialize session state variables if not present
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    if "user_email" not in st.session_state:
        st.session_state.user_email = ""

    # Check if user is logged in
    if not st.session_state.logged_in:
        st.error("❌ Please login first to view your profile")
        st.stop()

    st.title("👤 My Profile")

    try:
        # Fetch user details from database
        mydb = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            passwd="",
            database="resume_analyzer"
        )
        my = mydb.cursor()
        
        # If email is not in session, fetch it using the username
        email_to_use = st.session_state.user_email
        
        if not email_to_use and st.session_state.user_name:
            # Fallback: Get email using username
            my.execute("SELECT email FROM user_info WHERE user_name = %s", (st.session_state.user_name,))
            email_result = my.fetchone()
            if email_result:
                email_to_use = email_result[0]
                st.session_state.user_email = email_to_use
        
        if not email_to_use:
            st.warning("⚠️ Email not found in session. Please log in again.")
            st.stop()
        
        # Fetch complete user details from database
        my.execute("SELECT * FROM user_info WHERE email = %s", (email_to_use,))
        user = my.fetchone()

        if user:
            # Display user profile information
            st.markdown("---")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader("📋 Personal Details")
                
                profile_data = {
                    "👤 Name": user[0],
                    "✉️ Email": user[1],
                    "👥 User ID": user[2],
                    "📅 Date of Birth": user[4],
                    "📍 Address": user[5]
                }
                
                for label, value in profile_data.items():
                    st.write(f"**{label}:** {value}")
            
            with col2:
                st.markdown("###")
                initials = "".join([w[0].upper() for w in user[0].split()[:2]])
                st.markdown(f"""
                <div style="text-align: center; 
                            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                            border-radius: 15px;
                            padding: 30px;
                            color: white;
                            font-size: 48px;
                            font-weight: bold;">
                    {initials}
                </div>
                """, unsafe_allow_html=True)

            st.markdown("---")
            st.subheader("🔐 Account Actions")

            # Create two columns for buttons
            button_col1, button_col2 = st.columns(2)

            with button_col1:
                if st.button("🔑 Change Password", use_container_width=True, key="change_pwd"):
                    st.session_state.show_change_password = True

            with button_col2:
                if st.button("🚪 Logout", use_container_width=True, key="logout_btn"):
                    st.session_state.logged_in = False
                    st.session_state.user_email = ""
                    st.session_state.user_name = ""
                    st.success("✅ Logged out successfully!")
                    st.rerun()

            # Change password dialog
            if "show_change_password" in st.session_state and st.session_state.show_change_password:
                st.markdown("---")
                st.subheader("🔑 Change Password")

                with st.form("change_password_form"):
                    current_password = st.text_input("Current Password", type="password")
                    new_password = st.text_input("New Password", type="password")
                    confirm_password = st.text_input("Confirm New Password", type="password")

                    submit_btn = st.form_submit_button("Update Password")

                    if submit_btn:
                        # Validate current password
                        if not current_password:
                            st.error("❌ Current password is required")
                        elif not new_password:
                            st.error("❌ New password cannot be empty")
                        elif new_password != confirm_password:
                            st.error("❌ New passwords do not match")
                        elif len(new_password) < 6:
                            st.error("❌ New password must be at least 6 characters long")
                        else:
                            # Verify current password
                            my.execute(
                                "SELECT * FROM user_info WHERE email = %s AND passward = %s",
                                (st.session_state.user_email, current_password)
                            )
                            if my.fetchone():
                                # Update password
                                my.execute(
                                    "UPDATE user_info SET passward = %s WHERE email = %s",
                                    (new_password, st.session_state.user_email)
                                )
                                mydb.commit()
                                st.success("✅ Password changed successfully!")
                                st.session_state.show_change_password = False
                                st.rerun()
                            else:
                                st.error("❌ Current password is incorrect")

        else:
            st.error("❌ User profile not found in database")

        mydb.close()

    except Exception as e:
        st.error(f"❌ Error loading profile: {str(e)}")
