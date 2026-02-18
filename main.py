from datetime import datetime

from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Numeric
import logging

from ultils import call_api
from update_form import UpdateRatingForm, UpdateTitleForm

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

ACCESS_TOKEN = '<<YOUR_TOKEN>>'
app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

# CREATE DB
class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

class Movie(db.Model):
    __tablename__ = 'movies'
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(64), unique=True)
    year: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(String(256), default='')
    rating: Mapped[float] = mapped_column(Numeric(2,1),default=0)
    ranking: Mapped[int] = mapped_column(Integer,default=0)
    review: Mapped[str] = mapped_column(String(256), default='')
    img_url: Mapped[str] = mapped_column(String(256), default='')

logging.basicConfig()
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

db.init_app(app)

# CREATE TABLE
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    movies = db.session.execute(
        db.select(Movie).order_by(Movie.rating.desc())
    ).scalars().all()
    return render_template(
        "index.html",
        movies=movies
    )

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id: int):
    movie = db.session.execute(
        db.select(Movie).where(Movie.id == id)
    ).scalar_one()

    url = url_for('edit', id=id)

    form = UpdateRatingForm(
        data={
            'rating': movie.rating,
            'review': movie.review,
            'ranking': movie.ranking
        }
    )

    if form.validate_on_submit():
        movie.rating = form.rating.data
        movie.review = form.review.data
        movie.ranking = form.ranking.data
        db.session.commit()
        return redirect(url_for('home'))

    return render_template(
        "edit.html",
        form=form,
        url=url,
        movie=movie
    )

@app.route("/delete/<int:id>", methods=["GET"])
def delete(id: int):
    movie = db.session.execute(
        db.select(Movie).where(Movie.id == id)
    ).scalar_one()

    db.session.delete(movie)
    db.session.commit()
    return redirect(url_for('home'))

@app.route("/add", methods=["GET","POST"])
def add():
    form = UpdateTitleForm()

    if form.validate_on_submit():
        title = form.title.data

        header = {
            'accept': 'application/json',
            'Authorization': f'Bearer {ACCESS_TOKEN}'
        }

        params = {
            'include_adult': 'false',
            'language': 'en-US',
            'query': title
        }

        response = call_api(
            method="GET",
            url="https://api.themoviedb.org/3/search/movie",
            params=params,
            headers=header,
        )

        return render_template(
            "select.html",
            movies=response["results"]
        )


    return render_template(
        "add.html",
        form=form
    )

@app.route("/add/<int:id>", methods=["GET","POST"])
def add_movie(id: int):
    header = {
        'accept': 'application/json',
        'Authorization': f'Bearer {ACCESS_TOKEN}'
    }

    url = f'https://api.themoviedb.org/3/movie/{id}'

    # https://image.tmdb.org/t/p/w300/bV9qTVHTVf0gkW0j7p7M0ILD4pG.jpg
    response = call_api(
        method="GET",
        url=url,
        headers=header,
    )

    movie = Movie(
        title = response['original_title'],
        description = response['overview'],
        year = response['release_date'][0:4],
        img_url = f'https://image.tmdb.org/t/p/w300/{response["poster_path"]}',
    )

    db.session.add(movie)
    db.session.commit()
    return redirect(url_for('edit',id=movie.id))

@app.template_filter('datetime_format')
def datetime_format(value, format="%H:%M %d-%m-%y"):
    if value:
        value = datetime.strptime(value, "%Y-%m-%d")
        return value.strftime(format)
    return ""

if __name__ == '__main__':
    app.run(debug=True)
