from flask import Flask, render_template
from flask_flatpages import FlatPages

DEBUG = True
FLATPAGES_ROOT = 'articles'
FLATPAGES_AUTO_RELOAD = DEBUG
FLATPAGES_EXTENSION = '.md'


app = Flask(__name__)
app.config.from_object(__name__)
flatpages = FlatPages(app)


@app.route('/')
def home():
    # Articles are pages with a publication date
    published_articles = (p for p in flatpages if 'published' in p.meta)
    print(published_articles)
    # Show the 10 most recent articles, most recent first.
    # latest = sorted(articles, reverse=True, key=lambda p: p.meta['published'])
    return render_template('home.html', articles=published_articles)


@app.route('/articles/<name>')
def articles(name):
    post = flatpages.get_or_404(name)
    return render_template('blog_post.html', post=post)


if __name__ == "__main__":
    app.run(debug=True)
