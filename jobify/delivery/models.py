from django.db import models

# Create your models here.
class Customer(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=20)
    email = models.CharField(max_length=20)
    mobile = models.CharField(max_length=10)
    address = models.CharField(max_length=50)

class JobNotification(models.Model):
    EMPLOYMENT_TYPES= (
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Contract', 'Contract'),
        ('Internship','Internship'),
        ('Temporary', 'Temporary'),
    )
    STATUS_CHOICES= (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
        ('Paused', 'Paused'),
    )
    job_title = models.CharField(max_length= 50)
    company_name = models.CharField(max_length= 50)
    job_role = models.CharField(max_length= 50)
    employment_type = models.CharField(max_length= 20, choices=EMPLOYMENT_TYPES,default='Full-Time')
    experience = models.CharField(max_length=2)
    job_location = models.CharField(max_length=20)
    salary = models.CharField(max_length=30)
    number_of_openings=models.PositiveIntegerField(default=1)
    deadline = models.DateField()
    job_status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='Active')
    required_skills = models.CharField(max_length=100)
    company_url = models.URLField(blank=True,null=True)
    company_logo = models.URLField(max_length=500, blank=True, default='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=400&q=80')
    apply_link = models.URLField(blank=True,null=True)
    job_description = models.TextField()

Job=JobNotification 

class SavedJob(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='saved_jobs'
    )
    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )
    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} saved {self.job.job_title}"

class AppliedJob(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='applied_jobs'
    )
    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} applied for {self.job.job_title}"