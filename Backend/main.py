from flask import Flask, render_template, request, redirect, url_for
import json
from data import db_session
from data.applications import Application

app = Flask(__name__)

# Инициализируем БД один раз при запуске
db_session.global_init("db.db")


@app.route('/params')
def index():
    data = ["бокс", "кикбоксинг", "муай-тай", "BJJ", "вольная борьба", "тхэквондо", "ОФП"]
    return render_template("index.html", data=data)


@app.route('/api/application', methods=['GET', 'POST'])
def application():
    if request.method == "POST":
        username = request.form.get("username")
        phone = request.form.get("phone")
        sport_type = request.form.get("sport_type")

        sess = db_session.create_session()
        appl = Application()
        appl.username = username
        appl.phone = phone
        appl.sport_type = sport_type
        sess.add(appl)
        sess.commit()
        sess.close()

        return redirect(url_for('application'))  # Перенаправление после успешной отправки

    return render_template("formochka.html")


@app.route('/admin/applications')
def admin():
    sess = db_session.create_session()
    data = [str(i) for i in sess.query(Application).all()]
    return "\n".join(data)


if __name__ == '__main__':
    app.run(port=8080, host='0.0.0.0')