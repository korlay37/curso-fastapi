from fastapi import FastAPI
import time
import asyncio

app = FastAPI()

# Bloquea
# Procesando en el main thread
# request 1 hola, adios -> request 2 hola, adios
@app.get("/async-sin-await")
async def async_sin_await():
    print("hola")
    time.sleep(5)
    print("adios")

# No se bloquea el main thread
# Funcion se pausa para esperar el await
# Concurrente
# Request 1 hola, pausa -> Request 2 hola, pausa -> Request 1 adios -> Request 2 adios
@app.get("/async-con-await")
async def async_con_await():
    print("hola")
    await asyncio.sleep(5)
    print("adios")

# Ejecuta en un thread diferente al  main
# por lo tanto hilos diferentes lo hacen en paralelo
@app.get("/sync")
def sync():
    print("hola")
    time.sleep(5)
    print("adios")
