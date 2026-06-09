import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import UserProfile, Resume, JobDescription, JobMatch, Interview
from .utils import generate_ai_match

# --- Public Views ---

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

# --- Authentication Views ---

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = authenticate(request, username=email, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid email or password'})
            
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=email).exists():
            return render(request, 'register.html', {'error': 'Email is already registered'})
            
        user = User.objects.create_user(username=email, email=email, password=password, first_name=first_name, last_name=last_name)
        user.save()
        # Create UserProfile
        UserProfile.objects.create(user=user)
        auth_login(request, user)
        return redirect('dashboard')
        
    return render(request, 'register.html')

def logout_view(request):
    auth_logout(request)
    return redirect('home')

# --- Dashboard Views ---

@login_required(login_url='login')
def dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    # Get stats
    matches_count = JobMatch.objects.filter(user=request.user).count()
    resumes_count = Resume.objects.filter(user=request.user).count()
    
    # Get recent top matches
    top_matches = JobMatch.objects.filter(user=request.user).order_by('-match_percentage')[:3]
    
    # Get upcoming interviews
    upcoming_interviews = Interview.objects.filter(user=request.user, status='Upcoming', date_time__gte=timezone.now()).order_by('date_time')[:2]

    context = {
        'profile': profile,
        'matches_count': matches_count,
        'resumes_count': resumes_count,
        'top_matches': top_matches,
        'upcoming_interviews': upcoming_interviews,
    }
    return render(request, 'dashboard.html', context)

@login_required(login_url='login')
def job_descriptions(request):
    if request.method == 'POST':
        new_job = None
        if 'add_text' in request.POST:
            title = request.POST.get('title')
            company = request.POST.get('company')
            description = request.POST.get('description')
            if title and company and description:
                new_job = JobDescription.objects.create(user=request.user, title=title, company=company, text_content=description)
        elif 'upload_file' in request.POST:
            title = request.POST.get('title')
            company = request.POST.get('company')
            file = request.FILES.get('job_file')
            if title and company and file:
                new_job = JobDescription.objects.create(user=request.user, title=title, company=company, file=file)
        
        # If a job was created, run the AI match against their latest resume
        if new_job:
            latest_resume = Resume.objects.filter(user=request.user).order_by('-uploaded_at').first()
            if latest_resume:
                generate_ai_match(request.user, latest_resume, new_job)
                
        return redirect('job_descriptions')
        
    jobs = JobDescription.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'job_descriptions.html', {'jobs': jobs})

@login_required(login_url='login')
def resumes(request):
    if request.method == 'POST':
        if 'upload_resume' in request.POST:
            file = request.FILES.get('resume_file')
            if file:
                new_resume = Resume.objects.create(user=request.user, file=file, filename=file.name)
                # Run AI match against their latest job description
                latest_job = JobDescription.objects.filter(user=request.user).order_by('-created_at').first()
                if latest_job:
                    generate_ai_match(request.user, new_resume, latest_job)
                    
        elif 'delete_resume' in request.POST:
            resume_id = request.POST.get('resume_id')
            Resume.objects.filter(id=resume_id, user=request.user).delete()
        return redirect('resumes')

    resumes_list = Resume.objects.filter(user=request.user).order_by('-uploaded_at')
    return render(request, 'resumes.html', {'resumes': resumes_list})

@login_required(login_url='login')
def matches(request):
    matches_list = JobMatch.objects.filter(user=request.user).order_by('-match_percentage')
    return render(request, 'matches.html', {'matches': matches_list})

@login_required(login_url='login')
def apply_job(request, match_id):
    if request.method == 'POST':
        match = get_object_or_404(JobMatch, id=match_id, user=request.user)
        match.status = 'Applied'
        match.save()
        messages.success(request, f"Successfully applied for {match.job.title}!")
    return redirect('matches')

@login_required(login_url='login')
def interviews(request):
    now = timezone.now()
    upcoming = Interview.objects.filter(user=request.user, date_time__gte=now).order_by('date_time')
    past = Interview.objects.filter(user=request.user, date_time__lt=now).order_by('-date_time')
    return render(request, 'interviews.html', {'upcoming': upcoming, 'past': past})

@login_required(login_url='login')
def settings(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        if 'update_profile' in request.POST:
            # Update User
            request.user.first_name = request.POST.get('first_name', '')
            request.user.last_name = request.POST.get('last_name', '')
            request.user.email = request.POST.get('email', '')
            request.user.save()
            
            # Update Profile
            profile.phone_number = request.POST.get('phone_number', '')
            profile.desired_roles = request.POST.get('desired_roles', '')
            profile.work_type = request.POST.get('work_type', '')
            
            # Simple profile completeness calculation
            fields_filled = sum([bool(getattr(profile, f)) for f in ['phone_number', 'desired_roles', 'work_type']])
            user_fields = sum([bool(getattr(request.user, f)) for f in ['first_name', 'last_name', 'email']])
            profile.profile_completeness = int(((fields_filled + user_fields) / 6.0) * 100)
            profile.save()
            
            messages.success(request, 'Profile updated successfully!')
            return redirect('settings')
            
        elif 'delete_account' in request.POST:
            request.user.delete()
            return redirect('home')
            
    return render(request, 'settings.html', {'profile': profile})

# --- Admin Views ---
from django.contrib.auth.decorators import user_passes_test

def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_superuser:
            auth_login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, 'admin_login.html', {'error': 'Invalid admin credentials or you are not a superuser'})
            
    return render(request, 'admin_login.html')

@user_passes_test(lambda u: u.is_superuser, login_url='admin_login')
def admin_dashboard(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        company = request.POST.get('company')
        description = request.POST.get('description')
        file = request.FILES.get('job_file')
        bulk_file = request.FILES.get('bulk_job_file')
        
        if bulk_file and bulk_file.name.endswith('.txt'):
            try:
                content = bulk_file.read().decode('utf-8')
                blocks = content.split('==================================================')
                count = 0
                for block in blocks:
                    block = block.strip()
                    if not block: continue
                    lines = block.split('\n')
                    role, comp, desc, skills = "", "", "", ""
                    for line in lines:
                        line = line.strip()
                        if line.startswith('Role:'): role = line.replace('Role:', '').strip()
                        elif line.startswith('Company:'): comp = line.replace('Company:', '').strip()
                        elif line.startswith('Description:'): desc = line.replace('Description:', '').strip()
                        elif line.startswith('Required Skills:'): skills = line.replace('Required Skills:', '').strip()
                    
                    if role and comp:
                        full_desc = f"{desc}\n\nRequired Skills: {skills}"
                        new_job = JobDescription.objects.create(user=request.user, title=role, company=comp, text_content=full_desc)
                        count += 1
                        # Auto-recommend to all users by matching their latest resume
                        for u in User.objects.exclude(id=request.user.id):
                            latest_resume = Resume.objects.filter(user=u).order_by('-uploaded_at').first()
                            if latest_resume:
                                generate_ai_match(u, latest_resume, new_job)
                messages.success(request, f"Successfully bulk uploaded {count} Job Descriptions!")
            except Exception as e:
                messages.error(request, f"Error processing bulk file: {e}")
            return redirect('admin_dashboard')
        
        new_job = None
        if title and company:
            if file:
                new_job = JobDescription.objects.create(user=request.user, title=title, company=company, file=file)
            elif description:
                new_job = JobDescription.objects.create(user=request.user, title=title, company=company, text_content=description)
                
            if new_job:
                # Auto-recommend to all users by matching their latest resume
                for u in User.objects.exclude(id=request.user.id):
                    latest_resume = Resume.objects.filter(user=u).order_by('-uploaded_at').first()
                    if latest_resume:
                        generate_ai_match(u, latest_resume, new_job)
                        
        return redirect('admin_dashboard')

    users = User.objects.all().order_by('-date_joined')
    job_descriptions = JobDescription.objects.all().order_by('-created_at')
    applications = JobMatch.objects.filter(status='Applied').order_by('-created_at')
    
    context = {
        'users': users,
        'job_descriptions': job_descriptions,
        'applications': applications
    }
    return render(request, 'admin_dashboard.html', context)
