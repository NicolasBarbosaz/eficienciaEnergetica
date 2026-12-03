import logging
import threading

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.controllers.demanda_controller import router as demanda_router#registra as rotas do controlle
from app.controllers.consumo_controller import router as consumo_router
from app.controllers.alerta_controller import router as alerta_router
from app.controllers.importacao_controller import router as importacao_router
from app.controllers.configuracao_controller import router as configuracao_router
from app.controllers.memoria_massa_controller import router as memoria_massa_router
from app.services import previsao_service


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = FastAPI(

    title = 'Antevê API',
    description = 'API para análise e previão de demanda energética',
    version = '1.0.0'
)


@app.exception_handler(Exception)
async def log_erros_inesperados(request: Request, exc: Exception):
    logging.getLogger("app").exception("Erro em %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Erro interno ao processar a requisição"})


@app.on_event("startup")
def preaquecer_na_inicializacao():
    threading.Thread(target=previsao_service.preaquecer_cache, daemon=True).start()


app.include_router(demanda_router)
app.include_router(consumo_router)
app.include_router(alerta_router)
app.include_router(importacao_router)
app.include_router(configuracao_router)
app.include_router(memoria_massa_router)

