import streamlit as st
st.sidebar.title("Sidebar")
h=st.sidebar.text_input("Enter the name")
se=st.selectbox("Select your div",["A1","A2","A3"])
c1,c2,c3=st.columns(3)
with c1:
    st.title("Details")
    t1=st.number_input("Enter your t1 marks",0,25)
    t2=st.number_input("Enter your t2 marks",0,25)
    t3=st.number_input("Enter your t3 marks",0,25)
    t4=st.number_input("Enter your t4 marks",0,25)

    if st.button("Submit"):
        total=t1+t2+t3+t4
        st.write("Name: "+h)
        st.write("Div: "+se)
        st.write("T1 Marks: "+str(t1))
        st.write("T2 Marks: "+str(t2))
        st.write("T3 Marks: "+str(t3))
        st.write("T4 Marks: "+str(t4))
        st.write("Total Marks: "+str(total))
with c2:
    st.title("Analytics")   
    with st.expander("Click here"):
        total=t1+t2+t3+t4
        st.write("Total Marks: "+str(total))
        st.write("Average Marks: "+str(total/4))
        avg=total/4
        if avg>20:
            st.success("Grade A")
        elif avg>15:
            st.warning("Grade B")  
        else:
            st.error("Grade C")      
with c3:
    st.title("Graph")    
    t=[t1,t2,t3,t4]
    st.line_chart(t)
    st.bar_chart(t)