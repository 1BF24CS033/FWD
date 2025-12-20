from django.urls import path
from . import mongo_views

urlpatterns = [
    # Patient endpoints
    path('patients/', mongo_views.patient_list_create, name='patient-list-create'),
    path('patients/<str:patient_id>/', mongo_views.patient_detail, name='patient-detail'),
    
    # Consultation endpoints
    path('consultations/', mongo_views.consultation_list_create, name='consultation-list-create'),
    
    # Test endpoints
    path('tests/', mongo_views.test_list_create, name='test-list-create'),
    
    # Dashboard
    path('dashboard/stats/', mongo_views.dashboard_stats, name='dashboard-stats'),
    
    # Test Booking
    path('book-test/', mongo_views.book_test_with_patients, name='book-test'),
]