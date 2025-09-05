import mysql.connector
import sqlite3

#db=mysql.connector.connect(host='localhost',user='root',password='2312')
db = sqlite3.connect('steams.db',check_same_thread=False)

cursor= db.cursor()

def salvar_usuarios(nome, senha, email):
    cursor.execute(f'INSERT INTO login (name, password, email) VALUES ("{nome}", "{senha}", "{email}")')
    db.commit()

def salvar_comentarios(nome, comentario):
    cursor.execute(f'INSERT INTO comentarios (nome, comentario) VALUES ("{nome}", "{comentario}")')
    db.commit()

def ler_comentarios():
    cursor.execute('SELECT nome, comentario FROM comentarios')
    return cursor.fetchall()

def salvar_conversas(remetente, mensagem, destinatario):
    cursor.execute(f'INSERT INTO conversas (remetente, mensagem, destinatario) VALUES ("{remetente}", "{mensagem}", "{destinatario}")')
    db.commit()

def ler_mensagens(user,destinatario):
    cursor.execute(f'SELECT remetente, mensagem FROM conversas WHERE (remetente = "{user}" AND destinatario = "{destinatario}") OR (remetente = "{destinatario}" AND destinatario = "{user}")')
    return cursor.fetchall()