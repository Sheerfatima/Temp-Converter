import streamlit as st
st.subheader('Made by Sheerin Fatima')
st.title('Temperature Converter')
temp = st.radio('Select the unit for temperature: ',('Kelvin','Celsius','Fahrenheit'),)

x = st.number_input('Enter temperature:')
st.text(f'Temperature: {x}')

if st.button('Converter'):
    st.success('Temperature converted')
    if temp == 'Fahrenheit':
        C = (x - 32 ) * 5 / 9
        st.text(f'Temperature in Celsius: {round(C,2)}')
        K = (x - 32 * 5 / 9) + 273.15
        st.text(f'Temperature in Kelvin: {round(K,2)}')
    elif temp == 'Celsius':
        F = (x * 9/5) + 32
        st.text(f'Temperature in Fahrenheit: {round(F,2)}')
        K = x + 273.15
        st.text(f'Temperature in Kelvin: {round(K,2)}')
    elif temp == 'Kelvin':
        C = x - 273.15
        st.text(f'Temperature in Celsius: {round(C,2)}')
        F = (x * 9 / 5 + 32) - 273.15
        st.text(f'Temperature in Fahrenheit: {round(F,2)}')
    else:
        st.text('Invalid input')












