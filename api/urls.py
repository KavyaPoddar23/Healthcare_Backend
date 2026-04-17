from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [

    # Auth
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.LoginView.as_view(), name='login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Patients
    path('patients/', views.PatientListCreateView.as_view(), name='patient-list-create'),
    path('patients/<int:pk>/', views.PatientDetailView.as_view(), name='patient-detail'),

    # Doctors
    path('doctors/', views.DoctorListCreateView.as_view(), name='doctor-list-create'),
    path('doctors/<int:pk>/', views.DoctorDetailView.as_view(), name='doctor-detail'),

    # Mappings
    path('mappings/', views.MappingListCreateView.as_view(), name='mapping-list-create'),
    path('mappings/<int:patient_id>/', views.MappingByPatientView.as_view(), name='mapping-by-patient'),
    path('mappings/delete/<int:pk>/', views.MappingDeleteView.as_view(), name='mapping-delete'),
]