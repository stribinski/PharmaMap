from app import create_app

# Run the application on port 5656
app = create_app({"PORT": 5656})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5656)