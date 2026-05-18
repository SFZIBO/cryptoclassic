from flask import Flask, render_template, request, jsonify, session
from algorithms.caesar import CaesarCipher
from algorithms.vigenere import VigenereCipher
from algorithms.affine import AffineCipher
from algorithms.hill import HillCipher
from algorithms.playfair import PlayfairCipher
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'crypto_classical_secret_key_2024'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/caesar')
def caesar():
    return render_template('caesar.html')

@app.route('/vigenere')
def vigenere():
    return render_template('vigenere.html')

@app.route('/affine')
def affine():
    return render_template('affine.html')

@app.route('/hill')
def hill():
    return render_template('hill.html')

@app.route('/playfair')
def playfair():
    return render_template('playfair.html')

@app.route('/api/caesar', methods=['POST'])
def api_caesar():
    data = request.get_json()
    text = data.get('text', '')
    key = data.get('key', 3)
    mode = data.get('mode', 'encrypt')
    try:
        key = int(key)
        if not 1 <= key <= 25:
            return jsonify({'error': 'Key harus antara 1-25'}), 400
        cipher = CaesarCipher()
        if mode == 'encrypt':
            result, steps = cipher.encrypt(text, key)
        else:
            result, steps = cipher.decrypt(text, key)
        history_entry = {
            'algorithm': 'Caesar Cipher',
            'mode': mode,
            'input': text,
            'key': f'Shift = {key}',
            'output': result,
            'time': datetime.now().strftime('%H:%M:%S')
        }
        add_to_history(history_entry)
        return jsonify({'result': result, 'steps': steps, 'history': get_history()})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/vigenere', methods=['POST'])
def api_vigenere():
    data = request.get_json()
    text = data.get('text', '')
    key = data.get('key', '')
    mode = data.get('mode', 'encrypt')
    try:
        if not key.isalpha():
            return jsonify({'error': 'Key hanya boleh berisi huruf alphabet'}), 400
        cipher = VigenereCipher()
        if mode == 'encrypt':
            result, steps = cipher.encrypt(text, key)
        else:
            result, steps = cipher.decrypt(text, key)
        history_entry = {
            'algorithm': 'Vigenère Cipher',
            'mode': mode,
            'input': text,
            'key': f'Key = {key.upper()}',
            'output': result,
            'time': datetime.now().strftime('%H:%M:%S')
        }
        add_to_history(history_entry)
        return jsonify({'result': result, 'steps': steps, 'history': get_history()})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/affine', methods=['POST'])
def api_affine():
    data = request.get_json()
    text = data.get('text', '')
    a = data.get('a', 1)
    b = data.get('b', 0)
    mode = data.get('mode', 'encrypt')
    try:
        a, b = int(a), int(b)
        cipher = AffineCipher()
        valid, msg = cipher.validate_key(a)
        if not valid:
            return jsonify({'error': msg}), 400
        if mode == 'encrypt':
            result, steps = cipher.encrypt(text, a, b)
        else:
            result, steps = cipher.decrypt(text, a, b)
        history_entry = {
            'algorithm': 'Affine Cipher',
            'mode': mode,
            'input': text,
            'key': f'a={a}, b={b}',
            'output': result,
            'time': datetime.now().strftime('%H:%M:%S')
        }
        add_to_history(history_entry)
        return jsonify({'result': result, 'steps': steps, 'history': get_history()})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/hill', methods=['POST'])
def api_hill():
    data = request.get_json()
    text = data.get('text', '')
    matrix = data.get('matrix', [[1,0],[0,1]])
    mode = data.get('mode', 'encrypt')
    try:
        cipher = HillCipher()
        valid, msg = cipher.validate_matrix(matrix)
        if not valid:
            return jsonify({'error': msg}), 400
        if mode == 'encrypt':
            result, steps = cipher.encrypt(text, matrix)
        else:
            result, steps = cipher.decrypt(text, matrix)
        history_entry = {
            'algorithm': 'Hill Cipher',
            'mode': mode,
            'input': text,
            'key': f'Matrix {len(matrix)}x{len(matrix)}',
            'output': result,
            'time': datetime.now().strftime('%H:%M:%S')
        }
        add_to_history(history_entry)
        return jsonify({'result': result, 'steps': steps, 'history': get_history()})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/playfair', methods=['POST'])
def api_playfair():
    data = request.get_json()
    text = data.get('text', '')
    key = data.get('key', '')
    mode = data.get('mode', 'encrypt')
    try:
        if not key.replace(' ', '').isalpha():
            return jsonify({'error': 'Key hanya boleh berisi huruf alphabet'}), 400
        cipher = PlayfairCipher()
        if mode == 'encrypt':
            result, steps = cipher.encrypt(text, key)
        else:
            result, steps = cipher.decrypt(text, key)
        history_entry = {
            'algorithm': 'Playfair Cipher',
            'mode': mode,
            'input': text,
            'key': f'Key = {key.upper()}',
            'output': result,
            'time': datetime.now().strftime('%H:%M:%S')
        }
        add_to_history(history_entry)
        return jsonify({'result': result, 'steps': steps, 'history': get_history()})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

def add_to_history(entry):
    if 'history' not in session:
        session['history'] = []
    history = session['history']
    history.insert(0, entry)
    if len(history) > 20:
        history = history[:20]
    session['history'] = history
    session.modified = True

def get_history():
    return session.get('history', [])

@app.route('/api/history', methods=['GET'])
def api_history():
    return jsonify(get_history())

@app.route('/api/history/clear', methods=['POST'])
def clear_history():
    session['history'] = []
    session.modified = True
    return jsonify({'status': 'cleared'})

if __name__ == '__main__':
    app.run(debug=True)
