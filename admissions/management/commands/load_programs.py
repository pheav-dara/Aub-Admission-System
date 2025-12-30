from django.core.management.base import BaseCommand
from admissions.models import Program

class Command(BaseCommand):
    help = 'Load initial programs data'
    
    def handle(self, *args, **options):
        # Simple programs data without complex templates
        programs_data = [
            # ========== BACHELOR DEGREES ($1200) ==========
            # Finance & Accounting
            {'name': 'Finance and Banking', 'degree_type': 'Bachelor', 'faculty': 'Finance & Accounting', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 1,
             'description': 'Master financial management, investment strategies, and banking operations.'},
            {'name': 'Risk Management and Insurance', 'degree_type': 'Bachelor', 'faculty': 'Finance & Accounting', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 2,
             'description': 'Learn to identify, assess, and mitigate financial risks in business.'},
            {'name': 'Accounting', 'degree_type': 'Bachelor', 'faculty': 'Finance & Accounting', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 3,
             'description': 'Develop expertise in financial reporting, auditing, and taxation.'},
            
            # Business & Management
            {'name': 'International Business', 'degree_type': 'Bachelor', 'faculty': 'Business & Management', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 4,
             'description': 'Prepare for global business operations and cross-cultural management.'},
            {'name': 'Supply Chain Management and Logistics', 'degree_type': 'Bachelor', 'faculty': 'Business & Management', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 5,
             'description': 'Master logistics, procurement, and supply chain optimization.'},
            {'name': 'Marketing', 'degree_type': 'Bachelor', 'faculty': 'Business & Management', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 6,
             'description': 'Learn digital marketing, consumer behavior, and brand management.'},
            {'name': 'Business and Enterprise Management', 'degree_type': 'Bachelor', 'faculty': 'Business & Management', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 7,
             'description': 'Develop entrepreneurial skills and business leadership abilities.'},
            
            # Technology & Engineering
            {'name': 'Financial Technology', 'degree_type': 'Bachelor', 'faculty': 'Technology & Engineering', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 8,
             'description': 'Combine finance with technology for digital banking innovation.'},
            {'name': 'Business Information Technology', 'degree_type': 'Bachelor', 'faculty': 'Technology & Engineering', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 9,
             'description': 'Bridge business needs with IT solutions and systems management.'},
            {'name': 'Computer Science and Engineering', 'degree_type': 'Bachelor', 'faculty': 'Technology & Engineering', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 10,
             'description': 'Master software development, algorithms, and computer systems.'},
            {'name': 'Data Science', 'degree_type': 'Bachelor', 'faculty': 'Technology & Engineering', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 11,
             'description': 'Learn data analysis, machine learning, and business intelligence.'},
            
            # Languages & Humanities
            {'name': 'English for Business Communication', 'degree_type': 'Bachelor', 'faculty': 'Languages & Humanities', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 12,
             'description': 'Develop professional English communication skills for business.'},
            {'name': 'Teaching English as a Foreign Language', 'degree_type': 'Bachelor', 'faculty': 'Languages & Humanities', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 13,
             'description': 'Prepare for English teaching careers in international settings.'},
            {'name': 'English for Translation and Interpreting', 'degree_type': 'Bachelor', 'faculty': 'Languages & Humanities', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 14,
             'description': 'Master translation and interpreting skills for professional settings.'},
            
            # Law & Economics
            {'name': 'Law', 'degree_type': 'Bachelor', 'faculty': 'Law & Economics', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 15,
             'description': 'Study legal principles, business law, and regulatory frameworks.'},
            {'name': 'Business Economics', 'degree_type': 'Bachelor', 'faculty': 'Law & Economics', 
             'duration': '4 years', 'tuition_fee': 1200.00, 'order': 16,
             'description': 'Apply economic theory to business decision-making and strategy.'},
            
            # ========== ASSOCIATE DEGREES ($850) ==========
            # Finance & Accounting
            {'name': 'Finance and Banking', 'degree_type': 'Associate', 'faculty': 'Finance & Accounting', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 17,
             'description': 'Gain foundational knowledge in banking operations and finance.'},
            {'name': 'Accounting', 'degree_type': 'Associate', 'faculty': 'Finance & Accounting', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 18,
             'description': 'Learn basic accounting principles and bookkeeping skills.'},
            {'name': 'Insurance', 'degree_type': 'Associate', 'faculty': 'Finance & Accounting', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 19,
             'description': 'Understand insurance products, risk assessment, and sales.'},
            
            # Business & Management
            {'name': 'Logistics', 'degree_type': 'Associate', 'faculty': 'Business & Management', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 20,
             'description': 'Learn logistics operations, inventory management, and distribution.'},
            {'name': 'Export-Import Management', 'degree_type': 'Associate', 'faculty': 'Business & Management', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 21,
             'description': 'Master international trade procedures and documentation.'},
            {'name': 'Marketing', 'degree_type': 'Associate', 'faculty': 'Business & Management', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 22,
             'description': 'Learn fundamental marketing concepts and sales techniques.'},
            
            # Languages & Humanities
            {'name': 'English', 'degree_type': 'Associate', 'faculty': 'Languages & Humanities', 
             'duration': '2 years', 'tuition_fee': 850.00, 'order': 23,
             'description': 'Develop English language proficiency for business communication.'},
        ]
        
        # Default subject options
        common_options = ['A', 'B', 'C', 'D', 'E', 'F', 'Auto']
        
        count_created = 0
        count_updated = 0
        
        for program_data in programs_data:
            program_name = program_data['name']
            degree_type = program_data['degree_type']
            
            # Set default subject configuration
            subject1_label = 'Math / គណិតវិទ្យា'
            subject2_label = 'Civic / ពលរដ្ឋ'
            
            # Special cases for subject configuration
            tech_majors = ['Financial Technology', 'Business Information Technology', 
                          'Computer Science and Engineering', 'Data Science']
            english_majors = ['English for Business Communication', 'Teaching English as a Foreign Language',
                             'English for Translation and Interpreting', 'English']
            
            if program_name in tech_majors:
                subject2_label = 'Physics / រូបវិទ្យា'
            elif program_name in english_majors:
                subject1_label = 'English Language / ភាសាអង់គ្លេស'
                subject2_label = 'Literature / អក្សរសិល្ប៍'
            elif program_name == 'International Business':
                subject2_label = 'History / ប្រវត្តិ'
            
            # Add subject configuration to program data
            program_data.update({
                'subject1_label': subject1_label,
                'subject2_label': subject2_label,
                'subject1_options': common_options,
                'subject2_options': common_options,
                'is_active': True,
            })
            
            # Try to get existing program
            try:
                program = Program.objects.get(
                    name=program_name,
                    degree_type=degree_type
                )
                # Update existing program
                for key, value in program_data.items():
                    setattr(program, key, value)
                program.save()
                count_updated += 1
                self.stdout.write(f"↻ Updated: {program_name} ({degree_type}) - ${program_data['tuition_fee']}/year")
                
            except Program.DoesNotExist:
                # Create new program
                Program.objects.create(**program_data)
                count_created += 1
                self.stdout.write(f"✅ Created: {program_name} ({degree_type}) - ${program_data['tuition_fee']}/year")
        
        total_programs = Program.objects.count()
        
        self.stdout.write(self.style.SUCCESS(
            f"\n🎉 Successfully processed {len(programs_data)} programs!"
        ))
        self.stdout.write(f"   • Created: {count_created} new programs")
        self.stdout.write(f"   • Updated: {count_updated} existing programs")
        self.stdout.write(f"   • Total in database: {total_programs} programs")