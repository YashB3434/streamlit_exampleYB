import streamlit as st

st.title("this is where title comes as heading")
st.write("This is where the content comes as text")

# for sldier
slider_value = st.slider("Select a value", 0, 100, 50)
st.write(f"The selected value is: {slider_value}")

st.title("This is where the second title comes as heading")

checkbox_value = st.checkbox("Check this box")
if checkbox_value:
    st.write("The checkbox is checked!")  
else:
    st.write("The checkbox is not checked.") 
    
st.title("interactive text input example")
text_input_value = st.text_input("Enter some text")
st.write(f"The entered text is: {text_input_value}")