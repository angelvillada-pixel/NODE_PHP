from fastapi import FastAPI
import os
from datetime import datetime
app = FastAPI(title='Ejercicio 4')

@app.get('/')
def root(): return {'mensaje':'Hola FastAPI CICD','version':os.environ.get('APP_VERSION','1.0.0'),'ts':str(datetime.now())}

@app.get('/health')
def health(): return {'status':'healthy','ts':str(datetime.now())}
