from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('plainte/create/', views.create_plainte, name='create_plainte'),
    path('plainte/follow/', views.follow, name='follow_plainte'),
    path('plainte/edit/<int:id_plainte>/', views.edit_plainte, name='edit_plainte'),
    path('plainte/delete/<int:id>/', views.plaint_delete, name='plaint_delete'),

    # admin-like views (app-specific, not Django admin)
    path('admin/login/', views.admin_login, name='admin_login'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/plainte/<int:plainte_id>/update_status/', views.update_plaint_status, name='update_plaint_status'),
]
