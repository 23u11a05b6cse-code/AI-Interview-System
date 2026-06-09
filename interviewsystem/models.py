from django.db import models
from django.contrib.auth.models import User
import os

# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    desired_roles = models.CharField(max_length=255, blank=True, null=True)
    work_type = models.CharField(max_length=50, blank=True, null=True, default='Remote')
    profile_completeness = models.IntegerField(default=50)

    def __str__(self):
        return f"{self.user.username}'s Profile"

class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to='resumes/')
    filename = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    # Store extracted text if needed later
    extracted_text = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.filename
    
    @property
    def file_size_mb(self):
        try:
            return round(self.file.size / (1024 * 1024), 2)
        except:
            return 0

class JobDescription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    text_content = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='job_descriptions/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.company}"

    @property
    def is_file(self):
        return bool(self.file)

    @property
    def filename(self):
        if self.file:
            return os.path.basename(self.file.name)
        return None

class JobMatch(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, null=True, blank=True)
    job = models.ForeignKey(JobDescription, on_delete=models.CASCADE)
    match_percentage = models.IntegerField(default=0)
    matched_skills = models.CharField(max_length=255, blank=True, null=True)
    missing_skills = models.TextField(blank=True, null=True)
    ai_feedback = models.TextField(blank=True, null=True)
    interview_prep_tips = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, default='New') # New, Applied, Rejected, etc.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Match: {self.user.username} - {self.job.title}"

class Interview(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job_match = models.ForeignKey(JobMatch, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=255) # e.g., "Technical Round - Frontend Developer"
    company = models.CharField(max_length=255)
    date_time = models.DateTimeField()
    platform = models.CharField(max_length=100) # e.g., Google Meet
    link = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=50, default='Upcoming') # Upcoming, Completed, Cancelled

    def __str__(self):
        return f"Interview: {self.title} at {self.company}"
