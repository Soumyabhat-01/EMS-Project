from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DepartmentViewSet, CompanyViewSet, MasterDataViewSet, EmployeeViewSet,
    UserRegisterView, UserLoginView, UserLogoutView, UserViewSet
)

router = DefaultRouter()
router.register(r'departments', DepartmentViewSet)
router.register(r'companies', CompanyViewSet)
router.register(r'masterdata', MasterDataViewSet)
router.register(r'employees', EmployeeViewSet)
router.register(r'users', UserViewSet)

urlpatterns = [
    path('', include(router.urls)),  # Includes all ViewSets like /users/, /departments/, etc.
    
    # Auth endpoints
    path('register/', UserRegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),

    # If using JWT Refresh/Verify tokens, you can optionally add:
    # path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
