from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter



# Dashboard views
from core import views
from dashboard.views import (
    DashboardSummary,
    admin_dashboard,
    analyst_dashboard,
    viewer_dashboard
)

# Records
from records.views import RecordViewSet, add_record_page, edit_record_page, record_list_page

# Users
from users.views import (
    LoginView,
    RegisterView,
    UserListView,
    add_user_page,
    login_page,
    logout_view,
    user_list_page   
)

# JWT Auth
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# Router
router = DefaultRouter()
router.register(r'records', RecordViewSet, basename='records')
router.register(r'users', UserListView, basename='users')


urlpatterns = [

    # 🔐 Frontend Routes
    path('', login_page, name='login'),           # 🌐 UI page
    path('api/login/', LoginView.as_view()),      # 🔐 API

    path('logout/', logout_view, name='logout'),

    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('analyst-dashboard/', analyst_dashboard, name='analyst_dashboard'),
    path('viewer-dashboard/', viewer_dashboard, name='viewer_dashboard'),

    # ⚙️ Django Admin
    path('admin/', admin.site.urls),

    # 🔑 API AUTH
    path('api/register/', RegisterView.as_view(), name='register'),
    # path('api/token/', TokenObtainPairView.as_view(), name='token'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    

    # 👤 User Management (Admin only)
    # path('api/users/', UserListView.as_view(), name='users'),
    # path('api/users/<int:id>/', UserListView.as_view(), name='user_detail_api'),

    # 📊 Dashboard API
    path('api/dashboard/', DashboardSummary.as_view(), name='dashboard'),

    # 💰 Records API
    path('api/', include(router.urls)),
    path('api/', include(router.urls)),

     # 👤 User Pages
    path('users/', user_list_page, name='user_list'),
    path('users/add/', add_user_page, name='add_user'),
    

    # 💰 Record Pages
    path('records/', record_list_page, name='record_list'),
    path('records/add/', add_record_page, name='add_record'),
    path('records/edit/', edit_record_page, name='edit_record_page'),
]