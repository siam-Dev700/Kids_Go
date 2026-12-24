from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.views.decorators.http import require_POST
from kidsGo.models import TransportApplication
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


def admin_login(request):

    
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

    
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_superuser:

        
            login(request, user)

            return redirect('dashboard')

        else:

            error = 'Invalid username or password.'

            return render(request, 'AdminPanel/login.html', {
                'error': error
            })

    return render(request, 'AdminPanel/login.html')



admin_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_superuser,
    login_url='admin_login'
)


@admin_required
def dashboard(request):

    applications = TransportApplication.objects.all()

    return render(request, 'AdminPanel/dashboard.html', {
        'applications': applications
    })



@admin_required
def application_detail(request, application_id):

    application = get_object_or_404(
        TransportApplication,
        id=application_id
    )

    return render(request, 'AdminPanel/application_detail.html', {
        'application': application
    })



@admin_required
@require_POST
def confirm_application(request, application_id):

    application = get_object_or_404(
        TransportApplication,
        id=application_id
    )

    application.status = TransportApplication.Status.APPROVED
    application.save()

    return redirect('dashboard')

@admin_required
@require_POST
def delete_application(request, application_id):

    application = get_object_or_404(
        TransportApplication,
        id=application_id
    )

    application.delete()

    return redirect('dashboard')



@admin_required
@require_POST
def admin_logout(request):

    logout(request)

    return redirect('admin_login')



@admin_required
def change_password(request):

    errors = {}

    if request.method == 'POST':

        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        # Check Current Password
        if not request.user.check_password(current_password):
            errors['current_password'] = 'Current password is incorrect.'

        # Check New Password Match
        if new_password != confirm_password:
            errors['confirm_password'] = 'Passwords do not match.'

        # Validate New Password
        try:
            validate_password(new_password, request.user)

        except ValidationError as e:
            errors['new_password'] = e.messages

        # If Everything is Correct
        if not errors:

            request.user.set_password(new_password)
            request.user.save()

            update_session_auth_hash(request, request.user)

            return redirect('dashboard')

    return render(request, 'AdminPanel/change_password.html', {
        'errors': errors
    })


@admin_required
def account_settings(request):

    errors = {}

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()

        User = request.user.__class__

        if not username:
            errors['username'] = 'Username is required.'

        elif User.objects.exclude(
            id=request.user.id
        ).filter(username=username).exists():

            errors['username'] = 'Username already exists.'

        if email and User.objects.exclude(
            id=request.user.id
        ).filter(email=email).exists():

            errors['email'] = 'Email already exists.'

        if not errors:

            request.user.username = username
            request.user.email = email

            request.user.save()

            return redirect('dashboard')

    return render(request, 'AdminPanel/account_settings.html', {
        'errors': errors
    })