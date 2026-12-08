from pathlib import Path
from secrets import token_urlsafe
from datetime import datetime, timedelta, timezone
from threading import Lock

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from pydantic import BaseModel, HttpUrl, EmailStr

from encurtador import Encurtador
from email_service import EmailService


app = FastAPI(title="MiniLink API")

encurtador = Encurtador()
email_service = EmailService()

BASE_DIR = Path(__file__).resolve().parent
BASE_URL = "http://localhost:8080"

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

leads = {}
leads_lock = Lock()


# DTOs

class LinkDTO(BaseModel):
    url: HttpUrl


class LeadDTO(BaseModel):
    email: EmailStr


class ConfirmacaoDTO(BaseModel):
    token: str


# LANDING PAGE

@app.get("/", include_in_schema=False)
def inicio():
    return FileResponse(
        BASE_DIR / "static" / "index.html"
    )


# CADASTRAR LEAD E ENVIAR E-MAIL

@app.post("/api/leads", status_code=201)
def cadastrar_lead(dados: LeadDTO):

    email = str(dados.email)

    token = token_urlsafe(32)

    url_confirmacao = (
        f"{BASE_URL}/confirmar/{token}"
    )

    link = encurtador.encurtar(url_confirmacao)

    with leads_lock:
        leads[token] = {
            "email": email,
            "confirmado": False,
            "expira_em": datetime.now(timezone.utc)
                         + timedelta(hours=1)
        }

    try:
        email_service.enviar_confirmacao(
            email,
            url_confirmacao
        )

    except Exception:
        with leads_lock:
            leads.pop(token, None)

        encurtador.excluir(link.codigo)

        raise HTTPException(
            status_code=503,
            detail="Não foi possível enviar o e-mail."
        )

    return {
        "mensagem": "E-mail de confirmação enviado."
    }


# ABRIR PÁGINA DE CONFIRMAÇÃO

@app.get("/confirmar/{token}", include_in_schema=False)
def pagina_confirmacao(token: str):

    with leads_lock:
        lead = leads.get(token)

        if not lead:
            raise HTTPException(
                status_code=404,
                detail="Token inválido."
            )

        if datetime.now(timezone.utc) > lead["expira_em"]:
            raise HTTPException(
                status_code=410,
                detail="Link de confirmação expirado."
            )

    return FileResponse(
        BASE_DIR / "static" / "confirmacao.html",
        headers={"Referrer-Policy": "no-referrer"}
    )


# CONFIRMAR INSCRIÇÃO

@app.post("/api/leads/confirmar")
def confirmar_lead(dados: ConfirmacaoDTO):

    with leads_lock:
        lead = leads.get(dados.token)

        if not lead:
            raise HTTPException(
                status_code=404,
                detail="Token inválido."
            )

        if datetime.now(timezone.utc) > lead["expira_em"]:
            raise HTTPException(
                status_code=410,
                detail="Link expirado."
            )

        if lead["confirmado"]:
            return {
                "mensagem": "Inscrição já confirmada."
            }

        lead["confirmado"] = True

    return {
        "mensagem": "Inscrição confirmada com sucesso!"
    }


# CADASTRAR LINKS ARBITRÁRIOS

@app.post("/api/links", status_code=201)
def criar_link(dados: LinkDTO):

    link = encurtador.encurtar(str(dados.url))

    return {
        "codigo": link.codigo,
        "url_original": link.url_original,
        "url_encurtada": link.url_encurtada
    }


# LISTAR LINKS

@app.get("/api/links")
def listar_links():

    return [
        {
            "codigo": link.codigo,
            "url_original": link.url_original,
            "url_encurtada": link.url_encurtada
        }
        for link in encurtador.listar()
        if not link.url_original.startswith(
            f"{BASE_URL}/confirmar/"
        )
    ]


# REDIRECIONAMENTO

@app.get("/{codigo}")
def redirecionar(codigo: str):

    link = encurtador.consultar(codigo)

    if not link:
        raise HTTPException(
            status_code=404,
            detail="Link não encontrado."
        )

    return RedirectResponse(
        url=link.url_original,
        status_code=302
    )

