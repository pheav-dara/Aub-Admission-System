# views.py - CORRECTED FULL VERSION
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError
from django.core.exceptions import ValidationError
from website.models import Program
from .models import Application
from .forms import ApplicationForm

def application_form(request):
    # Get selected program from URL parameter
    program_id = request.GET.get('program_id')
    selected_program = None
    
    if program_id:
        try:
            selected_program = Program.objects.get(id=program_id, is_active=True)
        except Program.DoesNotExist:
            selected_program = None
            messages.warning(request, 'The selected program is not available.')
    
    # Handle form submission
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                application = form.save(commit=False)
                application.status = 'pending'
                
                # Get program ID from hidden field
                program_id = request.POST.get('program')
                print(f"Debug - Program ID from form: {program_id}")
                
                if not program_id:
                    # Try to get program by name as fallback
                    program_name = request.POST.get('program_name')
                    print(f"Debug - Program name from form: {program_name}")
                    
                    if program_name:
                        try:
                            program = Program.objects.get(name=program_name, is_active=True)
                            program_id = program.id
                            print(f"Debug - Found program by name: {program.id}")
                        except Program.DoesNotExist:
                            messages.error(request, f'Program "{program_name}" not found.')
                            programs = Program.objects.filter(is_active=True).order_by('order', 'name')
                            context = {
                                'form': form,
                                'programs': programs,
                                'selected_program': selected_program,
                                'application_fee': 25.00,
                            }
                            return render(request, 'admissions/application-form.html', context)
                
                # Set the program
                if program_id:
                    try:
                        program = Program.objects.get(id=program_id)
                        application.program = program
                        print(f"Debug - Set program: {program.name}")
                    except Program.DoesNotExist:
                        messages.error(request, 'Invalid program selected.')
                        programs = Program.objects.filter(is_active=True).order_by('order', 'name')
                        context = {
                            'form': form,
                            'programs': programs,
                            'selected_program': selected_program,
                            'application_fee': 25.00,
                        }
                        return render(request, 'admissions/application-form.html', context)
                else:
                    messages.error(request, 'Please select a program.')
                    programs = Program.objects.filter(is_active=True).order_by('order', 'name')
                    context = {
                        'form': form,
                        'programs': programs,
                        'selected_program': selected_program,
                        'application_fee': 25.00,
                    }
                    return render(request, 'admissions/application-form.html', context)
                
                # Set default values if not set
                if not application.payment_amount:
                    application.payment_amount = 25.00
                
                # Save the application (this will generate application_id)
                application.save()
                print(f"Debug - Application saved with ID: {application.application_id}")
                
                messages.success(
                    request,
                    f'✅ Application submitted successfully! '
                    f'Your Application ID: <strong>{application.application_id}</strong>'
                )
                return redirect('application_success', application_id=application.application_id)
                
            except IntegrityError as e:
                print(f"Debug - IntegrityError: {e}")
                messages.error(request, f'Database error: {e}. Please check all required fields.')
            except ValidationError as e:
                print(f"Debug - ValidationError: {e}")
                messages.error(request, f'Validation error: {e}')
            except Exception as e:
                print(f"Debug - General error: {e}")
                messages.error(request, f'An error occurred: {e}. Please try again.')
        else:
            # Debug form errors
            print("Form errors:", form.errors)
            # Show form with errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ApplicationForm()
    
    # Get all active programs
    programs = Program.objects.filter(is_active=True).order_by('order', 'name')
    
    context = {
        'form': form,
        'programs': programs,
        'selected_program': selected_program,
        'application_fee': 25.00,
    }
    
    return render(request, 'admissions/application-form.html', context)

def application_success(request, application_id):
    try:
        application = Application.objects.get(application_id=application_id)
        context = {'application': application}
        return render(request, 'admissions/application-success.html', context)
    except Application.DoesNotExist:
        messages.error(request, 'Application not found.')
        return redirect('application_form')

def track_application(request):
    # Debug: Print request method and data
    print(f"DEBUG - Request method: {request.method}")
    
    if request.method == 'POST':
        application_id = request.POST.get('application_id', '').strip().upper()
        
        # Debug logging
        print(f"DEBUG - Tracking Application ID: '{application_id}'")
        print(f"DEBUG - Raw POST data: {dict(request.POST)}")
        
        # Remove any whitespace or special characters
        application_id_clean = application_id.strip()
        
        if not application_id_clean:
            context = {
                'found': False,
                'error': 'Please enter an Application ID.',
                'application_id': application_id
            }
            return render(request, 'admissions/track_application.html', context)
        
        try:
            # Try to find the application by ID (case-insensitive search)
            application = Application.objects.get(application_id__iexact=application_id_clean)
            
            # Debug success
            print(f"DEBUG - Application found: {application.application_id}")
            print(f"DEBUG - Application status: {application.status}")
            print(f"DEBUG - Program: {application.program.name if application.program else 'No program'}")
            
            # Prepare timeline based on application status
            timeline = []
            
            # Always add submission date
            timeline.append({
                'date': application.created_at.strftime('%B %d, %Y'),
                'text': 'Application submitted',
                'active': True
            })
            
            # Add submitted_at if exists
            if application.submitted_at:
                timeline.append({
                    'date': application.submitted_at.strftime('%B %d, %Y'),
                    'text': 'Application officially submitted',
                    'active': True
                })
            
            # Add payment status if paid
            if application.payment_status:
                timeline.append({
                    'date': application.updated_at.strftime('%B %d, %Y'),
                    'text': 'Payment confirmed',
                    'active': True
                })
            
            # Add status-specific events
            if application.status == 'approved':
                timeline.append({
                    'date': application.updated_at.strftime('%B %d, %Y'),
                    'text': 'Application approved',
                    'active': True
                })
            elif application.status == 'enrolled':
                timeline.append({
                    'date': application.updated_at.strftime('%B %d, %Y'),
                    'text': 'Enrolled as student',
                    'active': True
                })
            elif application.status == 'rejected':
                timeline.append({
                    'date': application.updated_at.strftime('%B %d, %Y'),
                    'text': 'Application not approved',
                    'active': True
                })
            
            # Add scholarship status if applied
            if application.apply_scholarship:
                if application.scholarship_approved:
                    timeline.append({
                        'date': application.updated_at.strftime('%B %d, %Y'),
                        'text': 'Scholarship approved',
                        'active': True
                    })
                else:
                    timeline.append({
                        'date': application.created_at.strftime('%B %d, %Y'),
                        'text': 'Scholarship application submitted',
                        'active': True
                    })
            
            context = {
                'application': application,
                'found': True,
                'timeline': timeline,
                'application_id': application_id,  # Pass the submitted ID for the form
                'status_colors': {
                    'pending': 'warning',
                    'approved': 'success',
                    'rejected': 'danger',
                    'paid': 'info',
                    'enrolled': 'primary'
                },
                'status_icons': {
                    'pending': 'fas fa-clock',
                    'approved': 'fas fa-check-circle',
                    'rejected': 'fas fa-times-circle',
                    'paid': 'fas fa-dollar-sign',
                    'enrolled': 'fas fa-graduation-cap'
                }
            }
            
            return render(request, 'admissions/track_application.html', context)
            
        except Application.DoesNotExist:
            # Debug: Check what's in the database
            all_apps = Application.objects.all()[:5]
            print(f"DEBUG - First 5 applications in DB: {[app.application_id for app in all_apps]}")
            print(f"DEBUG - No application found with ID: '{application_id_clean}'")
            
            context = {
                'found': False,
                'error': f'No application found with Application ID: {application_id}',
                'application_id': application_id  # Pass back the ID for the form
            }
            return render(request, 'admissions/track_application.html', context)
        
        except Exception as e:
            print(f"DEBUG - Error tracking application: {str(e)}")
            import traceback
            traceback.print_exc()
            
            context = {
                'found': False,
                'error': f'An error occurred while searching for your application: {str(e)}',
                'application_id': application_id
            }
            return render(request, 'admissions/track_application.html', context)
    
    # GET request - show empty form
    print("DEBUG - GET request to track application")
    return render(request, 'admissions/track_application.html', {})

# Optional: Add a direct tracking URL for testing
def track_application_direct(request, application_id):
    """Direct URL for testing tracking with application ID in URL"""
    try:
        application = Application.objects.get(application_id=application_id)
        return redirect('track_application')
    except Application.DoesNotExist:
        messages.error(request, f'Application {application_id} not found.')
        return redirect('track_application')