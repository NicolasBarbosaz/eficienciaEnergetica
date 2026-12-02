from contextlib import asynccontextmanager

from fastapi import FastAPI
from app.controllers.demanda_controller import router as demanda_router#registra as rotas do controlle
from app.controllers.consumo_controller import router as consumo_router
from app.controllers.alerta_controller import router as alerta_router
from app.controllers.importacao_controller import router as importacao_router
from app.controllers.configuracao_controller import router as configuracao_router
from app.controllers.memoria_massa_controller import router as memoria_massa_router


def _aquecer() -> None:
    """Pré-carrega o modelo e, se já houver dados e contrato cadastrados,
    calcula uma previsão para popular o cache — tudo no startup, para a
    primeira requisição do usuário não pagar o custo frio. Best-effort:
    qualquer falha aqui é ignorada para não impedir a API de subir."""
    from app.repositories.medicoes_repository import listar_medicoes
    from app.services import previsao_service
    from app.services.configuracao_service import obter_configuracao

    previsao_service.carregar_modelos()

    serie = listar_medicoes()
    if serie is None or serie.empty:
        return
    config = obter_configuracao()
    if config is None:
        return
    previsao_service.previsao_proximo_mes(serie, config)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        _aquecer()
    except Exception as exc:  # aquecimento é best-effort; não derruba o boot
        print(f'[startup] aquecimento ignorado: {exc!r}', flush=True)
    yield


app = FastAPI(

    title = 'Antevê API',
    description = 'API para análise e previão de demanda energética',
    version = '1.0.0',
    lifespan = lifespan
)

app.include_router(demanda_router)
app.include_router(consumo_router)
app.include_router(alerta_router)
app.include_router(importacao_router)
app.include_router(configuracao_router)
app.include_router(memoria_massa_router)
