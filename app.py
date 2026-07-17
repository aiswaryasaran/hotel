from flask import Flask, render_template

app = Flask(__name__)

# Sample Data: Hotel Name, Food Times, and Price List
menu_data = {
    "hotel_name": "Grand A2B Family Restaurant",
    "food_items": [
        {"name": "Idly", "price": "$1.50"},
        {"name": "Dosa", "price": "$2.50"},
        {"name": "Poori", "price": "$2.00"},
        {"name": "Pongal", "price": "$3.00"}
    ]
}

@app.route('/')
def home():
    return render_template('index.html', menu=menu_data)

if __name__ == '__main__':
    app.run(debug=True, host=0.0.0.0)
