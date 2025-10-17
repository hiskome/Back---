from data import db_session
from data.applications import Application


db_session.global_init("db.db")
sess = db_session.create_session()

for i in sess.query(Application).all():
    print(vars(i))