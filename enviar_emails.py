import smtplib
from email.message import EmailMessage
# A linha abaixo não é estritamente necessária, mas é boa para formatação de data/hora se precisar no futuro.
from datetime import datetime

# --- DADOS DE CONFIGURAÇÃO (MODIFIQUE AQUI) ---
SEU_EMAIL = "yosef.abreu@ufj.edu.br"
# Lembre-se: Use uma "Senha de App" gerada na sua conta Google, não a sua senha normal.
SUA_SENHA = "pxep joyi iney fgvr"
# E-mail do grupo que deve receber as RESPOSTAS.
EMAIL_GRUPO_RESPOSTAS = "proditec@ufj.edu.br"

ASSUNTO_EMAIL = " (TURMA A) Início do Curso de Aperfeiçoamento em Mentoria de Diretores Escolares - uma parceria entre a Secretaria de Educação Básica do Ministério da Educação (SEB/MEC) e a Universidade Federal de Jataí - UFJ "
CORPO_EMAIL = """
Prezado(a), bom dia!

Sua matrícula para o Curso de Aperfeiçoamento em Mentoria de Diretores Escolares, está CONFIRMADA.

O Curso será realizado no período de 04 de agosto a 15 de dezembro de 2025, uma parceria entre a Secretaria de Educação Básica do Ministério da Educação (SEB/MEC) e a Universidade Federal de Jataí, pelo Programa de Formação Continuada para Diretores Escolares e Técnicos das Secretarias de Educação (Proditec).

TURMA A
DATA: Quarta-feira.
HORÁRIO: 19h às 22h 
LINK DO ENCONTRO: https://meet.google.com/tcv-yvfz-ecx

Organização e Estrutura do curso:
Atividades Síncronas - encontro online uma vez por semana (na plataforma Google Meet), com duração de 3h. A presença é obrigatória.
Atividades Assíncronas semanais na plataforma virtual AVAMEC Interativo.

Certificação: a certificação será de Curso de Aperfeiçoamento de 210h, emitida pela Universidade Federal de Jataí.

Em breve encaminharemos orientações para acesso e navegação na Plataforma AVAMEC Interativo. 

Por gentileza, pedimos que preencha os seus dados no formulário abaixo. O preenchimento garantirá o acesso às plataformas do curso e, posteriormente, a certificação. 
https://docs.google.com/forms/d/e/1FAIpQLSdkS_gQ4b0tkIoLNFjbU6H0mTGL8cpaBFazmuFuJ657klPiLA/viewform

Estamos à disposição para qualquer dúvida ou esclarecimento.

Atenciosamente,
Coordenação do Curso em Mentoria de Diretores Escolares
"""
# -----------------------------------------------------

# --- LEITURA DOS E-MAILS DO ARQUIVO ---
NOME_ARQUIVO_EMAILS = "lista_emails.txt"
lista_de_emails = []

try:
    with open(NOME_ARQUIVO_EMAILS, 'r', encoding='utf-8') as arquivo:
        lista_de_emails = [linha.strip().lower() for linha in arquivo if linha.strip()]

    if not lista_de_emails:
        print(f"AVISO: O arquivo '{NOME_ARQUIVO_EMAILS}' está vazio ou não contém e-mails válidos.")
    else:
        print(f"{len(lista_de_emails)} e-mails foram carregados do arquivo '{NOME_ARQUIVO_EMAILS}'.")

except FileNotFoundError:
    print(f"ERRO: O arquivo '{NOME_ARQUIVO_EMAILS}' não foi encontrado.")
    print("Por favor, crie este arquivo no mesmo diretório do script e adicione os e-mails (um por linha).")
except Exception as e:
    print(f"Ocorreu um erro inesperado ao ler o arquivo: {e}")
# -----------------------------------------------------


# --- LÓGICA DE ENVIO INDIVIDUAL COM 'REPLY-TO' ---
if lista_de_emails:
    print("\nIniciando o envio de e-mails...")
    # Envia o e-mail para cada destinatário da lista
    for destinatario in lista_de_emails:
        try:
            # Cria a mensagem de e-mail
            msg = EmailMessage()
            msg['Subject'] = ASSUNTO_EMAIL
            # Dica: Você pode usar um "nome amigável" para o remetente
            msg['From'] = f"Coordenação do Curso <{SEU_EMAIL}>"
            msg['To'] = destinatario

            # AQUI ESTÁ A LÓGICA PRINCIPAL
            # Define que as respostas devem ir para o e-mail do grupo
            msg['Reply-To'] = EMAIL_GRUPO_RESPOSTAS

            msg.set_content(CORPO_EMAIL)

            # Conecta ao servidor SMTP do Gmail e envia
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(SEU_EMAIL, SUA_SENHA)
                smtp.send_message(msg)
                print(f"E-mail enviado com sucesso para: {destinatario}")

        except Exception as e:
            print(f"FALHA ao enviar e-mail para {destinatario}: {e}")

    print("\nProcesso finalizado!")
else:
    print("\nNenhum e-mail para enviar. O processo foi interrompido.")