from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
import pickle
import os
import pandas as pd

model_path = os.path.join(settings.BASE_DIR, "random_forest_pipeline.pkl") 

with open(model_path, "rb") as file:
    model = pickle.load(file)

def home(request):
    pred = None
    if request.method == "POST":   
        data = {
            'age': [int(request.POST['age'])],
            'sex': [request.POST['sex']],
            'weight': [float(request.POST['weight'])],
            'bmi': [float(request.POST['bmi'])],
            'hereditary_diseases': [request.POST['hereditary_diseases']],
            'no_of_dependents': [int(request.POST['no_of_dependents'])],
            'smoker': [int(request.POST['smoker'])],
            'city': [request.POST['city']],
            'bloodpressure': [float(request.POST['bloodpressure'])],
            'diabetes': [int(request.POST['diabetes'])],
            'regular_ex': [float(request.POST['regular_ex'])],
            'job_title': [request.POST['job_title']]
        }
        
        input_df = pd.DataFrame(data)
        pred = model.predict(input_df)[0]  # Get first prediction

    return render(request, 'index.html', {"prediction": pred})
