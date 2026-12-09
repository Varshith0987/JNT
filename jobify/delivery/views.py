from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect,render
from .models import AppliedJob, Customer,JobNotification,SavedJob
# Create your views here.
def index(request):
    return render(request, 'delivery/index.html')
def open_signup(request):
    return render(request, 'delivery/signup.html')
def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile  = request.POST.get('mobile')
        address = request.POST.get('address')
        try:
            Customer.objects.get(username = username)
            return HttpResponse("Duplicate username!")
        except:
            Customer.objects.create(
                username = username,
                password = password,
                email = email,
                mobile = mobile,
                address = address,  
            )
    return render(request, 'delivery/signin.html')

def open_signin(request):
    return render(request, 'delivery/signin.html')

def signin(request):
    if request.method=="POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            Customer.objects.get(username = username, password = password)
            if username.lower()=="admin":
                return render(request, 'delivery/admin_home.html')
            else:
                job=JobNotification.objects.all()
                return render(request, 'delivery/jobseeker_home.html',{"jobs": job,"username": username})
        except Customer.DoesNotExist:
            return HttpResponse("Please singup before signin")

def signout(request):
    request.session.flush()
    return redirect('open_signin')

def open_add_job(request):
    return render(request, 'delivery/add_job.html')

def add_job(request):
    if request.method=="POST":
        job_title=request.POST.get('job_title')
        company_name=request.POST.get('company_name')
        job_role=request.POST.get('job_role')
        employment_type=request.POST.get('employment_type')
        experience=request.POST.get('experience')
        job_location=request.POST.get('job_location')
        salary=request.POST.get('salary')
        number_of_openings=request.POST.get('number_of_openings')
        deadline=request.POST.get('deadline')
        job_status=request.POST.get('job_status')
        required_skills=request.POST.get('required_skills')
        company_url=request.POST.get('company_url')
        apply_link=request.POST.get('apply_link')
        job_description=request.POST.get('job_description')

        try:
            JobNotification.objects.get(company_name=company_name)
            return HttpResponse("Duplicate company name!")
        except JobNotification.DoesNotExist:
            job_notification=JobNotification.objects.create(
                job_title=job_title,
                company_name=company_name,
                job_role=job_role,
                employment_type=employment_type,
                experience=experience,
                job_location=job_location,
                salary=salary,
                number_of_openings=number_of_openings,
                deadline=deadline,
                job_status=job_status,
                required_skills=required_skills,
                company_url=company_url,
                apply_link=apply_link,
                job_description=job_description,
            )
        return HttpResponse("Job notification added successfully!")
    return render(request, 'delivery/admin_home.html')

def admin_home(request):
    return render(request, 'delivery/admin_home.html')

def show_job(request):
    jobs = JobNotification.objects.all()
    return render(request, 'delivery/show_job.html',
                  {'jobList':jobs})


def open_update_job(request, job_id):
    try:
        job = JobNotification.objects.get(id=job_id)
        return render(request, 'delivery/update_job.html', {'job': job})
    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.")

def update_job(request, job_id):
    try:
        job = JobNotification.objects.get(id=job_id)
        if request.method == "POST":
            job = JobNotification.objects.get(id=job_id)
            job.job_title = request.POST.get('job_title')
            job.company_name = request.POST.get('company_name')
            job.job_role = request.POST.get('job_role')
            job.employment_type = request.POST.get('employment_type')
            job.experience = request.POST.get('experience')
            job.job_location = request.POST.get('job_location')
            job.salary = request.POST.get('salary')
            job.number_of_openings = request.POST.get('number_of_openings')
            job.deadline = request.POST.get('deadline')
            job.job_status = request.POST.get('job_status')
            job.required_skills = request.POST.get('required_skills')
            job.company_url = request.POST.get('company_url')
            job.apply_link = request.POST.get('apply_link')
            job.job_description = request.POST.get('job_description')

            job.save()
            return render(request, 'delivery/show_job.html', {'job': job})
    except JobNotification.DoesNotExist:
            return HttpResponse("Job not found.")

def delete_job(request, job_id):
    try:
        job = JobNotification.objects.get(id=job_id)
        job.delete()
        return redirect('show_job')
    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.")

def view_job(request, job_id): 
    try:
        job = JobNotification.objects.get(id=job_id)
        return render(request, 'delivery/view_job.html', {'job': job})
    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.")

def logout(request):
    request.session.flush()
    return redirect('open_signin')

def add_job_opening(request, job_id):
    try:
        job = JobNotification.objects.get(id=job_id)
        if request.method == "POST":
            job.number_of_openings += 1
            job.save()
            return redirect('show_job')
        return render(request, 'delivery/show_job.html', {'job': job})
    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.")


def view_details(request, job_id, username):
    try:
        job = JobNotification.objects.get(id=job_id)
        # Get the username from the URL parameters
        is_applied = False  # Placeholder for checking if the user has applied for the job
        is_saved = False  # Placeholder for checking if the user has saved/bookmarked the job

        # You can implement logic here to check if the user has applied or saved the job
        # For example, you might have a model that tracks applications and saved jobs

        return render(request, 'delivery/view_details.html', {
            'job': job,
            'username': username,
            'is_applied': is_applied,
            'is_saved': is_saved,
        })
    except JobNotification.DoesNotExist:
        return HttpResponse("Job not found.") 

def save_job(request, job_id, username):
    customer = get_object_or_404(
        Customer,
        username=username
    )
    job = get_object_or_404(
        JobNotification,
        id=job_id
    )
    SavedJob.objects.get_or_create(
        customer=customer,
        job=job
    )
    return redirect('saved_jobs', username=username)

def job_seeker_home(request, username):
    jobs = JobNotification.objects.all()
    return render(request, 'delivery/jobseeker_home.html', {'jobs': jobs, 'username': username})

def saved_jobs(request, username):
    customer = get_object_or_404(Customer, username=username)
    saved_entries = customer.saved_jobs.all()
    return render(request, 'delivery/saved_jobs.html', {'saved_entries': saved_entries, 'username': username})

def remove_saved_job(request, saved_id, username):
    saved_job = get_object_or_404(SavedJob, id=saved_id)
    saved_job.delete()
    return redirect('saved_jobs', username=username) 

def apply_job(request, job_id, username):
    customer = get_object_or_404(Customer, username=username)
    job = get_object_or_404(JobNotification, id=job_id)

    if AppliedJob.objects.filter(customer=customer, job=job).exists():
        return HttpResponse("You have already applied for this job.")

    AppliedJob.objects.create(customer=customer, job=job)
    return redirect('job_seeker_home', username=username)

def application_history(request, username):
    customer = get_object_or_404(Customer, username=username)
    applied_jobs = customer.applied_jobs.all()
    return render(
        request,
        'delivery/applications.html',
        {'applied_jobs': applied_jobs, 'username': username},
    ) 