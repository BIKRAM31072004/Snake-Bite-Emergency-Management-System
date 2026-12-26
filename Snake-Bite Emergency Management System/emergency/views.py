from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import UserProfile, SubBranch, SnakeBiteEmergency

def home(request):
    return render(request, 'home.html')

# 1. User Registration View
def user_register(request):
    sub_branches = SubBranch.objects.all()
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        phone = request.POST.get('phone')
        state_name = request.POST.get('state_name')
        district_name = request.POST.get('district_name')
        sub_branch_id = request.POST.get('sub_branch_id')

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already taken!', 'sub_branches': sub_branches})

        user = User.objects.create_user(username=username, password=password)
        sub_branch_obj = SubBranch.objects.get(id=sub_branch_id) if sub_branch_id else None

        UserProfile.objects.create(
            user=user,
            role=role,
            phone=phone,
            state_name=state_name,
            district_name=district_name,
            sub_branch=sub_branch_obj
        )
        return redirect('login')

    return render(request, 'register.html', {'sub_branches': sub_branches})

# 2. Role-specific Login Helper
def handle_login(request, expected_role_title, dashboard_name):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            try:
                profile = user.userprofile
                # Intelligent role-based redirection to correct interface
                if profile.role == 'sub_branch':
                    return redirect('subbranch_dashboard')
                elif profile.role == 'district':
                    return redirect('district_dashboard')
                elif profile.role == 'state':
                    return redirect('state_dashboard')
                elif profile.role == 'department':
                    return redirect('department_dashboard')
                else:
                    return redirect('user_dashboard')
            except UserProfile.DoesNotExist:
                return redirect(dashboard_name)
        else:
            return render(request, 'login.html', {'error': 'Invalid Credentials', 'role_title': expected_role_title})
            
    return render(request, 'login.html', {'role_title': expected_role_title})

def user_login_view(request):
    return handle_login(request, 'User / Citizen Login', 'user_dashboard')

def subbranch_login_view(request):
    return handle_login(request, 'Sub-Branch Medical Login', 'subbranch_dashboard')

def district_login_view(request):
    return handle_login(request, 'District Command Login', 'district_dashboard')

def state_login_view(request):
    return handle_login(request, 'State Administration Login', 'state_dashboard')

def department_login_view(request):
    return handle_login(request, 'Department Headquarters Login', 'department_dashboard')

def user_logout(request):
    logout(request)
    return redirect('home')

# 3. Dashboards
@login_required
def user_dashboard(request):
    sub_branches = SubBranch.objects.all()
    if request.method == 'POST':
        patient_name = request.POST.get('patient_name')
        patient_phone = request.POST.get('patient_phone')
        sub_branch_id = request.POST.get('sub_branch_id')
        bite_photo = request.FILES.get('bite_photo')
        
        sub_branch = SubBranch.objects.get(id=sub_branch_id) if sub_branch_id else None
        
        SnakeBiteEmergency.objects.create(
            user=request.user,
            patient_name=patient_name,
            patient_phone=patient_phone,
            nearest_sub_branch=sub_branch,
            bite_photo=bite_photo
        )
        return redirect('user_dashboard')
        
    emergencies = SnakeBiteEmergency.objects.filter(user=request.user)
    return render(request, 'dashboards/user_dashboard.html', {'emergencies': emergencies, 'sub_branches': sub_branches})

@login_required
def subbranch_dashboard(request):
    try:
        profile = request.user.userprofile
        my_sub_branch = profile.sub_branch
        patients = SnakeBiteEmergency.objects.filter(nearest_sub_branch=my_sub_branch) if my_sub_branch else SnakeBiteEmergency.objects.all()
    except:
        patients = SnakeBiteEmergency.objects.all()
        my_sub_branch = None

    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        venom_status = request.POST.get('venomous_status')
        recovery_status = request.POST.get('recovery_status')
        
        patient = SnakeBiteEmergency.objects.get(id=patient_id)
        if venom_status: patient.venomous_status = venom_status
        if recovery_status: patient.recovery_status = recovery_status
        patient.save()
        return redirect('subbranch_dashboard')

    return render(request, 'dashboards/subbranch_dashboard.html', {'patients': patients, 'sub_branch': my_sub_branch})

@login_required
def district_dashboard(request):
    try:
        profile = request.user.userprofile
        dist_name = profile.district_name
        sub_branches = SubBranch.objects.filter(district__iexact=dist_name) if dist_name else SubBranch.objects.all()
        emergencies = SnakeBiteEmergency.objects.filter(nearest_sub_branch__in=sub_branches)
    except:
        sub_branches = SubBranch.objects.all()
        emergencies = SnakeBiteEmergency.objects.all()

    return render(request, 'dashboards/district_dashboard.html', {'sub_branches': sub_branches, 'emergencies': emergencies})

@login_required
def state_dashboard(request):
    try:
        profile = request.user.userprofile
        state_name = profile.state_name
        sub_branches = SubBranch.objects.filter(state__iexact=state_name) if state_name else SubBranch.objects.all()
        emergencies = SnakeBiteEmergency.objects.filter(nearest_sub_branch__in=sub_branches)
    except:
        sub_branches = SubBranch.objects.all()
        emergencies = SnakeBiteEmergency.objects.all()

    return render(request, 'dashboards/state_dashboard.html', {'sub_branches': sub_branches, 'emergencies': emergencies})

@login_required
def department_dashboard(request):
    total_emergencies = SnakeBiteEmergency.objects.count()
    sub_branches = SubBranch.objects.all()
    all_emergencies = SnakeBiteEmergency.objects.all()
    return render(request, 'dashboards/department_dashboard.html', {
        'total_emergencies': total_emergencies,
        'sub_branches': sub_branches,
        'all_emergencies': all_emergencies
    })







