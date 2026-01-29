from flask import Flask, render_template, request, jsonify
import base_datos as bd
import os

app = Flask(__name__)

# Crear la base de datos al iniciar
bd.crear_base_datos()

@app.route('/')
def index():
    """Sirve la página principal"""
    return render_template('calculadora.html')

@app.route('/api/calcular', methods=['POST'])
def calcular():
    """API para realizar cálculos y guardarlos"""
    try:
        data = request.json
        num1 = float(data.get('num1'))
        num2 = float(data.get('num2'))
        operacion = data.get('operacion')
        
        # Realizar el cálculo
        if operacion == '+':
            resultado = num1 + num2
        elif operacion == '-':
            resultado = num1 - num2
        elif operacion == '*':
            resultado = num1 * num2
        elif operacion == '/':
            if num2 == 0:
                return jsonify({'error': 'No se puede dividir entre cero'}), 400
            resultado = num1 / num2
        elif operacion == '^':
            resultado = num1 ** num2
        elif operacion == '%':
            if num2 == 0:
                return jsonify({'error': 'No se puede dividir entre cero'}), 400
            resultado = num1 % num2
        else:
            return jsonify({'error': 'Operación no válida'}), 400
        
        # Guardar en la base de datos
        bd.guardar_operacion(num1, num2, operacion, resultado)
        
        # Redondear resultado
        resultado = round(resultado, 8)
        
        return jsonify({'resultado': resultado, 'exito': True})
    except ValueError:
        return jsonify({'error': 'Números inválidos'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/historial', methods=['GET'])
def obtener_historial():
    """API para obtener el historial"""
    try:
        operaciones = bd.obtener_historial()
        
        historial = []
        for op in operaciones:
            historial.append({
                'id': op[0],
                'num1': op[1],
                'num2': op[2],
                'operacion': op[3],
                'resultado': op[4],
                'fecha': op[5]
            })
        
        return jsonify({'historial': historial})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/estadisticas', methods=['GET'])
def obtener_estadisticas():
    """API para obtener estadísticas"""
    try:
        stats = bd.obtener_estadisticas()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/limpiar', methods=['DELETE'])
def limpiar_historial():
    """API para limpiar el historial"""
    try:
        import sqlite3
        conexion = sqlite3.connect(bd.BD_NOMBRE)
        cursor = conexion.cursor()
        cursor.execute('DELETE FROM operaciones')
        conexion.commit()
        conexion.close()
        return jsonify({'mensaje': 'Historial eliminado', 'exito': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    print("="*60)
    print("🚀 Servidor de Calculadora en línea")
    print("="*60)
    print(f"📍 URL: http://localhost:{port}")
    print("🔌 Abre tu navegador y accede a esa dirección")
    print("="*60)
    app.run(debug=False, host='0.0.0.0', port=port)
