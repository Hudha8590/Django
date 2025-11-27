from django.urls import path
from . import views
from .views import AboutView,ContactView
urlpatterns=[
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('dashboard/',views.dashboard),
    path('user_data/',views.user_data),
    path('go_to_home/',views.go_to_home),
    path('abouts/',AboutView.as_view()),
    path('contact/',ContactView.as_view())

]