import smtplib
from email.message import EmailMessage

# --- DADOS DE CONFIGURAÇÃO (sem alterações) ---
SEU_EMAIL = "yosef.abreu@ufj.edu.br"
SUA_SENHA = "pxep joyi iney fgvr"
EMAIL_GRUPO_RESPOSTAS = "proditec@ufj.edu.br"
ASSUNTO_EMAIL = " (TURMA B) Início do Curso de Aperfeiçoamento em Mentoria de Diretores Escolares - uma parceria entre a Secretaria de Educação Básica do Ministério da Educação (SEB/MEC) e a Universidade Federal de Jataí - UFJ "

# --- VERSÃO 1: CORPO DO E-MAIL EM HTML (com formatação) ---
CORPO_EMAIL_HTML = """
<html>
<head></head>
<body>
<p>Prezado(a), bom dia!</p>
<p>Sua matrícula para o Curso de Aperfeiçoamento em Mentoria de Diretores Escolares, está CONFIRMADA.</p>
<p>O Curso será realizado no período de 04 de agosto a 15 de dezembro de 2025, uma parceria entre a Secretaria de Educação Básica do Ministério da Educação (SEB/MEC) e a Universidade Federal de Jataí, pelo Programa de Formação Continuada para Diretores Escolares e Técnicos das Secretarias de Educação (Proditec).</p>
<p>
    <b>TURMA A</b><br>
    <b>DATA:</b> Quinta-feira.<br>
    <b>HORÁRIO:</b> 19h às 22h <br>
    <b>LINK DO ENCONTRO:</b> https://meet.google.com/jbc-abky-vvn
</p>
<p><b>Organização e Estrutura do curso:</b><br>
Atividades Síncronas - encontro online uma vez por semana (na plataforma Google Meet), com duração de 3h. A presença é obrigatória.<br>
Atividades Assíncronas semanais na plataforma virtual AVAMEC Interativo.
</p>
<p><b>Certificação:</b> a certificação será de Curso de Aperfeiçoamento de 210h, emitida pela Universidade Federal de Jataí.</p>
<p>Em breve encaminharemos orientações para acesso e navegação na Plataforma AVAMEC Interativo.</p>
<hr>
<p><strong>AÇÃO NECESSÁRIA: CADASTRO OBRIGATÓRIO</strong><br>
<strong>Para oficializar sua participação e garantir seu acesso a todos os recursos, é INDISPENSÁVEL e OBRIGATÁRIO que você preencha o formulário de cadastro abaixo. A falta deste cadastro poderá impossibilitar seu acesso às plataformas e o recebimento do seu certificado ao final do curso.</strong>
</p>
<p>
<strong>Link para o formulário:</strong><br>
<a href="https://docs.google.com/forms/d/e/1FAIpQLSdkS_gQ4b0tkIoLNFjbU6H0mTGL8cpaBFazmuFuJ657klPiLA/viewform">https://docs.google.com/forms/d/e/1FAIpQLSdkS_gQ4b0tkIoLNFjbU6H0mTGL8cpaBFazmuFuJ657klPiLA/viewform</a>
</p>
<hr>
<p>Estamos à disposição para qualquer dúvida ou esclarecimento.</p>
<p>Atenciosamente,<br>
Coordenação do Curso em Mentoria de Diretores Escolares</p>
</body>
</html>
"""

# --- VERSÃO 2: CORPO DO E-MAIL EM TEXTO SIMPLES (sem formatação, para compatibilidade) ---
CORPO_TEXTO_SIMPLES = """
Prezado(a), bom dia!

Sua matrícula para o Curso de Aperfeiçoamento em Mentoria de Diretores Escolares, está CONFIRMADA.

O Curso será realizado no período de 04 de agosto a 15 de dezembro de 2025, uma parceria entre a Secretaria de Educação Básica do Ministério da Educação (SEB/MEC) e a Universidade Federal de Jataí, pelo Programa de Formação Continuada para Diretores Escolares e Técnicos das Secretarias de Educação (Proditec).

TURMA A
DATA: Quinta-feira.
HORÁRIO: 19h às 22h 
LINK DO ENCONTRO: https://meet.google.com/jbc-abky-vvn

Organização e Estrutura do curso:
Atividades Síncronas - encontro online uma vez por semana (na plataforma Google Meet), com duração de 3h. A presença é obrigatória.
Atividades Assíncronas semanais na plataforma virtual AVAMEC Interativo.

Certificação: a certificação será de Curso de Aperfeiçoamento de 210h, emitida pela Universidade Federal de Jataí.

Em breve encaminharemos orientações para acesso e navegação na Plataforma AVAMEC Interativo.

---
AÇÃO NECESSÁRIA: CADASTRO OBRIGATÓRIO
Para oficializar sua participação e garantir seu acesso a todos os recursos, é INDISPENSÁVEL e OBRIGATÓRIO que você preencha o formulário de cadastro abaixo. A falta deste cadastro poderá impossibilitar seu acesso às plataformas e o recebimento do seu certificado ao final do curso.

Link para o formulário:
https://docs.google.com/forms/d/e/1FAIpQLSdkS_gQ4b0tkIoLNFjbU6H0mTGL8cpaBFazmuFuJ657klPiLA/viewform
---

Estamos à disposição para qualquer dúvida ou esclarecimento.

Atenciosamente,
Coordenação do Curso em Mentoria de Diretores Escolares
"""

# --- LEITURA DOS E-MAILS (sem alterações) ---
# ... (código de leitura de arquivo igual ao anterior) ...
NOME_ARQUIVO_EMAILS = "lista_emails.txt"
lista_de_emails = []
try:
    with open(NOME_ARQUIVO_EMAILS, 'r', encoding='utf-8') as arquivo:
        lista_de_emails = [linha.strip().lower() for linha in arquivo if linha.strip()]
    if not lista_de_emails:
        print(f"AVISO: O arquivo '{NOME_ARQUIVO_EMAILS}' está vazio.")
    else:
        print(f"{len(lista_de_emails)} e-mails foram carregados.")
except FileNotFoundError:
    print(f"ERRO: O arquivo '{NOME_ARQUIVO_EMAILS}' não foi encontrado.")
except Exception as e:
    print(f"Ocorreu um erro inesperado ao ler o arquivo: {e}")

# --- LÓGICA DE ENVIO CORRIGIDA ---
if lista_de_emails:
    print("\nIniciando o envio de e-mails (multipart/alternative)...")
    for destinatario in lista_de_emails:
        try:
            msg = EmailMessage()
            msg['Subject'] = ASSUNTO_EMAIL
            msg['From'] = f"Coordenação do Curso <{SEU_EMAIL}>"
            msg['To'] = destinatario
            msg['Reply-To'] = EMAIL_GRUPO_RESPOSTAS

            # --- AQUI ESTÁ A FORMA CORRETA E ROBUSTA ---
            # 1. Defina o conteúdo principal como TEXTO SIMPLES.
            msg.set_content(CORPO_TEXTO_SIMPLES)

            # 2. AGORA, adicione a versão HTML como uma ALTERNATIVA.
            msg.add_alternative(CORPO_EMAIL_HTML, subtype='html')

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(SEU_EMAIL, SUA_SENHA)
                smtp.send_message(msg)
                print(f"E-mail enviado com sucesso para: {destinatario}")

        except Exception as e:
            print(f"FALHA ao enviar e-mail para {destinatario}: {e}")

    print("\nProcesso finalizado!")
else:
    print("\nNenhum e-mail para enviar. O processo foi interrompido.")