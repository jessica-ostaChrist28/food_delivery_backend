# Food Delivery Backend

A Flask-based backend application for managing food delivery operations, including customer management and order placement.

## Features

- **Customer Management**: Add, view, update, and delete customers
- **Order Management**: Place and manage food delivery orders
- **Database Integration**: SQLite database for persistent data storage
- **Responsive Web Interface**: HTML/CSS frontend for easy interaction
- **RESTful API**: Backend API for order and customer operations

## Project Structure

```
food_delivery_backend/
├── app.py              # Main Flask application
├── db.py               # Database configuration and models
├── Readme.md           # Project documentation
├── static/
│   └── style.css       # CSS styling
└── templates/
    ├── index.html      # Home page
    ├── add_customer.html      # Add customer page
    ├── show_customer.html     # View customer details
    ├── delete_customer.html   # Delete customer confirmation
    └── place_order.html       # Order placement page
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/jessica-ostaChrist28/food_delivery_backend.git
cd food_delivery_backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install flask
```

4. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

### Available Routes

- **Home Page**: `GET /` - View the main dashboard
- **Add Customer**: `GET/POST /add_customer` - Add a new customer
- **View Customer**: `GET /show_customer/<id>` - View specific customer details
- **Delete Customer**: `GET/POST /delete_customer/<id>` - Delete a customer
- **Place Order**: `GET/POST /place_order` - Place a new food delivery order

## Database

The application uses SQLite for data storage. The database files are created automatically when you run the application for the first time.

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: HTML5, CSS3
- **Server**: Flask development server

## License

This project is open source and available under the MIT License.

## Author

**Jessica John Osta**
- Email: jessica.john@btech.christuniversity.in

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
