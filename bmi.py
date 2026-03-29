import streamlit as st

st.title("BMI calculator")

weight = st.number_input("Enter your weight in kg")
status = st.radio("Select your weight format:", ('cms','feet','meters'))

try: 
    if status == 'meters':
        height = st.number_input('meters')
        bmi = weight/((height)**2)
    elif status == 'feet':
        height = st.number_input('feet')
        bmi = weight/((height)**2)
    elif status == 'cms':
        height = st.number_input('cms')
        bmi = weight/((height)**2)
except:
    print('Zero division error')

if (st.button('Calculate BMI')):
    st.write(f"Your BMI index is {bmi:.2f}")

    if (bmi<18.5):
        st.warning('You are under weight')
    elif (bmi>=18.5 and bmi< 24.9):
        st.success('You are healthy')
    elif (bmi>=24.9 and bmi < 29.9):
        st.error('You are overweight')
    elif (bmi>30):
        st.warning('You are extremly over weight')