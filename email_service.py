import smtplib

from email.message import EmailMessage
from html import escape


class EmailService:

    def __init__(self):
        self.__host = "localhost"
        self.__porta = 1025
        self.__remetente = "tryhard@gmail.com"

    def enviar_confirmacao(self, destinatario, url):
        mensagem = EmailMessage()

        mensagem["Subject"] = "Confirme sua inscrição"
        mensagem["From"] = self.__remetente
        mensagem["To"] = destinatario

        mensagem.set_content(
            f"Confirme sua inscrição acessando: {url}"
        )

        mensagem.add_alternative(
            self.__criar_template(url),
            subtype="html"
        )

        with smtplib.SMTP(
            self.__host,
            self.__porta,
            timeout=10
        ) as servidor:

            servidor.send_message(mensagem)

    def __criar_template(self, url):
        url_segura = escape(url, quote=True)
        
        
    
        return f"""
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Confirme sua inscrição</title>
        </head>

        <body style="
            margin: 0;
            padding: 40px 15px;
            background-color: #182b19;
            font-family: Arial, sans-serif;
            color: #ffffff;
        ">

            <div style="
                max-width: 520px;
                margin: auto;
                background-color: #263d24;
                border: 4px solid #172b17;
                border-radius: 12px;
                overflow: hidden;
            ">

                <!-- CABEÇALHO -->
                <div style="
                    background-color: #3b702e;
                    padding: 30px 20px;
                    text-align: center;
                    border-bottom: 6px solid #285323;
                ">

                    <h1 style="
                        margin: 0;
                        color: #ffffff;
                        font-size: 30px;
                        letter-spacing: 2px;
                        text-shadow: 3px 3px #1b3518;
                    ">
                        MINECRAFT
                    </h1>

                    <p style="
                        margin-bottom: 0;
                        color: #d6f5c7;
                        font-size: 13px;
                    ">
                        SUA AVENTURA ESTÁ COMEÇANDO!
                    </p>

                </div>

                <!-- CONTEÚDO -->
                <div style="padding: 35px 25px;">

                    <h2 style="
                        color: #8ee36b;
                        font-size: 25px;
                        text-align: center;
                    ">
                        Olá, aventureiro!
                    </h2>

                    <p style="
                        color: #d1d5db;
                        line-height: 1.8;
                        text-align: center;
                    ">
                        Sua jornada está quase começando!
                        Recebemos sua inscrição e estamos
                        esperando apenas a confirmação do seu e-mail.
                    </p>

                    <div style="
                        background-color: #192c19;
                        padding: 20px;
                        border-radius: 8px;
                        margin: 25px 0;
                        text-align: center;
                    ">

                        <h3 style="
                            color: #a3e635;
                            margin-top: 0;
                        ">
                            ⚒️ Missão desbloqueada!
                        </h3>

                        <p style="
                            color: #d1d5db;
                            font-size: 14px;
                            line-height: 1.6;
                        ">
                            Confirme seu e-mail para concluir
                            sua inscrição e liberar o acesso
                            à sua próxima aventura.
                        </p>

                    </div>

                    <!-- BOTÃO -->
                    <div style="text-align: center;">

                        <a href="{url_segura}" style="
                            display: inline-block;
                            padding: 17px 30px;
                            background-color: #65b83f;
                            color: #ffffff;
                            text-decoration: none;
                            font-weight: bold;
                            font-size: 15px;
                            border-radius: 6px;
                            border-bottom: 5px solid #367b27;
                            text-shadow: 1px 1px #285323;
                        ">
                            CONFIRMAR INSCRIÇÃO
                        </a>

                    </div>

                    <p style="
                        color: #9ca3af;
                        font-size: 12px;
                        text-align: center;
                        margin-top: 25px;
                    ">
                        Se o botão não funcionar, acesse o link abaixo:
                    </p>

                    <p style="
                        font-size: 12px;
                        color: #8ee36b;
                        overflow-wrap: anywhere;
                        text-align: center;
                    ">
                        {url_segura}
                    </p>

                </div>

                <!-- RODAPÉ -->
                <div style="
                    background-color: #172a17;
                    padding: 22px;
                    text-align: center;
                    border-top: 3px solid #3b702e;
                ">

                    <p style="
                        color: #a3e635;
                        font-weight: bold;
                        font-size: 14px;
                    ">
                        🌳 PREPARE-SE PARA A AVENTURA!
                    </p>

                    <p style="
                        color: #9ca3af;
                        font-size: 12px;
                        line-height: 1.6;
                    ">
                        Se você não solicitou esta inscrição,
                        ignore este e-mail.
                    </p>

                    <p style="
                        color: #6b7280;
                        font-size: 11px;
                    ">
                        Minecraft Project - Projeto educacional.
                    </p>

                </div>

            </div>

        </body>
        </html>
        """


