from django.urls import include, path

from config.records import views


urlpatterns = [
    path('records/', include('records.urls')),
    path('edit/', views.edit_record_page, name='edit_record_page'),

]