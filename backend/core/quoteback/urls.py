from django.urls import path
from .views import QuotesApiView

urlpattern=[
    path('questions/',QuotesApiView.as_view() ),
]