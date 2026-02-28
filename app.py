from flask import Flask, jsonify, request
import repository

#Creer l'application 
app = Flask(__name__)

#Definir les routes 
@app.route('/')
def home():
    return "C'est cool REST !"
    
    

@app.route('/students', methods=['GET'])
def get_students():
    students = repository.get_all_students()
    return jsonify(students), 200

@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):

    student = repository.get_student_by_id(student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404 

    return jsonify(student), 200

#Lancer le serveur 
#Force Flask a ecouter sur toutes les interfaces (Ipv4 +Ipv6) :
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)

