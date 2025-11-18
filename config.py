import os

# === CONFIGURACIÓN BÁSICA ===
# Clave secreta para sesiones
SECRET_KEY = '2i4jb2i5b2ij34b6gv6gy45v6gyvfgv54fc34f5v34f2r'

# === CONFIGURACIÓN DE ARCHIVOS ===
# Carpeta para guardar archivos generados
UPLOAD_FOLDER = 'uploads'

# === CONFIGURACIÓN DE FLASK ===
# Modo de depuración
DEBUG = True
# Host
HOST = '0.0.0.0'
# Puerto
PORT = 5000

# === CONFIGURACIÓN MAIL
MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
MAIL_PORT = int(os.getenv('MAIL_PORT', 587))
MAIL_USERNAME = os.getenv('MAIL_USERNAME', '')
MAIL_PASSWORD = os.getenv('MAIL_PASSWORD', '')
EMAIL_RECIPIENT_HARDCODED = '' #Colocar el mail en donde se va a recibir el excel 

# === CONFIGURACIÓN APIS
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")