

from django.http import HttpResponse
from django.shortcuts import render
from listings.models import Band

# listings/views.py

def hello(request):
    bands = Band.objects.all()
    return HttpResponse(f"""
        <h1>Hello Django !</h1>
        <p>Mes groupes préférés sont :<p>
        <ul>
            <li>{bands[0].name}</li>
            <li>{bands[1].name}</li>
            <li>{bands[2].name}</li>
            <li>{bands[3].name}</li>
            <li>{bands[4].name}</li>
            <li>{bands[5].name}</li>
            <li>{bands[6].name}</li>
        </ul>
""")

def about(request):
    return HttpResponse('<h1>À propos</h1> <p>Nous adorons merch !</p>')

def index(request):
    return HttpResponse('<h1>Bienvenue </h1> <p>sur Django</p>')


def seconde(request):
    bands = Band.objects.all()
    return render(request, 'listings/seconde.html',{'bands':bands})

def third(request):
    bands = Band.objects.all()
    return render(request, 'listings/third.html',{'bands':bands})

def band_list(request):  # renommer la fonction de vue
   bands = Band.objects.all()
   return render(request,'listings/band_list.html', {'bands': bands})

def band_detail(request, id):
  band = Band.objects.get(id=id)  # nous insérons cette ligne pour obtenir le Band avec cet id
  return render(request,'listings/band_detail.html',{'band': band}) 


import pandas as pd
import plotly.express as px

def afficher_dataframe(request):
    df = pd.DataFrame({
        "Nom": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35]
    })

    fig = px.pie(
        df,
        names="Nom",
        values="Age"
    )
    




    graph_html = fig.to_html(full_html=True)

    return render(
        request,
        "listings/tableau.html",
        {"graph_html": graph_html}
    )