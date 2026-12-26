from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    
    # Login routes mapping to specific views
    path('login/', views.user_login_view, name='login'),
    path('login/user/', views.user_login_view, name='user_login'),
    path('login/subbranch/', views.subbranch_login_view, name='subbranch_login'),
    path('login/district/', views.district_login_view, name='district_login'),
    path('login/state/', views.state_login_view, name='state_login'),
    path('login/department/', views.department_login_view, name='department_login'),
    
    # Dashboard routes
    path('dashboard/user/', views.user_dashboard, name='user_dashboard'),
    path('dashboard/subbranch/', views.subbranch_dashboard, name='subbranch_dashboard'),
    path('dashboard/district/', views.district_dashboard, name='district_dashboard'),
    path('dashboard/state/', views.state_dashboard, name='state_dashboard'),
    path('dashboard/department/', views.department_dashboard, name='department_dashboard'),
]