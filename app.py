from flask import Flask, render_template, request, redirect, url_for, flash
from minidb import Database


app = Flask(__name__)
app.secret_key = "minidb-dev-key"
db = Database("dados.db")


@app.route("/")
def index():
    return render_template("index.html", dados=db.list_all(), total=len(db))


@app.route("/set", methods=["POST"])
def set_chave():
    chave = request.form.get("chave", "").strip()
    valor = request.form.get("valor", "").strip()

    if not chave or not valor:
        flash("Preencha chave e valor.", "erro")
    else:
        db.set(chave, valor)
        db.save()
        flash(f"Salvo: {chave} = {valor}", "ok")

    return redirect(url_for("index"))


@app.route("/delete/<chave>", methods=["POST"])
def deletar(chave):
    if db.delete(chave):
        db.save()
        flash(f"Removido: {chave}", "ok")
    else:
        flash(f"Chave nao encontrada: {chave}", "erro")
    return redirect(url_for("index"))


@app.route("/clear", methods=["POST"])
def limpar():
    db.clear()
    db.save()
    flash("Banco zerado.", "ok")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
