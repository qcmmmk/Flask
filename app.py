from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', page_title='Главная')

@app.route('/jack')
def jack():
    return render_template('jack.html', page_title='Джек Воробей')

@app.route('/barbossa')
def barbossa():
    return render_template('barbossa.html', page_title='Гектор Барбосса')

@app.route('/davy')
def davy():
    return render_template('davy.html', page_title='Дейви Джонс')

@app.route('/glossary')
def glossary():
    return render_template('glossary.html', page_title='Глоссарий')

@app.route('/about')
def about():
    return render_template('about.html', page_title='О авторе')

if __name__ == '__main__':
    app.run(debug=True)

