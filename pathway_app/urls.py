from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

# Define a list of url patterns
urlpatterns = [
    path('', views.four_year_plan_view, name='four_year_plan'),
    path('courses/', views.courses, name='courses'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('credits/', views.credits_summary, name='credits'),
    path('a_to_g_credits/', views.a_to_g_credits_summary, name='a_to_g_credits'),
    path('pathway_explorer/', views.pathway_explorer, name='pathway_explorer'),
    path('academic_pathway_explorer/', views.academic_pathway_explorer, name='academic_pathway_explorer'),
    path('settings/', views.settings_view, name='settings'),
    path('glossary/', views.glossary_view, name='glossary'),
    path('decline-cookies/', views.decline_cookies_view, name='decline_cookies'),
]