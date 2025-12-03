from flask import Flask, render_template, redirect, url_for # web application
from config import Config # settings
from extensions import db, login_manager # extensions

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # register blueprints
    from auth.routes import auth # authentication
    from task.routes import tasks # task management
    app.register_blueprint(auth)
    app.register_blueprint(tasks)

    # import User
    from models import User
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # home page
    from flask_login import current_user
    @app.route('/')
    def home():
        if current_user.is_authenticated:
            return redirect(url_for('tasks.task_list'))
        return render_template('home.html')
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
