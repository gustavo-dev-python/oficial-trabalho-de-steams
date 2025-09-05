
#criar opicao conversa nos comentarios xx

#criar layout de conversa (enviar e receber mensagens)
    #criar html inspirado no watzap
    #o banco de dados deve ser como um grupo, tem que ter uma tabela com o id dos usuarios do grupo, mensagens e remetente.

#criar o 'catalogo' de 'contatos' com quem ja conversou
    #e o catalogo de conversas deve procurar nos bancos de dados todas as conversas que tem o id do usuario como participante do grupo

#configuraçoes de login
    #criar tabela com o id,nome,email de todos os usuarios xx
    #nao permitir criar usuarios com o mesmo nome

from flask import Flask,render_template,flash,session,url_for,request,redirect
from models import *

app= Flask(__name__)
app.secret_key='skibid1sigma2mewing3'
@app.route('/',methods=['GET','POST'])
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='GET':
        return render_template('login.html',title='login',method='get')
    if request.method=='POST':
        Nome=request.form['text']
        Email=request.form['email']
        Senha=request.form['password']
        session['user']=Nome
        print(Nome)
        print(Email)
        print(Senha)
        if Nome and Senha and Email and not Nome==' ' and not Senha==' ' and not Email ==" ":
            salvar_usuarios(Nome,Senha,Email)
            return redirect(url_for('video'))
        return render_template('login.html',title='login',method='get')
    
@app.route('/video',methods=['GET','POST'])
def video():
    if "user" in session and not session["user"] == None:
        video=url_for('static', filename='static/video alcool.mp4')
        if request.method=='GET':
            comentarios=lc=ler_comentarios()
            print(lc)
            return render_template('video.html',video=video,comentarios=comentarios,title='video')
        if request.method=='POST':
            comentario=request.form['comentarios']
            if comentario:
                salvar_comentarios(session['user'],comentario)
                comentarios=lc=ler_comentarios()
                print(lc)
            return render_template('video.html',video=video,comentarios=comentarios,title='video')
    else:
        return redirect(url_for('login'))

# @app.route('/conversas',methods=['GET','POST'])
# def conversas():
#     destinatario=request.form['destinatario']
    
#     remetente=session['user']

#     return render_template('conversa.html',title='conversas')

# @app.route('/mensagens',methods=['POST'])
# def for_mensagens():
#     destinatario=request.form['destinatario']
#     session['destinatario']=destinatario
#     read_mensagens=lc=ler_mensagens(session['user'],session['destinatario'])
#     print(read_mensagens)
#     return render_template('mensagens.html',title='mensagens',read_mensagens=read_mensagens)

# @app.route('/Mensagens',methods=['GET','POST'])
# def mensagens():
#     remetente=session['user']
#     mensagem=request.form['mensagem']
#     salvar_conversas(remetente,mensagem,session['destinatario'])
#     read_mensagens=lc=ler_mensagens(session['user'],session['destinatario'])
#     print(read_mensagens)
#     return render_template('mensagens.html',title='mensagens',read_mensagens=read_mensagens)

app.run(port=5000,debug=True,host='0.0.0.0')
