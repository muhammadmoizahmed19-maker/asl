from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def dashboard():
    return render_template('dashboard.html')


@app.route('/practice')
def practice():
    return render_template('practice.html')


@app.route('/groups')
def groups():
    return render_template('groups.html')


@app.route('/shared')
def shared():
    return render_template('shared.html')


@app.route('/notifications')
def notifications():
    return render_template('notifications.html')


@app.route('/settings')
def settings():
    return render_template('settings.html')


if __name__ == '__main__':
    app.run(debug=True)
