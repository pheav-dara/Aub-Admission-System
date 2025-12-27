let paymentCompleted = false;


// Initialize payment system
document.addEventListener('DOMContentLoaded', function() {
    initializePaymentSystem();
    updateNavigation();
});

function initializePaymentSystem() {
    // Set up payment method selection
    document.querySelectorAll('.payment-method-card').forEach(card => {
        card.addEventListener('click', function() {
            selectPaymentMethod(this.getAttribute('data-method'));
        });
    });
    
    // Initialize with card payment selected
    selectPaymentMethod('card');
    
    // Generate bank reference
    generateBankReference();
    
    // Modify the form submission to handle payment
    const form = document.getElementById('enrollmentForm');
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            handleFormSubmission();
        });
    }
}

function selectPaymentMethod(method) {
    // Update UI
    document.querySelectorAll('.payment-method-card').forEach(card => {
        card.classList.remove('selected');
    });
    
    document.querySelector(`.payment-method-card[data-method="${method}"]`).classList.add('selected');
    
    // Show/hide appropriate forms
    document.getElementById('cardPaymentForm').style.display = method === 'card' ? 'block' : 'none';
    document.getElementById('bankTransferForm').style.display = method === 'bank' ? 'block' : 'none';
    document.getElementById('paymentMethod').value = method;
}

function generateBankReference() {
    const ref = 'AUB-APP-' + new Date().getFullYear() + '-' + 
                Math.floor(1000 + Math.random() * 9000);
    document.getElementById('bankReference').textContent = ref;
}

// Simplified payment validation
function validatePayment() {
    const method = document.getElementById('paymentMethod').value;
    
    if (method === 'card') {
        const cardNumber = document.getElementById('cardNumber').value.replace(/\s/g, '');
        const cardName = document.getElementById('cardName').value.trim();
        const cardExpiry = document.getElementById('cardExpiry').value;
        const cardCvv = document.getElementById('cardCvv').value;
        
        if (!cardNumber || cardNumber.length < 16) {
            alert('Please enter a valid card number');
            return false;
        }
        
        if (!cardName) {
            alert('Please enter the name on card');
            return false;
        }
        
        return true;
    } else if (method === 'bank') {
        if (!document.getElementById('bankTransferConfirm').checked) {
            alert('Please confirm you will complete the bank transfer');
            return false;
        }
        return true;
    }
    
    return false;
}

// Process payment (simulated)
function processPayment() {
    if (!validatePayment()) return;
    
    // Show processing state
    document.getElementById('payBtn').disabled = true;
    document.getElementById('payBtn').innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processing...';
    
    // Simulate API call
    setTimeout(() => {
        // Generate IDs
        const transactionId = 'TXN-' + new Date().getFullYear() + '-' + 
            Math.floor(100000 + Math.random() * 900000);
        const applicationId = 'AUB-' + new Date().getFullYear() + '-' + 
            Math.floor(100000 + Math.random() * 900000);
        
        // Update display
        document.getElementById('transactionIdDisplay').textContent = transactionId;
        document.getElementById('applicationIdDisplay').textContent = applicationId;
        
        // Store in hidden fields
        document.getElementById('transactionId').value = transactionId;
        document.getElementById('paymentStatus').value = 'completed';
        
        // Show success
        document.getElementById('paymentSuccess').style.display = 'block';
        
        // Update buttons
        document.getElementById('payBtn').classList.add('d-none');
        document.getElementById('submitBtn').classList.remove('d-none');
        document.getElementById('prevBtn').classList.add('d-none');
        
        // Store for tracking
        localStorage.setItem('lastApplicationId', applicationId);
        localStorage.setItem('lastTransactionId', transactionId);
        
        paymentCompleted = true;
        
    }, 2000);
}

// Handle form submission
function handleFormSubmission() {
    // Check if payment is completed
    if (!paymentCompleted && document.getElementById('paymentStatus').value !== 'completed') {
        alert('Please complete the payment before submitting your application');
        showStep(6); // Go to payment step
        return;
    }
    
    // Validate all steps
    if (!validateAllSteps()) {
        alert('Please complete all required fields');
        return;
    }
    
    // Collect form data
    const formData = new FormData(document.getElementById('enrollmentForm'));
    
    // Simulate submission
    console.log('Form submitted with data:', Object.fromEntries(formData));
    
    // Show success message
    alert('Application submitted successfully! Your Application ID: ' + 
          localStorage.getItem('lastApplicationId'));
    
    // Redirect or reset form
    // window.location.href = 'track-application.html';
}

// Step navigation - integrate with your existing navigation
function changeStep(direction) {
    const newStep = currentStep + direction;
    
    if (newStep < 1 || newStep > totalSteps) return;
    
    // Validate current step before proceeding
    if (direction === 1 && !validateStep(currentStep)) {
        return;
    }
    
    currentStep = newStep;
    showStep(currentStep);
    updateNavigation();
}

function showStep(stepNumber) {
    // Hide all steps
    document.querySelectorAll('.form-step').forEach(step => {
        step.classList.remove('active');
    });
    
    // Show current step
    document.getElementById('step' + stepNumber).classList.add('active');
    
    // Update stepper indicators
    document.querySelectorAll('.stepper-item').forEach((item, index) => {
        if (index + 1 <= stepNumber) {
            item.classList.add('active');
        } else {
            item.classList.remove('active');
        }
    });
}

function updateNavigation() {
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const submitBtn = document.getElementById('submitBtn');
    const payBtn = document.getElementById('payBtn');
    
    // Show/hide buttons based on step
    prevBtn.disabled = currentStep === 1;
    
    if (currentStep < 5) {
        nextBtn.classList.remove('d-none');
        submitBtn.classList.add('d-none');
        payBtn.classList.add('d-none');
    } else if (currentStep === 5) {
        nextBtn.classList.remove('d-none');
        submitBtn.classList.add('d-none');
        payBtn.classList.add('d-none');
    } else if (currentStep === 6) {
        nextBtn.classList.add('d-none');
        submitBtn.classList.add('d-none');
        payBtn.classList.remove('d-none');
        
        // If payment already completed, show submit button
        if (paymentCompleted) {
            payBtn.classList.add('d-none');
            submitBtn.classList.remove('d-none');
        }
    }
}

// Simple validation functions
function validateStep(stepNumber) {
    const stepElement = document.getElementById('step' + stepNumber);
    const requiredInputs = stepElement.querySelectorAll('[required]');
    
    for (let input of requiredInputs) {
        if (!input.value && input.type !== 'file') {
            alert('Please fill all required fields in this step');
            input.focus();
            return false;
        }
    }
    
    return true;
}

function validateAllSteps() {
    for (let i = 1; i <= totalSteps; i++) {
        if (!validateStep(i)) {
            showStep(i);
            return false;
        }
    }
    return true;
}

// Initialize
initializePaymentSystem();

// Expose functions to global scope
window.processPayment = processPayment;
window.changeStep = changeStep;