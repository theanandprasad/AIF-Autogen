/**
 * Annex A Generator - Frontend JavaScript
 * Handles file upload, data extraction, and document generation
 */

// Global variable to store extracted data
let extractedData = null;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('Annex A Generator initialized');
    
    // Set today's date as default
    const dateInput = document.getElementById('date');
    if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.value = today;
    }
    
    // Add event listeners
    const uploadForm = document.getElementById('upload-form');
    if (uploadForm) {
        uploadForm.addEventListener('submit', handleUpload);
    }
    
    const detailsForm = document.getElementById('details-form');
    if (detailsForm) {
        detailsForm.addEventListener('submit', handleGenerate);
    }
});

/**
 * Handle Form A file upload and data extraction
 */
async function handleUpload(event) {
    event.preventDefault();
    console.log('Upload form submitted');
    
    const fileInput = document.getElementById('form-a-file');
    const uploadBtn = document.getElementById('upload-btn');
    const uploadSpinner = document.getElementById('upload-spinner');
    const uploadMessage = document.getElementById('upload-message');
    
    // Validate file selection
    if (!fileInput.files || fileInput.files.length === 0) {
        showMessage('upload-message', 'Please select a file to upload.', 'error');
        return;
    }
    
    const file = fileInput.files[0];
    
    // Validate file type
    if (!file.name.toLowerCase().endsWith('.docx')) {
        showMessage('upload-message', 'Invalid file type. Please upload a .docx file.', 'error');
        return;
    }
    
    // Validate file size (16MB)
    const maxSize = 16 * 1024 * 1024;
    if (file.size > maxSize) {
        showMessage('upload-message', 'File too large. Maximum size is 16MB.', 'error');
        return;
    }
    
    // Show loading state
    uploadBtn.disabled = true;
    uploadSpinner.classList.remove('d-none');
    clearMessage('upload-message');
    
    try {
        // Create FormData and append file
        const formData = new FormData();
        formData.append('form_a_file', file);
        
        // Send AJAX request
        console.log('Sending upload request...');
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        console.log('Upload response:', result);
        
        if (result.status === 'success') {
            // Store extracted data globally
            extractedData = result.data;
            
            // Display extracted data in preview section
            displayExtractedData(extractedData);
            
            // Show preview and details sections
            document.getElementById('preview-section').classList.remove('d-none');
            document.getElementById('details-section').classList.remove('d-none');
            
            // Pre-fill contact fields
            document.getElementById('contact-no').value = extractedData.phone_number || '';
            document.getElementById('email-id').value = extractedData.email || '';
            
            // Show success message
            showMessage('upload-message', 'Data extracted successfully! Please verify and complete the form below.', 'success');
            
            // Scroll to preview section
            document.getElementById('preview-section').scrollIntoView({ behavior: 'smooth' });
        } else {
            showMessage('upload-message', result.message || 'Failed to extract data from document.', 'error');
        }
    } catch (error) {
        console.error('Upload error:', error);
        showMessage('upload-message', 'Upload failed. Please check your connection and try again.', 'error');
    } finally {
        // Hide loading state
        uploadBtn.disabled = false;
        uploadSpinner.classList.add('d-none');
    }
}

/**
 * Display extracted data in the preview section
 */
function displayExtractedData(data) {
    console.log('Displaying extracted data:', data);
    
    document.getElementById('preview-trust-name').textContent = data.trust_name || 'Not found';
    document.getElementById('preview-trustee-company').textContent = data.trustee_company || 'Not found';
    document.getElementById('preview-trustee-address').textContent = data.trustee_address || 'Not found';
    document.getElementById('preview-contact-person').textContent = data.contact_person || 'Not found';
    document.getElementById('preview-phone').textContent = data.phone_number || 'Not found';
    document.getElementById('preview-email').textContent = data.email || 'Not found';
}

/**
 * Handle document generation
 */
async function handleGenerate(event) {
    event.preventDefault();
    console.log('Generate form submitted');
    
    const generateBtn = document.getElementById('generate-btn');
    const generateSpinner = document.getElementById('generate-spinner');
    const generateMessage = document.getElementById('generate-message');
    
    // Get form values
    const place = document.getElementById('place').value.trim();
    const date = document.getElementById('date').value;
    const signatoryName = document.getElementById('signatory-name').value.trim();
    const designation = document.getElementById('designation').value.trim();
    const contactNo = document.getElementById('contact-no').value.trim();
    const emailId = document.getElementById('email-id').value.trim();
    
    // Validate required fields
    if (!place || !date || !signatoryName || !designation) {
        showMessage('generate-message', 'Please fill in all required fields.', 'error');
        return;
    }
    
    if (!contactNo || !emailId) {
        showMessage('generate-message', 'Contact number and email are required.', 'error');
        return;
    }
    
    // Validate email format
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(emailId)) {
        showMessage('generate-message', 'Please enter a valid email address.', 'error');
        return;
    }
    
    // Format date to DD-MM-YYYY
    const dateObj = new Date(date);
    const formattedDate = `${String(dateObj.getDate()).padStart(2, '0')}-${String(dateObj.getMonth() + 1).padStart(2, '0')}-${dateObj.getFullYear()}`;
    
    // Prepare data for generation
    const generationData = {
        trust_name: extractedData.trust_name || 'N/A',
        place: place,
        date: formattedDate,
        signatory_name: signatoryName,
        designation: designation,
        contact_no: contactNo,
        email_id: emailId
    };
    
    console.log('Generation data:', generationData);
    
    // Show loading state
    generateBtn.disabled = true;
    generateSpinner.classList.remove('d-none');
    clearMessage('generate-message');
    
    try {
        // Send AJAX request
        console.log('Sending generate request...');
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(generationData)
        });
        
        const result = await response.json();
        console.log('Generate response:', result);
        
        if (result.status === 'success') {
            // Set download link
            const downloadLink = document.getElementById('download-link');
            downloadLink.href = result.download_url;
            downloadLink.download = result.filename;
            
            // Show download section
            document.getElementById('download-section').classList.remove('d-none');
            
            // Hide details section
            document.getElementById('details-section').classList.add('d-none');
            
            // Scroll to download section
            document.getElementById('download-section').scrollIntoView({ behavior: 'smooth' });
        } else {
            showMessage('generate-message', result.message || 'Failed to generate document.', 'error');
        }
    } catch (error) {
        console.error('Generate error:', error);
        showMessage('generate-message', 'Generation failed. Please check your connection and try again.', 'error');
    } finally {
        // Hide loading state
        generateBtn.disabled = false;
        generateSpinner.classList.add('d-none');
    }
}

/**
 * Display a message to the user
 */
function showMessage(elementId, message, type) {
    const element = document.getElementById(elementId);
    if (!element) return;
    
    // Clear previous message
    element.innerHTML = '';
    
    // Create alert div
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type === 'success' ? 'success' : 'danger'} alert-dismissible fade show`;
    alertDiv.role = 'alert';
    
    // Add icon
    const icon = type === 'success' ? 'fa-check-circle' : 'fa-exclamation-circle';
    alertDiv.innerHTML = `
        <i class="fas ${icon}"></i> ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;
    
    element.appendChild(alertDiv);
}

/**
 * Clear message from an element
 */
function clearMessage(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.innerHTML = '';
    }
}

