# xxxxx.yyyyy.zzzzz
# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJyb2xlIjoiYWRtaW4ifQ.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk

import jwt
import datetime

SECRET_KEY = "03322f8780bd8a7a7400e9aeb5fb16f8"

payload: dict = {
    "username" : "EduardoRios",
    "role": "admin",
    "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)
}

# Crear token
token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
print(token)


# Verificar/decodificar token
try:
    decoded = jwt.decode(token, "03322f8780bd8a7a7400e9aeb5fb16f8", algorithms=["HS256"])
    print(decoded)
except jwt.ExpiredSignatureError:
    print("jwt ha expirado")
except jwt.InvalidTokenError:
    print("Token  invalido")