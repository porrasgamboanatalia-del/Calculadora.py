import sqlite3
from datetime import datetime

# Nombre de la base de datos
BD_NOMBRE = "calculadora.db"

def crear_base_datos():
    """Crea la base de datos y la tabla si no existen"""
    conexion = sqlite3.connect(BD_NOMBRE)
    cursor = conexion.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS operaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero1 REAL NOT NULL,
            numero2 REAL NOT NULL,
            operacion TEXT NOT NULL,
            resultado REAL NOT NULL,
            fecha_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conexion.commit()
    conexion.close()
    print(f"✅ Base de datos '{BD_NOMBRE}' creada exitosamente")

def guardar_operacion(numero1, numero2, operacion, resultado):
    """Guarda una operación en la base de datos"""
    try:
        conexion = sqlite3.connect(BD_NOMBRE)
        cursor = conexion.cursor()
        
        cursor.execute('''
            INSERT INTO operaciones (numero1, numero2, operacion, resultado)
            VALUES (?, ?, ?, ?)
        ''', (numero1, numero2, operacion, resultado))
        
        conexion.commit()
        conexion.close()
        print(f"✅ Operación guardada: {numero1} {operacion} {numero2} = {resultado}")
    except Exception as e:
        print(f"❌ Error al guardar: {e}")

def obtener_historial():
    """Obtiene todas las operaciones guardadas"""
    try:
        conexion = sqlite3.connect(BD_NOMBRE)
        cursor = conexion.cursor()
        
        cursor.execute('SELECT * FROM operaciones ORDER BY id DESC')
        operaciones = cursor.fetchall()
        conexion.close()
        
        return operaciones
    except Exception as e:
        print(f"❌ Error al obtener historial: {e}")
        return []

def mostrar_historial():
    """Muestra el historial de operaciones de forma legible"""
    operaciones = obtener_historial()
    
    if not operaciones:
        print("\n📭 No hay operaciones registradas aún\n")
        return
    
    print("\n" + "="*70)
    print("                      📊 HISTORIAL DE OPERACIONES")
    print("="*70)
    print(f"{'ID':<4} {'Operación':<25} {'Resultado':<15} {'Fecha y Hora':<20}")
    print("-"*70)
    
    for op in operaciones:
        id_op, num1, num2, operacion, resultado, fecha = op
        operacion_str = f"{num1} {operacion} {num2}"
        print(f"{id_op:<4} {operacion_str:<25} {resultado:<15} {fecha:<20}")
    
    print("="*70 + "\n")

def obtener_estadisticas():
    """Obtiene estadísticas de las operaciones"""
    try:
        conexion = sqlite3.connect(BD_NOMBRE)
        cursor = conexion.cursor()
        
        # Total de operaciones
        cursor.execute('SELECT COUNT(*) FROM operaciones')
        total = cursor.fetchone()[0]
        
        # Promedio de resultados
        cursor.execute('SELECT AVG(resultado) FROM operaciones')
        promedio = cursor.fetchone()[0]
        
        # Resultado mayor
        cursor.execute('SELECT MAX(resultado) FROM operaciones')
        maximo = cursor.fetchone()[0]
        
        # Resultado menor
        cursor.execute('SELECT MIN(resultado) FROM operaciones')
        minimo = cursor.fetchone()[0]
        
        conexion.close()
        
        return {
            'total': total,
            'promedio': promedio,
            'maximo': maximo,
            'minimo': minimo
        }
    except Exception as e:
        print(f"❌ Error al obtener estadísticas: {e}")
        return None

def mostrar_estadisticas():
    """Muestra las estadísticas de forma legible"""
    stats = obtener_estadisticas()
    
    if stats is None or stats['total'] == 0:
        print("\n📊 No hay datos suficientes para mostrar estadísticas\n")
        return
    
    print("\n" + "="*50)
    print("              📈 ESTADÍSTICAS")
    print("="*50)
    print(f"Total de operaciones: {stats['total']}")
    print(f"Promedio de resultados: {stats['promedio']:.2f}" if stats['promedio'] else "N/A")
    print(f"Resultado máximo: {stats['maximo']}")
    print(f"Resultado mínimo: {stats['minimo']}")
    print("="*50 + "\n")

def eliminar_historial():
    """Elimina todo el historial de operaciones"""
    try:
        respuesta = input("⚠️  ¿Estás seguro de que quieres eliminar todo el historial? (s/n): ")
        if respuesta.lower() == 's':
            conexion = sqlite3.connect(BD_NOMBRE)
            cursor = conexion.cursor()
            cursor.execute('DELETE FROM operaciones')
            conexion.commit()
            conexion.close()
            print("✅ Historial eliminado\n")
        else:
            print("❌ Operación cancelada\n")
    except Exception as e:
        print(f"❌ Error al eliminar: {e}")

def buscar_por_operacion(tipo_operacion):
    """Busca operaciones por tipo"""
    try:
        conexion = sqlite3.connect(BD_NOMBRE)
        cursor = conexion.cursor()
        
        cursor.execute('''
            SELECT * FROM operaciones 
            WHERE operacion = ? 
            ORDER BY id DESC
        ''', (tipo_operacion,))
        
        operaciones = cursor.fetchall()
        conexion.close()
        
        return operaciones
    except Exception as e:
        print(f"❌ Error en búsqueda: {e}")
        return []

if __name__ == "__main__":
    # Crear la base de datos
    crear_base_datos()
    
    # Ejemplos de uso
    print("\n" + "="*50)
    print("        EJEMPLOS DE USO DE LA BASE DE DATOS")
    print("="*50)
    
    # Guardar algunas operaciones de ejemplo
    print("\n📝 Guardando operaciones de ejemplo...")
    guardar_operacion(10, 5, '+', 15)
    guardar_operacion(10, 5, '-', 5)
    guardar_operacion(10, 5, '*', 50)
    guardar_operacion(10, 5, '/', 2)
    guardar_operacion(2, 3, '^', 8)
    
    # Mostrar historial
    print("\n")
    mostrar_historial()
    
    # Mostrar estadísticas
    mostrar_estadisticas()
    
    # Buscar operaciones específicas
    print("\n🔍 Buscando operaciones de suma (+):")
    sumas = buscar_por_operacion('+')
    for op in sumas:
        print(f"  {op[1]} + {op[2]} = {op[4]}")
