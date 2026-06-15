import streamlit as st
import pandas as pd
import numpy as np
import pickle

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Laptop Price Predictor", page_icon="💻", layout="centered")

# ---------------- LOAD MODEL ----------------
model = pickle.load(open('C:/New folder/Laptop-price-predictor/pipe.pkl', 'rb'))
df = pickle.load(open('C:/New folder/Laptop-price-predictor/df.pkl', 'rb')) 

# ---------------- TITLE ----------------
st.title('💻 Laptop Price Predictor')
st.markdown('Predict laptop price using Machine Learning')

# ---------------- BRAND ----------------
company = st.selectbox('Brand', df['Company'].unique())

# ---------------- TYPE ----------------
type_name = st.selectbox('Type', df['TypeName'].unique())

# ---------------- RAM ----------------
ram = st.selectbox('RAM (GB)', [2,4,6,8,12,16,24,32,64])

# ---------------- WEIGHT ----------------
weight = st.number_input('Weight of Laptop (kg)', min_value=0.5, max_value=5.0, step=0.1)

# ---------------- TOUCHSCREEN ----------------
touchscreen = st.selectbox('Touchscreen', ['No', 'Yes'])

if touchscreen == 'Yes':
    touchscreen = 1
else:
    touchscreen = 0

# ---------------- IPS ----------------
ips = st.selectbox('IPS Display', ['No', 'Yes'])

if ips == 'Yes':
    ips = 1
else:
    ips = 0

# ---------------- SCREEN SIZE ----------------
screen_size = st.number_input('Screen Size (inches)', min_value=10.0, max_value=20.0, step=0.1)

# ---------------- RESOLUTION ----------------
resolution = st.selectbox(
    'Screen Resolution',
    [
        '1920x1080',
        '1366x768',
        '1600x900',
        '3840x2160',
        '3200x1800',
        '2880x1800',
        '2560x1600',
        '2560x1440',
        '2304x1440'
    ]
)

# ---------------- CPU ----------------
cpu = st.selectbox('CPU Brand', ['Intel Core i3', 'Intel Core i5', 'Intel Core i7', 'AMD Processor', 'Other Intel Processor'])

# ---------------- HDD ----------------
hdd = st.selectbox('HDD (GB)', [0,128,256,512,1024,2048])

# ---------------- SSD ----------------
ssd = st.selectbox('SSD (GB)', [0,8,128,256,512,1024])

# ---------------- GPU ----------------
gpu = st.selectbox('GPU', sorted(df['Gpu'].unique()))
gpu_brand = gpu.split()[0]

# ---------------- OS ----------------
os = st.selectbox('Operating System', df['os'].unique())

# ---------------- PROCESS RESOLUTION ----------------
X_res = int(resolution.split('x')[0])
Y_res = int(resolution.split('x')[1])

# ---------------- PPI ----------------
ppi = ((X_res**2) + (Y_res**2))**0.5 / screen_size

# ---------------- PREDICT BUTTON ----------------
if st.button('Predict Price'):

    query = pd.DataFrame({
     'Company': [company],
     'TypeName': [type_name],
     'Ram': [ram],
     'Weight': [weight],
     'Touchscreen': [touchscreen],
     'Ips': [ips],
     'ppi': [ppi],
     'Cpu_brand': [cpu],
     'HDD': [hdd],
     'SSD': [ssd],
     'Gpu': [gpu],
     
     'os': [os]
    })

    prediction = int(np.exp(model.predict(query)[0]))

    

    st.success(f'Estimated Laptop Price: ₹ {prediction:,}')
    print(query)
    print(len(query))
# ---------------- FOOTER ----------------
st.markdown('---')
st.caption('Made with Streamlit + Machine Learning')