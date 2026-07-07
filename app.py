import random
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

MOVIES = {
    1: {"title": "Інтерстеллар", "description": "Епічна науково-фантастична драма про подорожі крізь кротову нору для порятунку людства."},
    2: {"title": "Початок", "description": "Професійний злодій, який краде таємниці з глибин підсвідомості під час сну, отримує зворотне завдання."},
    3: {"title": "Престиж", "description": "Історія про запекле суперництво двох ілюзіоністів у Лондоні наприкінці XIX століття."},
    4: {"title": "Матриця", "description": "Культовий кіберпанк про хакера Нео, який дізнається жахливу правду про навколишню реальність."}
}

participants_list = [
    {"name": "Олексій", "email": "alex@example.com", "time": "Ранок"},
    {"name": "Марія", "email": "maria@example.com", "time": "Вечір"}
]



@app.route('/')
def home():
    return render_template('home.html', movies=MOVIES)

@app.route('/countries')
def countries():

    places = ["Японія (Кіото)", "Італія (Рим)", "Ісландія (Рейк'явік)", "Україна (Карпати)", "Єгипет (Гіза)"]
    return render_template('countries.html', places=places)

@app.route('/contact')
def contact():
    return render_template('contact.html')



@app.route('/movie/<int:movie_id>')
def movie_detail(movie_id):
    movie = MOVIES.get(movie_id)
    if movie is None:
        abort(404)
    return render_template('movie.html', movie=movie)

@app.route('/random')
def random_movie():

    random_id = random.choice(list(MOVIES.keys()))
    return redirect(url_for('movie_detail', movie_id=random_id))



@app.route('/event_register', methods=['GET', 'POST'])
def event_register():
    if request.method == 'POST':

        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        time = request.form.get('time', '').strip()

        if not name or not email or not time:
            error = "Усі поля форми є обов'язковими для заповнення!"
            return render_template('register.html', error=error)


        participants_list.append({"name": name, "email": email, "time": time})

        return redirect(url_for('participants'))
        
    return render_template('register.html')

@app.route('/participants')
def participants():
    return render_template('participants.html', participants=participants_list)


@app.errorhandler(404)
def page_not_found(e):
    return "<h1>Помилка 404: Такого фільму або сторінки не існує!</h1>", 404

if __name__ == '__main__':
    app.run(debug=True)
