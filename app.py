from flask import Flask, render_template, request
import pickle

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) #n
model_path = os.path.join(BASE_DIR, "model.pkl") #n

model = pickle.load(open('model.pkl', 'rb'))

app = Flask(__name__)


@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        v1 = int(request.form['inp1'])
        v2 = int(request.form['inp2'])
        v3 = int(request.form['inp3'])
        v4 = int(request.form['inp4'])
        v5 = int(request.form['inp5'])
        v6 = int(request.form['inp6'])
        v7 = int(request.form['inp7'])
        v8 = int(request.form['inp8'])
        v9 = request.form['inp9']
        if v9 == 'no':
            v9 = 0
        else:
            v9 = 1

        v10 = request.form['inp10']
        if v10 == 'no':
            v10 = 0
        else:
            v10 = 1

        v11 = request.form['inp11']
        if v1 == 'no':
            v11 = 0
        elif v1 == 'occasional':
            v11 = 1
        else:
            v11 = 2

        v12 = request.form['inp12']
        if v12 == 'high':
            v12 = 0
        elif v12 == 'low':
            v12 = 1
        else:
            v12 = 2

        result = model.predict([[v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12]])
        result1 = ''

        if result[0] == 0:
            result1 = 'Diabetes'
        elif result[0] == 1:
            result1 = 'Healthy'
        else:
            result1 = 'Heart Disease'

        return render_template('result.html', res = result1)

#app.run(debug=True)

