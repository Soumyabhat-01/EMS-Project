from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Department, Company, MasterData, Employee


# -------------------------------
# User CRUD Serializer (Admin Use)
# -------------------------------
class UserCRUDSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'password',
            'first_name', 'last_name', 'is_staff', 'is_superuser'
        ]
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


# -------------------------------
# User Registration Serializer
# -------------------------------
class UserRegisterSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        if User.objects.filter(username__iexact=data['username']).exists():
            raise serializers.ValidationError({"username": "Username already taken."})
        if 'email' in data and User.objects.filter(email__iexact=data['email']).exists():
            raise serializers.ValidationError({"email": "Email already registered."})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)


# -------------------------------
# User View Serializer
# -------------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'first_name', 'last_name',
            'is_staff', 'is_superuser'
        ]


# -------------------------------
# Department Serializer
# -------------------------------
class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


# -------------------------------
# Company Serializer
# -------------------------------
class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'


# -------------------------------
# MasterData Serializer
# -------------------------------
class MasterDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = MasterData
        fields = '__all__'


# -------------------------------
# Employee Serializer
# -------------------------------
class EmployeeSerializer(serializers.ModelSerializer):
    gender_display = serializers.CharField(source='gender.value', read_only=True)
    marital_status_display = serializers.CharField(source='marital_status.value', read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)
    designation_display = serializers.CharField(source='designation.value', read_only=True)
    employee_type_display = serializers.CharField(source='employee_type.value', read_only=True)
    location_display = serializers.CharField(source='location.value', read_only=True)

    class Meta:
        model = Employee
        fields = (
            'id', 'user', 'first_name', 'last_name', 'email', 'phone_number', 'address',
            'date_of_birth', 'gender', 'marital_status', 'location',
            'department', 'company', 'designation', 'employee_type',
            'date_of_joining', 'salary', 'is_active', 'created_at', 'updated_at',
            'gender_display', 'marital_status_display', 'company_name',
            'department_name', 'designation_display', 'employee_type_display', 'location_display'
        )
        extra_kwargs = {
            'gender': {'required': True},
            'designation': {'required': True},
            'employee_type': {'required': True},
            'department': {'required': True},
            'company': {'required': True},
            'location': {'required': True},
        }
