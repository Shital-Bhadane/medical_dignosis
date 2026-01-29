import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv(r"C:\Users\Admin\Documents\Python\Excel\medical_diagnosis_1200rows_training.csv")

le = LabelEncoder()

df['FamilyHistory'] = le.fit_transform(df['FamilyHistory'])
df['Smoking'] = le.fit_transform(df['Smoking'])
df['Alcohol'] = le.fit_transform(df['Alcohol'])
df['StressLevel'] = le.fit_transform(df['StressLevel'])
df['Disease'] = le.fit_transform(df['Disease'])


x = df[['Age','BP_systolic','Cholesterol','Weight_kg','BMI','BloodSugar','FastingSugar','ExerciseHours_Week','FamilyHistory','Smoking','Alcohol','StressLevel']]
y = df['Disease']

model = DecisionTreeClassifier()

model.fit(x,y)

fh = open('model.pkl', 'wb')
pickle.dump(model, fh)
fh.close()