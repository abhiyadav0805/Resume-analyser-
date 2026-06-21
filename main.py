import streamlit as st
from streamlit_option_menu import option_menu
import sign_up 
import profile as profile_page
import Resume_analyzer
import index

st.set_page_config (
    page_title="Resume analyzer",
    page_icon="📃"

)

class MultiApp:
    def __init__(self):
        self.apps=[]

    def add_app(self, title,function):
        self.apps.append({
            "title" :title,
            "function":function           
                          
                          
           } )
        

    def run(self):
        with st.sidebar:
            app = option_menu( 
                menu_title='Options',
                options=['Home', 'Resume analyzer','Account','Profile'],
                icons =['house-fill', 'file-earmark-pdf', 'person-plus-fill', 'person-circle'],
                menu_icon='chat-text-fill',
                default_index=0,
                
                styles={
                    "container":{
                        "padding":"5!important",
                        "background":"black"

                        
                    },"icon":{
                        "color":"white",
                        "font":"23px"

                    },"nav-link":{
                        "color":"white",
                        "font-size":"20px",
                        "text-align":"left",
                        "margin":"0px"
                        

                    },"nav-link-selected":{
                        "background-color":"#02ab21"

                    },
                    "nav-link-hover":{
                        "background-color":"#5a5dec"

                    }
                }  )
         
        if app == "Home":
            index.app()
        if app == "Resume analyzer":
            Resume_analyzer.app()
        if app == "Account":
            sign_up.app()
        if app == "Profile":
            profile_page.app()
            
obj =MultiApp()
obj.run()
 


