
/*
 * ============================================================================
 * TODO APPLICATION - FRONTEND JAVASCRIPT
 * ============================================================================
 * 
 * This file contains all the JavaScript logic for our todo application.
 * It handles communication with the Flask backend API and manages the user
 * interface dynamically.
 * 
 * KEY CONCEPTS COVERED:
 * - Async/Await for handling asynchronous operations
 * - Fetch API for making HTTP requests
 * - DOM manipulation for updating the UI
 * - Event handling for user interactions
 * - Error handling and user feedback
 * 
 * ============================================================================
 */

// ===== Configuration =====

/*
 * API_BASE_URL: The base URL for our Flask backend API
 * 
 * This constant defines where our backend server is running. All API requests
 * will be made to endpoints under this URL. For example:
 * - GET http://localhost:5001/api/todos
 * - POST http://localhost:5001/api/todos
 * 
 * If you deploy your backend to a different server, you only need to change
 * this one constant instead of updating every API call throughout the code.
 */
const API_BASE_URL = 'http://localhost:5001/api';

// ===== State Management =====

/*
 * Application State Variables
 * 
 * These variables store the current state of our application:
 * 
 * - todos: An array that holds all todo objects fetched from the backend
 *   Each todo object has: { id, title, description, completed, created_at }
 * 
 * - currentFilter: Tracks which filter is active ('all', 'active', or 'completed')
 *   This determines which todos are displayed to the user
 * 
 * Why use state variables?
 * Instead of constantly querying the DOM or making API calls, we keep a local
 * copy of the data. This makes the app faster and easier to manage.
 */
let todos = [];
let currentFilter = 'all';

// ===== DOM Elements =====

/*
 * DOM Element References
 * 
 * We cache references to frequently used DOM elements for better performance.
 * Instead of searching the DOM every time we need an element (which is slow),
 * we find them once at the start and store the references.
 * 
 * getElementById() is faster than querySelector() for finding elements by ID.
 * querySelectorAll() returns a NodeList of all matching elements.
 */

// Form elements - for adding new todos
const todoForm = document.getElementById('todoForm');
const todoTitle = document.getElementById('todoTitle');
const todoDescription = document.getElementById('todoDescription');

// Container elements - for displaying todos and different states
const todosContainer = document.getElementById('todosContainer');
const emptyState = document.getElementById('emptyState');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');
const toast = document.getElementById('toast');

// Filter buttons - for switching between all/active/completed views
const filterButtons = document.querySelectorAll('.filter-btn');

// Statistics elements - for displaying todo counts
const totalTodosEl = document.getElementById('totalTodos');
const activeTodosEl = document.getElementById('activeTodos');
const completedTodosEl = document.getElementById('completedTodos');

// ===== Initialize App =====

/*
 * DOMContentLoaded Event
 * 
 * This event fires when the HTML document has been completely loaded and parsed,
 * but before all images and stylesheets have finished loading.
 * 
 * Why wait for DOMContentLoaded?
 * If we try to access DOM elements before the page is loaded, they won't exist
 * yet and our code will fail. This ensures everything is ready before we start.
 */
document.addEventListener('DOMContentLoaded', () => {
    // Load todos from the backend when the page first loads
    loadTodos();
    
    // Set up all event listeners for user interactions
    setupEventListeners();
});

// ===== Event Listeners =====

/*
 * setupEventListeners()
 * 
 * This function attaches event listeners to various UI elements.
 * Event listeners "listen" for user actions (clicks, form submissions, etc.)
 * and execute code in response.
 * 
 * Why separate this into its own function?
 * - Keeps initialization code organized
 * - Makes it easy to see all event listeners in one place
 * - Allows us to add/remove listeners as needed
 */
function setupEventListeners() {
    /*
     * Form Submission Handler
     * 
     * When the user submits the form (by clicking "Add Todo" or pressing Enter),
     * this event listener intercepts it and calls our handleAddTodo function.
     * 
     * The 'submit' event is better than listening for button clicks because:
     * - It works with Enter key submission
     * - It handles form validation automatically
     * - It's the semantic way to handle form submissions
     */
    todoForm.addEventListener('submit', handleAddTodo);

    /*
     * Filter Button Handlers
     * 
     * We loop through all filter buttons and attach a click listener to each.
     * When clicked, we:
     * 1. Update the currentFilter state
     * 2. Update the visual appearance (active class)
     * 3. Re-render the todos to show only the filtered items
     * 
     * forEach() is a modern way to loop through arrays/NodeLists
     * Arrow functions (=>) provide a concise syntax for simple functions
     */
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            // Get the filter type from the button's data-filter attribute
            currentFilter = btn.dataset.filter;
            
            // Remove 'active' class from all buttons
            filterButtons.forEach(b => b.classList.remove('active'));
            
            // Add 'active' class to the clicked button
            btn.classList.add('active');
            
            // Re-render todos with the new filter
            renderTodos();
        });
    });
}

// ===== API Functions =====

/*
 * ============================================================================
 * UNDERSTANDING ASYNC/AWAIT
 * ============================================================================
 * 
 * JavaScript is single-threaded, meaning it can only do one thing at a time.
 * However, operations like API calls take time (network latency), and we don't
 * want to freeze the entire application while waiting for a response.
 * 
 * ASYNC/AWAIT is a modern way to handle asynchronous operations:
 * 
 * - async: Marks a function as asynchronous, meaning it will return a Promise
 * - await: Pauses execution until a Promise resolves, but doesn't block other code
 * 
 * Why use async/await instead of callbacks or .then()?
 * - More readable code that looks synchronous
 * - Easier error handling with try/catch
 * - Avoids "callback hell" (deeply nested callbacks)
 * 
 * Example without async/await (callback hell):
 * fetch(url)
 *   .then(response => response.json())
 *   .then(data => {
 *     // do something
 *   })
 *   .catch(error => {
 *     // handle error
 *   });
 * 
 * Same code with async/await (much cleaner):
 * try {
 *   const response = await fetch(url);
 *   const data = await response.json();
 *   // do something
 * } catch (error) {
 *   // handle error
 * }
 * ============================================================================
 */

/**
 * loadTodos() - Fetch all todos from the backend API
 * 
 * This is an async function that:
 * 1. Shows a loading spinner
 * 2. Makes a GET request to the API
 * 3. Updates our local todos array with the response
 * 4. Renders the todos on the page
 * 5. Updates the statistics
 * 
 * ERROR HANDLING:
 * We use try/catch to handle any errors that might occur:
 * - Network errors (server is down, no internet)
 * - HTTP errors (404, 500, etc.)
 * - JSON parsing errors
 * 
 * If an error occurs, we catch it, log it for debugging, and show
 * a user-friendly error message.
 */
async function loadTodos() {
    try {
        // Show loading state to give user feedback
        showLoading();
        
        /*
         * FETCH API:
         * fetch() is a modern way to make HTTP requests in JavaScript.
         * It returns a Promise that resolves to a Response object.
         * 
         * By default, fetch() makes a GET request.
         * We await the response because network requests take time.
         */
        const response = await fetch(`${API_BASE_URL}/todos`);
        
        /*
         * HTTP STATUS CODES:
         * response.ok is true if the status code is 200-299 (success)
         * If the server returns an error (404, 500, etc.), we throw an error
         * to jump to the catch block.
         */
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        /*
         * PARSING JSON:
         * The response body is a stream of data. We need to parse it as JSON.
         * response.json() returns a Promise, so we await it.
         * This converts the JSON string into a JavaScript array of objects.
         */
        todos = await response.json();
        
        // Hide loading state now that we have the data
        hideLoading();
        
        // Display the todos on the page
        renderTodos();
        
        // Update the statistics (total, active, completed counts)
        updateStats();
        
    } catch (error) {
        /*
         * ERROR HANDLING:
         * If anything goes wrong in the try block, execution jumps here.
         * We log the error for developers and show a user-friendly message.
         * 
         * console.error() is better than console.log() for errors because:
         * - It's styled differently in the console (usually red)
         * - It includes a stack trace for debugging
         */
        console.error('Error loading todos:', error);
        hideLoading();
        showError('Failed to load todos. Please check if the backend server is running.');
    }
}

/**
 * createTodo() - Create a new todo via the API
 * 
 * This function demonstrates a POST request with a JSON body.
 * 
 * @param {string} title - The todo title (required)
 * @param {string} description - The todo description (optional)
 * @returns {Promise<Object>} The created todo object
 * 
 * POST REQUEST ANATOMY:
 * - method: 'POST' - tells the server we're creating new data
 * - headers: { 'Content-Type': 'application/json' } - tells the server we're sending JSON
 * - body: JSON.stringify({...}) - converts our JavaScript object to a JSON string
 * 
 * Why JSON.stringify()?
 * JavaScript objects can't be sent over the network directly. We need to
 * convert them to a string format (JSON) that can be transmitted.
 */
async function createTodo(title, description) {
    try {
        /*
         * MAKING A POST REQUEST:
         * Unlike GET requests, POST requests need additional configuration:
         * - method: Specifies the HTTP method
         * - headers: Metadata about the request
         * - body: The data we're sending to the server
         */
        const response = await fetch(`${API_BASE_URL}/todos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json', // Tell server we're sending JSON
            },
            body: JSON.stringify({ title, description }), // Convert object to JSON string
        });

        // Check if the request was successful
        if (!response.ok) {
            // Try to get error message from server
            const error = await response.json();
            throw new Error(error.error || 'Failed to create todo');
        }

        // Parse the response to get the newly created todo
        const newTodo = await response.json();
        
        /*
         * UPDATE LOCAL STATE:
         * Instead of fetching all todos again, we add the new todo to our
         * local array. This is more efficient and provides instant feedback.
         * 
         * unshift() adds an element to the beginning of an array.
         * We use this instead of push() so new todos appear at the top.
         */
        todos.unshift(newTodo);
        
        // Update the UI to show the new todo
        renderTodos();
        updateStats();
        
        // Show success message to the user
        showToast('Todo added successfully!', 'success');
        
        return newTodo;
        
    } catch (error) {
        /*
         * ERROR FEEDBACK:
         * We show the error message to the user via a toast notification.
         * This provides immediate feedback about what went wrong.
         */
        console.error('Error creating todo:', error);
        showToast(error.message, 'error');
        
        // Re-throw the error so the calling function knows it failed
        throw error;
    }
}

/**
 * updateTodo() - Update an existing todo via the API
 * 
 * This function demonstrates a PUT request for updating data.
 * 
 * @param {number} id - The ID of the todo to update
 * @param {Object} updates - An object containing the fields to update
 * @returns {Promise<Object>} The updated todo object
 * 
 * PUT vs PATCH:
 * - PUT: Replace the entire resource
 * - PATCH: Update specific fields
 * 
 * We use PUT here, but our backend is smart enough to only update
 * the fields we provide (partial update).
 */
async function updateTodo(id, updates) {
    try {
        /*
         * TEMPLATE LITERALS:
}

/**
 * Format date to relative time (e.g., "2 hours ago")
 */
function getRelativeTime(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diffInSeconds = Math.floor((now - date) / 1000);
    
    if (diffInSeconds < 60) return 'just now';
    if (diffInSeconds < 3600) return `${Math.floor(diffInSeconds / 60)} minutes ago`;
    if (diffInSeconds < 86400) return `${Math.floor(diffInSeconds / 3600)} hours ago`;
    if (diffInSeconds < 604800) return `${Math.floor(diffInSeconds / 86400)} days ago`;
    
    return date.toLocaleDateString();
}

// ===== Keyboard Shortcuts =====
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + K to focus on input
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        todoTitle.focus();
    }
});

// ===== Service Worker Registration (Optional) =====
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        // Uncomment to enable service worker for offline support
        // navigator.serviceWorker.register('/sw.js')
        //     .then(reg => console.log('Service Worker registered'))
        //     .catch(err => console.log('Service Worker registration failed'));
    });
}

// Made with Bob
