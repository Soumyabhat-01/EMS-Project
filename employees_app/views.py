from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db.models import Count

from .models import Department, Company, MasterData, Employee
from .serializers import (
    UserSerializer,
    UserRegisterSerializer,
    UserCRUDSerializer,  # ✅ Make sure this is imported
    DepartmentSerializer,
    CompanySerializer,
    MasterDataSerializer,
    EmployeeSerializer
)

# -----------------------------
# ✅ User Authentication Views
# -----------------------------

class UserRegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                "message": "User registered successfully!",
                "username": user.username,
                "email": user.email
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'is_staff': user.is_staff,
                    'is_superuser': user.is_superuser
                }
            }, status=status.HTTP_200_OK)
        return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


class UserLogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        return Response({'detail': 'Successfully logged out.'}, status=status.HTTP_200_OK)

# -----------------------------
# ✅ Full CRUD ViewSet for Users
# -----------------------------

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('username')
    serializer_class = UserCRUDSerializer  # ✅ Use full CRUD serializer
    permission_classes = [IsAuthenticated]

# -----------------------------
# ✅ CRUD ViewSets for Other Models
# -----------------------------

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

class MasterDataViewSet(viewsets.ModelViewSet):
    queryset = MasterData.objects.all()  # ✅ THIS LINE IS REQUIRED
    serializer_class = MasterDataSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get('category', None)
        if category is not None:
            queryset = queryset.filter(category=category, is_active=True)
        return queryset


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        qs = self.get_queryset()

        data = {
            'total_employees': qs.count(),
            'male_employees': qs.filter(gender__value='Male').count(),
            'female_employees': qs.filter(gender__value='Female').count(),
            'other_gender_employees': qs.filter(gender__value='Other').count(),
            'permanent_employees': qs.filter(employee_type__value='Permanent').count(),
            'temporary_employees': qs.filter(employee_type__value='Temporary').count(),
            'contractor_employees': qs.filter(employee_type__value='Contractor').count(),
            'total_departments': Department.objects.count(),
            'total_locations': MasterData.objects.filter(category='Location').count(),
            'total_designations': MasterData.objects.filter(category='Designation').count(),
        }
        return Response(data, status=status.HTTP_200_OK)
