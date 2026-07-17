from django.urls import path
from . import views

# urlpatterns = [
#     path('', views.index,name='index'),
# ]

urlpatterns = [
    path('', views.IndexView.as_view(),name='index'),
]
