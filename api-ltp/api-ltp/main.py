from flask import Flask 
from app.database.db import init_db
from app.routes.avaliacao_routes import avaliacao_bp 
from app.routes.fase_routes import fase_bp 
from app.routes.player_routes import player_bp 


app = Flask(__name__)
init_db()


app.register_blueprint(avaliacao_bp, url_prefix="/avaliacoes")
app.register_blueprint(fase_bp, url_prefix="/missoes")
app.register_blueprint(player_bp, url_prefix="/player")


if __name__ == "__main__":
    app.run(debug=True)
