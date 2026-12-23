from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return(render_template("index.html"))

@app.route('/projects/data')
def datascience():
    projects = [
        {
            'topic': 'KNN | Decision Trees | Python',
            'title': "Identifying Factors that affect an Ebay Auction's Competitiveness",
            'subtitle': (
                "This project analyzed eBay auction data to predict whether listings would be competitive "
                "using K-Nearest Neighbors (KNN), and Decision Tree models.<br><br>"
                "The KNN model (K=15, 5-fold cross-validation) achieved 65.9% accuracy, while the Decision Tree "
                "(pruned using GridSearchCV) achieved ~71% accuracy on both training and test sets. "
                "Key predictors included opening price and seller rating, with low opening prices (<$3.60) and "
                "high seller ratings increasing competitiveness."
            ),
            'link': 'https://drive.google.com/file/d/1hrJmeCqfXRfiklkh5_9xh37pEchJ6qtR/view?usp=sharing'
        },
        {
            'topic': 'Linear Regression | R',
            'title': 'Constructing a Model to Predict Video Game Sales',
            'subtitle': 'This dataset has information like the sales and playtime of video games that were released between 2004 and 2010. The project modelled the factors that influence video game sales. Remedial measures were considered. ',
            'link': 'https://drive.google.com/file/d/1pqRce6UJN-hYPaUcEfXN7992nLzvFveB/view?usp=sharing'
        },
        {
            'topic': 'Logistic Regression | R',
            'title': 'What Factors predict Credit Status?',
            'subtitle': 'In this project, we used multiple logistic regression to predict the credit status of an individual, which is a multimonial categorical variable. Various models were compared and remedial measures were considered. ',
            'link': 'https://drive.google.com/file/d/1Tx4tjKsiXQ79JsNwZTsw3FhrJcNIissD/view?usp=sharing'
        },
        {
            'topic': 'Random Forest | R',
            'title': 'Identifying Celestial Bodies based on Data',
            'subtitle': 'Using Random forest, I created a model that predicts whether an object observed by a telescope is a star, galaxy or pulsar. Based on the training data, our model achieved a 97.3% accuracy. ',
            'link': '/celestial'
        }
    ]

    return(render_template("projects.html", 
                           projects = projects))

@app.route('/projects/webdev')
def webdev():
    projects = [
        {
            'topic': 'Flask | Firebase | JavaScript',
            'title': 'WC26 Arena',
            'subtitle': (
                "A crowd-sourced ranking of every player at the 2026 World Cup. You're shown two players, you pick "
                "the better one, and each vote updates their Elo ratings on a live leaderboard.<br><br>"
                "It covers 1,243 players from 48 nations, with fixtures, a knockout bracket, a Best XI and a "
                "Higher or Lower game."
            ),
            'link': 'https://wc26arena.com',
            'link_text': 'Visit Site'
        },
        {
            'topic': 'React | TypeScript | Supabase | AI Agents',
            'title': 'Market Congress',
            'subtitle': (
                "An AI legislature that predicts stock moves. Eleven representatives, five senators, a President and "
                "a Chief Justice debate each prediction as a bill, and only the ones that survive get published.<br><br>"
                "The site shows how every seat voted, round by round, with the case and evidence behind each bill. "
                "For research and education only, not investment advice."
            ),
            'link': 'https://sdanish.com/market-congress',
            'link_text': 'Visit Site'
        }
    ]

    return(render_template("webdev.html",
                           projects = projects))

@app.route("/celestial")
def celestial():
    return(render_template("celestial_body.html"))


@app.route("/experience")
def experience():
    return(render_template("experience.html"))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0", port=5000
        #debug = True
    )
