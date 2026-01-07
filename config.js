// Configuration for API endpoints
const CONFIG = {
    // Change this to your PythonAnywhere URL when deploying
    API_BASE_URL: window.location.hostname === 'localhost' 
        ? 'http://localhost:5000' 
        : 'https://yourusername.pythonanywhere.com'  // Replace 'yourusername' with your PythonAnywhere username
};

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = CONFIG;
}