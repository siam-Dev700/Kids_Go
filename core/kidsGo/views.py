
from django.shortcuts import render, redirect
from django.core.exceptions import ValidationError

from .models import TransportApplication


def transport_application(request):

    if request.method == 'POST':

        # Get Form Data
        form_data = {
            'student_name': request.POST.get('student_name', '').strip(),

            'student_class': request.POST.get('student_class', '').strip(),

            'school_name': request.POST.get('school_name', '').strip(),

            'school_address': request.POST.get('school_address', '').strip(),

            'parent_name': request.POST.get('parent_name', '').strip(),

            'relationship': request.POST.get('relationship', '').strip(),

            'phone_number': request.POST.get('phone_number', '').strip(),

            'alternative_phone': request.POST.get('alternative_phone', '').strip(),

            'home_address': request.POST.get('home_address', '').strip(),

            'nearby_landmark': request.POST.get('nearby_landmark', '').strip(),

            'service_type': request.POST.get('service_type', '').strip(),
        }


        # Create Application Object
        application = TransportApplication(**form_data)


        # Validate Application
        try:
            application.full_clean()

        except ValidationError as e:

            return render(
                request,
                'kidsGo/application_form.html',
                {
                    'errors': e.message_dict,
                    'form_data': form_data
                }
            )


        # Save Application
        application.save()


        # Redirect After Successful Submission
        return redirect('application_success')


    return render(
        request,
        'kidsGo/application_form.html'
    )


def application_success(request):

    return render(
        request,
        'kidsGo/application_success.html'
    )