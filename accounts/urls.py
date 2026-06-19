from django.urls import path
from . import views

urlpatterns = [
    path("", views.user_login, name="login"),
    path("register/", views.register, name="register"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("logout/", views.user_logout, name="logout"),
    path("edit-user/<int:user_id>/", views.edit_user, name="edit_user"),
    path("delete-user/<int:user_id>/", views.delete_user, name="delete_user"),
    path("contact/", views.contact_list, name="contact"),
    path("contact/add/", views.contact_create, name="contact_create"),
    path("contact/edit/<int:contact_id>/", views.edit_contact_status, name="edit_contact_status"),
    path("contact/delete/<int:contact_id>/", views.delete_contact, name="delete_contact"),
]
