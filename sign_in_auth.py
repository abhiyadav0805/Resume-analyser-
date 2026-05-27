import streamlit as st 
import mysql.connector

def app():
    st.title('Welcome to Resume analyzer')
    
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    if "user_email" not in st.session_state:
        st.session_state.user_email = ""

    if st.session_state.logged_in:
        st.title(f"Welcome {st.session_state.user_name} 👋")
        st.success("You are logged in!")
    
    st.subheader('To use the app you have to  Login first')
    choice = st.pills('Login/Signup',['Login','sign up'])
    
    if choice == "Login":
        user_id = st.text_input("enter you email" , key="user_id" )
        passward  = st.text_input("enter your password", type='password')
        login_button = st.button('Login')
        st.markdown("""
<style>
                    
                    .stApp{
                    # background-image: linear-gradient(to bottom right,#ff9ecf,#7effbe);
                    }
                    .st-key-user_id input{
                    background-color:transparent;
                    color:white;
                    border: none;
                    border-bottom: 2px solid #ccc;
                    border-radius: 0;
                    background: transparent;
                    transition: all 0.3s ease;         
                    }
                    
                    
                    
                    .stButton> button {
                    color:black;
                    box-shadow:2px 2px #2ecc71;
                    background-color : white;
                    transition: all 0.3s ease;
                    }
                    div.stButton > button:hover {
                        transform: translateY(-3px);
                        background-color:blue ;
                        border: 2px solid #FF4B4B;
                         box-shadow: 0 0 10px rgba(255, 75, 75, 0.6);
                    }
                    
                    
                    
</style>
                    

""", unsafe_allow_html=True)
        if login_button:
            mydb =mysql.connector.connect(host="127.0.0.1", user ="root", passwd="", database="resume_analyzer")
            my= mydb.cursor() 
            my.execute("SELECT * FROM user_info WHERE email = %s AND passward = %s", (user_id, passward))
            user = my.fetchone()

            if user:
                st.session_state.logged_in = True
                st.session_state.user_name = user[0]
                st.session_state.user_email = user[1]
                st.success(f"Welcome {user[0]}!")
                st.rerun()
            else:
                st.error("Wrong email or password")
            


    if choice == 'sign up':
        user_name = st.text_input("Enter your name ",key= "user_name")
        email= st.text_input("Enter your eamil", key="email")
        user_id =st.text_input("Enter you User id")
        passward  = st.text_input("Enter your password", type='password' )
        dob = st.date_input("Enter you date of Birth")
        address = st.text_area("Enter your Address ")
        create = st.button("Create My account")
        
        if create:
            mydb =mysql.connector.connect(host="127.0.0.1", user ="root", passwd="", database="resume_analyzer")
            my= mydb.cursor()
            my.execute("insert into user_info values("+"'"+user_name+"'"+","+"'"+email+"'"+","+"'"+user_id+"'"+","+"'"+passward+"'"+","+"'"+str(dob)+"'"+","+"'"+address+"'"+")")
            mydb.commit()
            st.success("Created a new user")
            @st.dialog("Your details")
            def get_data ():
                st.write(user_name)
                st.write(email)
                st.write(user_id)
                st.write(passward)
                st.write( dob)
                st.write(address)
                
            get_data()
