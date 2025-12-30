from django.shortcuts import render
from django.db.models import Q
from .models import *

def aub_website(request):
    # Get active programs for the homepage
    popular_programs = Program.objects.filter(is_active=True).order_by('-order')[:6]
    
    context = {
        'programs': popular_programs,
    }
    return render(request, 'website/index.html', context)

def programs_list(request):
    # Get all active programs
    all_programs = Program.objects.filter(is_active=True)
    
    # Get filter parameters with defaults
    degree_filter = request.GET.get('degree', 'all')
    faculty_filter = request.GET.get('faculty', 'all')
    search_query = request.GET.get('search', '')
    sort_by = request.GET.get('sort', 'order')
    
    # Start with all programs
    programs = all_programs
    
    # Apply degree filter
    if degree_filter != 'all':
        programs = programs.filter(degree_type=degree_filter)
    
    # Apply faculty filter
    if faculty_filter != 'all':
        # Map short faculty codes to full faculty names
        faculty_map = {
            'Finance': 'Finance & Accounting',
            'Business': 'Business & Management',
            'Technology': 'Technology & Engineering',
            'Languages': 'Languages & Humanities',
            'Law': 'Law & Economics'
        }
        faculty_name = faculty_map.get(faculty_filter, faculty_filter)
        programs = programs.filter(faculty=faculty_name)
    
    # Apply search filter
    if search_query:
        programs = programs.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(faculty__icontains=search_query)
        )
    
    # Apply sorting
    if sort_by == 'name':
        programs = programs.order_by('name')
    elif sort_by == 'tuition-low':
        programs = programs.order_by('tuition_fee')
    elif sort_by == 'tuition-high':
        programs = programs.order_by('-tuition_fee')
    elif sort_by == 'faculty':
        programs = programs.order_by('faculty')
    else:
        programs = programs.order_by('order', 'name')
    
    # Prepare context
    context = {
        'programs': programs,
        'total_count': all_programs.count(),
        'filters': {
            'degree': degree_filter,
            'faculty': faculty_filter,
            'search': search_query,
            'sort': sort_by,
        },
    }
    
    return render(request, 'website/programs.html', context)
    # Get all active programs
    all_programs = Program.objects.filter(is_active=True)
    
    # Get filter parameters with defaults
    degree_filter = request.GET.get('degree', 'all')
    faculty_filter = request.GET.get('faculty', 'all')
    search_query = request.GET.get('search', '')
    sort_by = request.GET.get('sort', 'order')  # Default sort by order
    
    # Start with all programs
    programs = all_programs
    
    # Apply degree filter
    if degree_filter != 'all':
        programs = programs.filter(degree_type=degree_filter)
    
    # Apply faculty filter - Note: Faculty names in your model are full names like "Finance & Accounting"
    if faculty_filter != 'all':
        # Map short faculty codes to full faculty names
        faculty_map = {
            'Finance': 'Finance & Accounting',
            'Business': 'Business & Management',
            'Technology': 'Technology & Engineering',
            'Languages': 'Languages & Humanities',
            'Law': 'Law & Economics'
        }
        faculty_name = faculty_map.get(faculty_filter, faculty_filter)
        programs = programs.filter(faculty=faculty_name)
    
    # Apply search filter
    if search_query:
        programs = programs.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(faculty__icontains=search_query)
        )
    
    # Apply sorting
    if sort_by == 'name':
        programs = programs.order_by('name')
    elif sort_by == 'tuition-low':
        programs = programs.order_by('tuition_fee')
    elif sort_by == 'tuition-high':
        programs = programs.order_by('-tuition_fee')
    elif sort_by == 'faculty':
        programs = programs.order_by('faculty')
    else:
        programs = programs.order_by('order', 'name')
    
    # Prepare context
    context = {
        'programs': programs,
        'total_count': all_programs.count(),
        'filters': {
            'degree': degree_filter,
            'faculty': faculty_filter,
            'search': search_query,
            'sort': sort_by,
        },
    }
    
    return render(request, 'website/programs.html', context)

# def track_application(request):
#     return render(request, 'amissions/track-application.html')