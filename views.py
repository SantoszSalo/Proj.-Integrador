from flask import render_template, request, flash, redirect, session
from main import app, db
from models import Usuario, Treino


# -------------------------
# ROTA INICIAL
# -------------------------

@app.route("/")
def index():
    return redirect("/login")


# -------------------------
# LOGIN
# -------------------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        matricula = request.form["matricula"]
        senha = request.form["senha"]

        usuario = Usuario.query.filter_by(matricula=matricula).first()

        if usuario and usuario.senha == senha:
            session["usuario"] = usuario.matricula
            session["nome"] = usuario.nome
            session["tipo"] = usuario.tipo

            if usuario.tipo == "treinador":
                return redirect("/dashboard/treinador")
            else:
                return redirect("/dashboard/aluno")

        flash("Matrícula ou senha incorretas!")

    return render_template("login.html")


# -------------------------
# DASHBOARD DO ALUNO
# -------------------------

@app.route("/dashboard/aluno")
def dashboard_aluno():
    if "usuario" not in session:
        return redirect("/login")

    aluno = Usuario.query.filter_by(
        matricula=session["usuario"]
    ).first()

    treinos = Treino.query.filter_by(
        aluno_id=aluno.id
    ).all()

    return render_template(
        "dashboard_aluno.html",
        nome=aluno.nome,
        treinos=treinos
    )


# -------------------------
# DASHBOARD DO TREINADOR
# -------------------------

@app.route('/dashboard/treinador')
def dashboard_treinador():
    if 'usuario' not in session or session.get('tipo') != 'treinador':
        return redirect('/login')

    alunos = Usuario.query.filter_by(tipo='aluno').all()

    return render_template(
        'dashboard_treinador.html',
        nome=session['nome'],
        alunos=alunos
    )

# -------------------------
# FORMULÁRIO DE CRIAR TREINO (GET)
# -------------------------

@app.route("/criar_treino", methods=["GET"])
def criar_treino_form():
    if "usuario" not in session or session.get("tipo") != "treinador":
        return redirect("/login")

    alunos = Usuario.query.filter_by(tipo="aluno").all()

    return render_template(
        "criar_treino.html",
        alunos=alunos
    )


# -------------------------
# CRIAR TREINO (POST)
# -------------------------

@app.route("/criar_treino", methods=["POST"])
def criar_treino():
    if session.get("tipo") != "treinador":
        return redirect("/login")

    nome = request.form["nome"]
    descricao = request.form["descricao"]
    duracao = request.form["duracao"]
    alunos_ids = request.form.getlist("alunos")

    for aluno_id in alunos_ids:
        treino = Treino(
            nome=nome,
            descricao=descricao,
            duracao=duracao,
            aluno_id=aluno_id
        )
        db.session.add(treino)

    db.session.commit()
    return redirect("/dashboard/treinador")


# -------------------------
# CADASTRO (SÓ ALUNO)
# -------------------------

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        matricula = request.form["matricula"]
        nome = request.form["nome"]
        senha = request.form["senha"]

        if Usuario.query.filter_by(matricula=matricula).first():
            flash("Essa matrícula já está cadastrada!")
            return render_template("cadastro.html")

        novo_usuario = Usuario(
            matricula=matricula,
            nome=nome,
            senha=senha,
            tipo="aluno"
        )

        db.session.add(novo_usuario)
        db.session.commit()

        flash("Cadastro realizado com sucesso! Faça login.")
        return redirect("/login")

    return render_template("cadastro.html")


# -------------------------
# SOBRE
# -------------------------

@app.route("/sobre")
def sobre():
    return render_template(
        "sobre.html",
        tipo=session.get("tipo")
    )


# -------------------------
# LOGOUT
# -------------------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# -------------------------
# CONCLUIR TREINO
# -------------------------

@app.route('/concluir_treino', methods=['POST'])
def concluir_treino():
    if 'usuario' not in session:
        return redirect('/login')

    treino_id = request.form.get('treino_id')
    treino = Treino.query.get(treino_id)

    if treino:
        treino.concluido = not treino.concluido
        db.session.commit()

    return redirect('/dashboard/aluno')