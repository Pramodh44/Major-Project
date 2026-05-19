from django.shortcuts import render
import Database
import tensorflow as tf
import numpy as np

# Create your views here.
def Login(request):
    return render(request,'Hospital/Login.html')

def register(request):
    return render(request,'Hospital/Register.html')


def RegAction(request):
    if request.method == 'POST':
        name = request.POST['name']
        mobile = request.POST['mobile']
        location = request.POST['location']
        username = request.POST['username']
        password = request.POST['password']

        con = Database.getConnection()
        cur = con.cursor()
        cur.execute("select * from hsp where name='" + name + "'and location='" + location + "'")
        data = cur.fetchone()
        if data is None:
            cur = con.cursor()
            cur.execute(
                "insert into hsp values(null,'" + name + "','" + mobile + "','" + location + "','" + username + "','" + password + "')")
            con.commit()
            context={"msg":"Successfully Registered..!!"}
            return render(request,'Hospital/Register.html', context)
        else:
            context = {"msg": "Hospital is already exist..!!"}
            return render(request,'Hospital/Register.html', context)

def LogAction(request):
        username = request.POST['username']
        password = request.POST['password']

        con = Database.getConnection()
        cur = con.cursor()
        cur.execute("select * from hsp where username='" + username + "'and password='" + password + "'")
        data = cur.fetchone()
        if data is None:
            context = {"msg": "Login Failed..!!"}
            return render(request, 'Hospital/Login.html', context)
        else:
            request.session['id'] = data[0]
            request.session['name'] = data[1]
            request.session['location'] = data[2]
            return render(request,'Hospital/Home.html')

def UserHome(request):
    return render(request, 'Hospital/Home.html')

def Upload(request):
    return render(request, 'Hospital/Upload.html')

def UploadAction(request):
    if request.method == "POST":
        gender = request.POST['gender']
        age =request.POST['age']   # Receive JSON data
        diabetes = request.POST['diabetes']
        hypertensive = request.POST['hypertensive']
        Symptoms = request.POST['Symptoms']

        conn = Database.getConnection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO hospital_data (hospital_name,gender, age,diabetes,hypertensive,Symptoms) VALUES (%s,%s,%s,%s,%s,%s)",
                       (request.session["name"],gender, age, diabetes,hypertensive,Symptoms))
        conn.commit()
        conn.close()
        context = {"msg": "Data submitted successfully!"}
        return render(request, 'Hospital/Upload.html', context)

def TrianAIModel(request):
    conn = Database.getConnection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM hospital_data")
    all_data = cursor.fetchall()
    conn.close()

    X, y = [], []
    for row in all_data:

        X.append([int(row[1]), int(row[2]), int(row[3]),int(row[4]),int(row[5])])
        y.append(int(row[3]))

    model = tf.keras.models.load_model("Model/global_model.h5")
    history=model.fit(np.array(X), np.array(y), epochs=5)
    final_accuracy = history.history['acc'][-1]  # For training accuracy
    print(f"Final Training Accuracy: {final_accuracy * 100:.2f}%")
    model.save("Model/global_model.h5")
    context={'msg':f"Final Training Accuracy: {final_accuracy * 100:.2f}%"}
    return render(request, 'Hospital/Result.html', context)