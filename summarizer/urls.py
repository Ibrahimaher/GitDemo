from django.urls import path
from summarizer import views

urlpatterns = [
    path('summarize/', views.summarize, name='summarize'),
]
