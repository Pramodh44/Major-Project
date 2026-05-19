from django.shortcuts import render
import pandas as pd
from sklearn.model_selection import train_test_split
import tensorflow as tf
from tensorflow.keras.utils import to_categorical

# Create your views here.
def index(request):
    return render(request,'index.html')
def adminlogin(request):
    return render(request,'AdminApp/AdminLogin.html')

def AdminAction(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if username == 'Admin' and password == 'Admin':
            return render(request,"AdminApp/AdminHome.html")
        else:
            context = {'msg': 'Login Failed..!!'}
            return render(request,"AdminApp/AdminLogin.html",context)

def AdminHome(request):
    return render(request,'AdminApp/AdminHome.html')

def Upload(request):
    return render(request,'AdminApp/Upload.html')

global df
def UploadAction(request):
    global df
    if request.method=='POST':
        file = request.FILES['dataset']
        df = pd.read_csv(file)
        columns = df.columns.tolist()
        rows = df.head(10).values.tolist()
        context={'columns':columns,'rows':rows}
        return render(request,'AdminApp/ViewDataset.html',context)

global df,X,y,X_train,X_test,y_train, y_test
def preprocess(request):
    global df,X,y,X_train,X_test,y_train, y_test

    df['Gender'] =df['Gender'].map({"Male":0,"female":1})
    df["Diagnosis"] = df["Diagnosis"].astype("category").cat.codes  # Convert diagnosis to numeric labels

    # Features & labels
    X = df.drop(columns=["Patient_ID", "Treatment", "Hospital_ID","Diagnosis"])  # Drop irrelevant columns
    y = to_categorical(df["Diagnosis"])  # One-hot encode labels
    X_train,X_test,y_train, y_test =  train_test_split(X,y, test_size=0.2)

    context = {'msg': 'Preprocess Has Done','train':len(X_train),'test':len(X_test)}
    return render(request, 'AdminApp/SplitStatus.html', context)

def GenerateModel(request):
    model = tf.keras.models.Sequential([
        tf.keras.layers.Dense(16, activation='relu', input_shape=(X.shape[1],)),
        tf.keras.layers.Dense(8, activation='relu'),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    model.save("Model/global_model.h5")
    context = {'msg': 'Model Generated Successfully'}
    return render(request, 'AdminApp/AlgorithmStatus.html', context)


