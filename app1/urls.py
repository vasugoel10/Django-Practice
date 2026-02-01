from django.urls import path
from app1 import views
urlpatterns=[
    path("data/",views.DataCollector),
    # path("show1/",views)
]