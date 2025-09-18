import streamlit as st
import joblib as jb
model=jb.load('flowerClassifier.pkl')

st.title('My App')
st.write('enter flower measurements to predict the iris species')
ids=st.number_input('enter id')
sepal_length=st.number_input('enter sepal length')
sepal_width=st.number_input('enter sepal width')
petal_length=st.number_input('enter petal length')
petal_width=st.number_input('enter petal_width')
if st.button('predict'):
    newData=[[ids,sepal_length,sepal_width,petal_length,petal_width]]
    prediction= model.predict(newData)
    st.write(prediction)
    if prediction==0:
        st.success('the predicted class is setosa')
    elif prediction==1:
        st.success('the prediction is versicolor')
    else:
        st.success('the prediction is virginica')
