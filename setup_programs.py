import os
import sys

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aub_website.settings')

import django
django.setup()

# Import from website app instead of admissions
from website.models import Program

# Clear existing programs (optional - uncomment if you want fresh start)
# Program.objects.all().delete()

# Programs data with descriptions
programs = [
    # Bachelor Degrees ($1200)
    ['Finance and Banking', 'Bachelor', 'Finance & Accounting', '4 years', 1200],
    ['Risk Management and Insurance', 'Bachelor', 'Finance & Accounting', '4 years', 1200],
    ['Accounting', 'Bachelor', 'Finance & Accounting', '4 years', 1200],
    ['International Business', 'Bachelor', 'Business & Management', '4 years', 1200],
    ['Supply Chain Management and Logistics', 'Bachelor', 'Business & Management', '4 years', 1200],
    ['Marketing', 'Bachelor', 'Business & Management', '4 years', 1200],
    ['Business and Enterprise Management', 'Bachelor', 'Business & Management', '4 years', 1200],
    ['Financial Technology', 'Bachelor', 'Technology & Engineering', '4 years', 1200],
    ['Business Information Technology', 'Bachelor', 'Technology & Engineering', '4 years', 1200],
    ['Computer Science and Engineering', 'Bachelor', 'Technology & Engineering', '4 years', 1200],
    ['Data Science', 'Bachelor', 'Technology & Engineering', '4 years', 1200],
    ['English for Business Communication', 'Bachelor', 'Languages & Humanities', '4 years', 1200],
    ['Teaching English as a Foreign Language', 'Bachelor', 'Languages & Humanities', '4 years', 1200],
    ['English for Translation and Interpreting', 'Bachelor', 'Languages & Humanities', '4 years', 1200],
    ['Law', 'Bachelor', 'Law & Economics', '4 years', 1200],
    ['Business Economics', 'Bachelor', 'Law & Economics', '4 years', 1200],
    
    # Associate Degrees ($850)
    ['Finance and Banking', 'Associate', 'Finance & Accounting', '2 years', 850],
    ['Accounting', 'Associate', 'Finance & Accounting', '2 years', 850],
    ['Insurance', 'Associate', 'Finance & Accounting', '2 years', 850],
    ['Logistics', 'Associate', 'Business & Management', '2 years', 850],
    ['Export-Import Management', 'Associate', 'Business & Management', '2 years', 850],
    ['Marketing', 'Associate', 'Business & Management', '2 years', 850],
    ['English', 'Associate', 'Languages & Humanities', '2 years', 850],
]

# Descriptions for each program
descriptions = {
    'Finance and Banking': 'Master financial management, investment strategies, and banking operations.',
    'Risk Management and Insurance': 'Learn to identify, assess, and mitigate financial risks in business.',
    'Accounting': 'Develop expertise in financial reporting, auditing, and taxation.',
    'International Business': 'Prepare for global business operations and cross-cultural management.',
    'Supply Chain Management and Logistics': 'Master logistics, procurement, and supply chain optimization.',
    'Marketing': 'Learn digital marketing, consumer behavior, and brand management.',
    'Business and Enterprise Management': 'Develop entrepreneurial skills and business leadership abilities.',
    'Financial Technology': 'Combine finance with technology for digital banking innovation.',
    'Business Information Technology': 'Bridge business needs with IT solutions and systems management.',
    'Computer Science and Engineering': 'Master software development, algorithms, and computer systems.',
    'Data Science': 'Learn data analysis, machine learning, and business intelligence.',
    'English for Business Communication': 'Develop professional English communication skills for business.',
    'Teaching English as a Foreign Language': 'Prepare for English teaching careers in international settings.',
    'English for Translation and Interpreting': 'Master translation and interpreting skills for professional settings.',
    'Law': 'Study legal principles, business law, and regulatory frameworks.',
    'Business Economics': 'Apply economic theory to business decision-making and strategy.',
    'Insurance': 'Understand insurance products, risk assessment, and sales.',
    'Logistics': 'Learn logistics operations, inventory management, and distribution.',
    'Export-Import Management': 'Master international trade procedures and documentation.',
    'English': 'Develop English language proficiency for business communication.',
}

count = 0
for i, (name, degree, faculty, duration, tuition) in enumerate(programs, 1):
    # Set subject labels based on program type
    subject1 = 'Math / គណិតវិទ្យា'
    subject2 = 'Civic / ពលរដ្ឋ'
    
    # Special cases
    tech_majors = ['Financial Technology', 'Business Information Technology', 'Computer Science and Engineering', 'Data Science']
    english_majors = ['English for Business Communication', 'Teaching English as a Foreign Language', 'English for Translation and Interpreting', 'English']
    
    if name in tech_majors:
        subject2 = 'Physics / រូបវិទ្យា'
    elif name in english_majors:
        subject1 = 'English Language / ភាសាអង់គ្លេស'
        subject2 = 'Literature / អក្សរសិល្ប៍'
    elif name == 'International Business':
        subject2 = 'History / ប្រវត្តិ'
    
    # Create or update program
    obj, created = Program.objects.update_or_create(
        name=name,
        degree_type=degree,
        defaults={
            'faculty': faculty,
            'duration': duration,
            'tuition_fee': tuition,
            'description': descriptions.get(name, 'No description available'),
            'order': i,
            'subject1_label': subject1,
            'subject2_label': subject2,
            'subject1_options': ['A', 'B', 'C', 'D', 'E', 'F', 'Auto'],
            'subject2_options': ['A', 'B', 'C', 'D', 'E', 'F', 'Auto'],
            'is_active': True,
        }
    )
    
    count += 1
    status = "✅ Created" if created else "↻ Updated"
    print(f"{status}: {name} ({degree}) - ${tuition}/year")

print(f"\n🎉 Successfully loaded {count} programs!")
print(f"Total programs in database: {Program.objects.count()}")

# Show summary
bachelor_count = Program.objects.filter(degree_type='Bachelor').count()
associate_count = Program.objects.filter(degree_type='Associate').count()
print(f"\n📊 Summary:")
print(f"   • Bachelor Degrees: {bachelor_count} programs at $1200/year")
print(f"   • Associate Degrees: {associate_count} programs at $850/year")