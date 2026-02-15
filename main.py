# E-Commerce Application

This is a complete e-commerce application that includes:

1. **User Registration**
2. **Login**
3. **Product Management**
4. **Shopping Cart**
5. **Checkout**
6. **Order Management**
7. **Customer Support**
8. **Data Backup Functionality**

## Requirements
- Python 3.x
- Flask (for web framework)
- SQLAlchemy (for database)
- Flask-Login (for user session management)

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/basanagouda058-lgtm/python.git
   cd python
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Directory Structure
```
.
├── app.py               # Main application file
├── models.py            # Database models
├── routes.py            # Application routes
├── static               # Static files
├── templates            # HTML templates
└── requirements.txt     # Python dependencies
```

## Features
### User Registration
- Users can register by providing their details.

### Login
- Users can log in using their credentials.

### Product Management
- Admin users can add, update, and delete product listings.

### Shopping Cart
- Users can add products to their shopping cart and view cart contents.

### Checkout
- Users can proceed to checkout and make orders.

### Order Management
- Users can view their order history.
- Admin can manage orders.

### Customer Support
- Users can contact support for assistance.

### Backup Functionality
- The application includes functionality to back up data periodically or on-demand.

## Usage
Run the application:
```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your web browser to use the application.