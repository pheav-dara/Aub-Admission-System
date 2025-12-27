let currentStep = 1;
const totalSteps = 5;

// Define subject configurations for each major
const commonOptions = [
    { value: 'A', text: 'A' },
    { value: 'B', text: 'B' },
    { value: 'C', text: 'C' },
    { value: 'D', text: 'D' },
    { value: 'E', text: 'E' },
    { value: 'F', text: 'F' },
    { value: 'Auto', text: 'Auto' }
];

// Subject templates
const subjectTemplates = {
    mathCivic: {
        subject1: { label: 'Math / គណិតវិទ្យា', options: commonOptions },
        subject2: { label: 'Civic / ពលរដ្ឋ', options: commonOptions }
    },
    mathPhysics: {
        subject1: { label: 'Math / គណិតវិទ្យា', options: commonOptions },
        subject2: { label: 'Physics / រូបវិទ្យា', options: commonOptions }
    },
    englishLiterature: {
        subject1: { label: 'English Language / ភាសាអង់គ្លេស', options: commonOptions },
        subject2: { label: 'Literature / អក្សរសិល្ប៍', options: commonOptions }
    },
    mathHistory: {
        subject1: { label: 'Math / គណិត', options: commonOptions },
        subject2: { label: 'History / ប្រវត្តិ', options: commonOptions }
    }
};

// Major subjects mapping - updated with ALL majors from your list
const majorSubjects = {
    // Business majors with Math + Civic
    'Finance and Banking': subjectTemplates.mathCivic,
    'Risk Management and Insurance': subjectTemplates.mathCivic,
    'Accounting': subjectTemplates.mathCivic,
    'Law': subjectTemplates.mathCivic,
    'Business Economics': subjectTemplates.mathCivic,
    'Business and Enterprise Management': subjectTemplates.mathCivic,

    // Tech-related majors with Math + Physics
    'Financial Technology': subjectTemplates.mathPhysics,
    'Business Information Technology': subjectTemplates.mathPhysics,
    'Data Science': subjectTemplates.mathPhysics,
    'Computer Science and Engineering': subjectTemplates.mathPhysics, // Added

    // English-related majors
    'English for Translation and Interpreting': subjectTemplates.englishLiterature,
    'English for Business Communication': subjectTemplates.englishLiterature,
    'Teaching English as a Foreign Language': subjectTemplates.englishLiterature,

    // Special cases
    'International Business': subjectTemplates.mathHistory,

    // NEW: Add missing majors - you need to decide what subjects they should have
    'Supply Chain Management and Logistics': subjectTemplates.mathCivic, // Assuming same as business majors
    'Marketing': subjectTemplates.mathCivic, // Assuming same as business majors
};

// Degree Selection 
const degreeMajors = {
    Bachelor: [
        "Finance and Banking",
        "Risk Management and Insurance",
        "International Business",
        "Supply Chain Management and Logistics",
        "Financial Technology",
        "Business Information Technology",
        "Accounting",
        "English for Business Communication",
        "Teaching English as a Foreign Language",
        "English for Translation and Interpreting",
        "Computer Science and Engineering",
        "Marketing",
        "Law",
        "Business Economics",
        "Business and Enterprise Management",
        "Data Science"
    ],
    Associate: [
        "Finance and Banking",
        "Logistics",
        "Export-Import Management",
        "Insurance",
        "English",
        "Accounting",
        "Marketing"
    ]
};

// Function to populate major dropdown based on selected degree
function updateMajorOptions() {
    const degreeSelect = document.getElementById('degreeSelect');
    const majorSelect = document.getElementById('majorSelect');

    // Get the selected degree
    const selectedDegree = degreeSelect.value;

    // Clear current options except the first one
    majorSelect.innerHTML = '<option selected disabled value="">(Select Major)</option>';

    // Disable major dropdown if no degree is selected
    if (!selectedDegree) {
        majorSelect.disabled = true;
        return;
    }

    // Enable major dropdown
    majorSelect.disabled = false;

    // Get majors for the selected degree
    const majors = degreeMajors[selectedDegree];

    // Add the appropriate majors to the dropdown
    if (majors) {
        majors.forEach(major => {
            const option = document.createElement('option');
            option.value = major;
            option.textContent = major;
            majorSelect.appendChild(option);
        });
    }
}

// Function to update subject options based on selected major
function updateSubjectOptions() {
    const majorSelect = document.getElementById('majorSelect');
    const subject1Select = document.getElementById('subject1Select');
    const subject2Select = document.getElementById('subject2Select');
    const subject1Label = document.getElementById('subject1Label');
    const subject2Label = document.getElementById('subject2Label');

    // Get the selected major
    const selectedMajor = majorSelect.value;

    // Clear current subject options
    subject1Select.innerHTML = '<option value="">Please select a major first</option>';
    subject2Select.innerHTML = '<option value="">Please select a major first</option>';

    // Disable subject dropdowns if no major is selected
    if (!selectedMajor) {
        subject1Select.disabled = true;
        subject2Select.disabled = true;
        subject1Label.textContent = 'Subject 1';
        subject2Label.textContent = 'Subject 2';
        return;
    }

    // Get subject template for the selected major
    const template = majorSubjects[selectedMajor];

    if (template) {
        // Enable subject dropdowns
        subject1Select.disabled = false;
        subject2Select.disabled = false;

        // Update labels
        subject1Label.textContent = template.subject1.label;
        subject2Label.textContent = template.subject2.label;

        // Populate Subject 1
        subject1Select.innerHTML = '<option selected disabled value="">Select...</option>';
        template.subject1.options.forEach(option => {
            const optElement = document.createElement('option');
            optElement.value = option.value;
            optElement.textContent = option.text;
            subject1Select.appendChild(optElement);
        });

        // Populate Subject 2
        subject2Select.innerHTML = '<option selected disabled value="">Select...</option>';
        template.subject2.options.forEach(option => {
            const optElement = document.createElement('option');
            optElement.value = option.value;
            optElement.textContent = option.text;
            subject2Select.appendChild(optElement);
        });
    } else {
        // Handle majors not defined in majorSubjects
        subject1Select.innerHTML = '<option value="">Subject not configured</option>';
        subject2Select.innerHTML = '<option value="">Subject not configured</option>';
        subject1Select.disabled = true;
        subject2Select.disabled = true;
        subject1Label.textContent = 'Subject 1 (Not Configured)';
        subject2Label.textContent = 'Subject 2 (Not Configured)';
        console.warn(`Subject configuration not found for major: ${selectedMajor}`);
    }
}

// Initialize the form when DOM is loaded
document.addEventListener('DOMContentLoaded', function () {
    const degreeSelect = document.getElementById('degreeSelect');
    const majorSelect = document.getElementById('majorSelect');

    // Set initial state
    majorSelect.disabled = true;

    // Add event listener for degree selection
    degreeSelect.addEventListener('change', function () {
        updateMajorOptions();

        // Clear and disable subject dropdowns when degree changes
        const subject1Select = document.getElementById('subject1Select');
        const subject2Select = document.getElementById('subject2Select');
        const subject1Label = document.getElementById('subject1Label');
        const subject2Label = document.getElementById('subject2Label');

        subject1Select.innerHTML = '<option value="">Please select a major first</option>';
        subject2Select.innerHTML = '<option value="">Please select a major first</option>';
        subject1Select.disabled = true;
        subject2Select.disabled = true;
        subject1Label.textContent = 'Subject 1';
        subject2Label.textContent = 'Subject 2';

        // Clear major selection
        majorSelect.value = '';
    });

    // Add event listener for major selection
    majorSelect.addEventListener('change', updateSubjectOptions);

    // Update majorSubjects to include all majors from both degree levels
    // Add missing majors for Associate degree
    const associateMajorSubjects = {
        'Logistics': subjectTemplates.mathCivic,
        'Export-Import Management': subjectTemplates.mathCivic,
        'Insurance': subjectTemplates.mathCivic,
        'English': subjectTemplates.englishLiterature
    };

    // Merge the additional majors into majorSubjects
    Object.assign(majorSubjects, associateMajorSubjects);
});

// Optional: Add validation function to check if form is properly filled
function validateStep1() {
    const degreeSelect = document.getElementById('degreeSelect');
    const majorSelect = document.getElementById('majorSelect');
    const subject1Select = document.getElementById('subject1Select');
    const subject2Select = document.getElementById('subject2Select');

    if (!degreeSelect.value) {
        alert('Please select a degree level');
        return false;
    }

    if (!majorSelect.value) {
        alert('Please select a major');
        return false;
    }

    // Only validate subjects if they are enabled
    if (!subject1Select.disabled && !subject1Select.value) {
        alert('Please select Subject 1');
        return false;
    }

    if (!subject2Select.disabled && !subject2Select.value) {
        alert('Please select Subject 2');
        return false;
    }

    return true;
}

// Optional: Pre-select functionality for testing
function testFormSelection(degree, major) {
    const degreeSelect = document.getElementById('degreeSelect');
    const majorSelect = document.getElementById('majorSelect');

    // Select degree
    degreeSelect.value = degree;
    degreeSelect.dispatchEvent(new Event('change'));

    // Wait for majors to load, then select major
    setTimeout(() => {
        if (major) {
            majorSelect.value = major;
            majorSelect.dispatchEvent(new Event('change'));
        }
    }, 100);
}


// Form validation for current step
function validateCurrentStep() {
    const currentStepEl = document.getElementById('step' + currentStep);
    const requiredFields = currentStepEl.querySelectorAll('[required]');
    let isValid = true;

    for (let field of requiredFields) {
        if (!field.value.trim()) {
            isValid = false;
            field.classList.add('is-invalid');
        } else {
            field.classList.remove('is-invalid');
        }
    }

    if (!isValid) {
        // alert('Please fill all required fields before proceeding.');
        // Scroll to first invalid field
        const firstInvalid = currentStepEl.querySelector('.is-invalid');
        if (firstInvalid) {
            firstInvalid.focus();
            firstInvalid.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
        return false;
    }
    return true;
}

function changeStep(direction) {
    // Validate current step before proceeding forward
    if (direction === 1 && !validateCurrentStep()) return;

    // Hide current
    document.getElementById('step' + currentStep).classList.remove('active');

    // Change Index
    currentStep += direction;

    // Show new
    document.getElementById('step' + currentStep).classList.add('active');

    // Update UI
    updateStepper();
    updateButtons();
}

function updateStepper() {
    for (let i = 1; i <= totalSteps; i++) {
        const stepItem = document.getElementById('stepIndicator' + i);
        const stepCircle = stepItem.querySelector('.step-circle');

        // Reset classes
        stepItem.classList.remove('active', 'completed');
        stepCircle.innerHTML = i; // Reset number

        if (i < currentStep) {
            stepItem.classList.add('completed');
            stepCircle.innerHTML = '<i class="fas fa-check"></i>';
        } else if (i === currentStep) {
            stepItem.classList.add('active');
        }
    }

    // --- CUSTOM PROGRESS BAR LOGIC ---
    const progressMap = {
        1: 0,    // Step 1: 0%
        2: 25,   // Step 2: 25%
        3: 45,   // Step 3: 45%
        4: 65,   // Step 4: 65%
        5: 88    // Step 5: 90%
    };

    // Get the percentage for the current step
    const percent = progressMap[currentStep];
    document.getElementById('progressLine').style.width = percent + '%';
}

function updateButtons() {
    // Prev Button
    document.getElementById('prevBtn').disabled = (currentStep === 1);

    // Next/Submit Button Toggle
    if (currentStep === totalSteps) {
        document.getElementById('nextBtn').classList.add('d-none');
        document.getElementById('submitBtn').classList.remove('d-none');
    } else {
        document.getElementById('nextBtn').classList.remove('d-none');
        document.getElementById('submitBtn').classList.add('d-none');
    }
}

// Function to update subjects based on selected major
function updateSubjects() {
    const majorSelect = document.getElementById('majorSelect');
    const selectedMajor = majorSelect.value;
    const subject1Label = document.getElementById('subject1Label');
    const subject2Label = document.getElementById('subject2Label');
    const subject1Select = document.getElementById('subject1Select');
    const subject2Select = document.getElementById('subject2Select');

    if (selectedMajor && majorSubjects[selectedMajor]) {
        // Update labels
        subject1Label.textContent = majorSubjects[selectedMajor].subject1.label;
        subject2Label.textContent = majorSubjects[selectedMajor].subject2.label;

        // Update Subject 1 options
        subject1Select.innerHTML = '<option value="" disabled selected>Select Grade...</option>';
        majorSubjects[selectedMajor].subject1.options.forEach(option => {
            const optionElement = document.createElement('option');
            optionElement.value = option.value;
            optionElement.textContent = option.text;
            subject1Select.appendChild(optionElement);
        });

        // Update Subject 2 options
        subject2Select.innerHTML = '<option value="" disabled selected>Select Grade...</option>';
        majorSubjects[selectedMajor].subject2.options.forEach(option => {
            const optionElement = document.createElement('option');
            optionElement.value = option.value;
            optionElement.textContent = option.text;
            subject2Select.appendChild(optionElement);
        });
    } else {
        // Reset to default if no major selected
        subject1Label.textContent = 'Subject 1';
        subject2Label.textContent = 'Subject 2';
        subject1Select.innerHTML = '<option value="">Please select a major first</option>';
        subject2Select.innerHTML = '<option value="">Please select a major first</option>';
    }
}

// 2. SCHOLARSHIP LOGIC (The Core Feature)
function checkScholarship() {
    const grade = document.getElementById("gradeSelect").value;
    const alertBox = document.getElementById("gradeAlert");
    const scholarshipSection = document.getElementById("scholarshipSection");
    const essayInput = document.getElementById("scholarshipEssay");

    // Eligible grades
    const isEligible = grade === "A" || grade === "B";

    if (isEligible) {
        // Show alert
        alertBox.classList.remove("d-none");
        document.getElementById("displayGrade").innerText = grade;

        // Show scholarship section
        scholarshipSection.classList.remove("d-none");

        // Make essay required
        if (essayInput) {
            essayInput.setAttribute("required", "required");
        }

        // Auto close alert after 3 seconds
        setTimeout(() => {
            alertBox.classList.add("d-none");
        }, 3000);

    } else {
        // Hide alert & scholarship section
        alertBox.classList.add("d-none");
        scholarshipSection.classList.add("d-none");

        // Remove essay requirement
        if (essayInput) {
            essayInput.removeAttribute("required");
        }
    }
}


// Hide Alert 
function hideGradeAlert() {
    const alertBox = document.getElementById('gradeAlert');
    alertBox.classList.add('d-none');
}

// Initialize on load
document.addEventListener('DOMContentLoaded', function () {
    updateStepper();
    updateButtons();

    // Add event listener to major select
    const majorSelect = document.getElementById('majorSelect');
    majorSelect.addEventListener('change', updateSubjects);

    // Initial update of subjects
    updateSubjects();
});