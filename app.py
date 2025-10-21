from flask import Flask, jsonify
from flask_cors import CORS
from routes.patients import patients_bp

app = Flask(__name__)
CORS(app)

# Home route
@app.route('/')
def home():
    return jsonify({'message': 'Hospital Management Backend is running'})

# Register Blueprints
app.register_blueprint(patients_bp)

if __name__ == '__main__':
    app.run(debug=True)
