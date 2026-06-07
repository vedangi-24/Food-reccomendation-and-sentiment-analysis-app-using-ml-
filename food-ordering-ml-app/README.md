# 🍔 Food Ordering Website with ML Recommendations & Sentiment Analysis 

Built using Flask, Machine Learning, NLP, TF-IDF Recommendation Engine, and Sentiment Analysis on Amazon Food Reviews.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit-learn-yellow.svg)](https://scikit-learn.org/)
[![Plotly](https://img.shields.io/badge/Plotly-interactive-orange.svg)](https://plotly.com/)

## 🌮 Overview
Interactive food ordering app with **content-based recommendations** and **sentiment analysis** on 100k+ Amazon food reviews from Kaggle.

**Features:**
- 🍕 Browse food categories (Pizza, Burger, Sushi, etc.) with images & ratings
- 🤖 **ML Recommendations**: Content-based (TF-IDF + cosine similarity on review text + ratings)
- 😊 **Sentiment Analysis**: VADER/TextBlob on reviews (positive/negative/neutral stars)
- 📊 Interactive charts: Top foods, sentiment distribution, recommendation similarity
- 🛒 Add to cart, order summary
- 🎨 Foodie theme: Warm colors, emojis, smooth animations, responsive

**Dataset**: Amazon Fine Food Reviews (Kaggle) - 500k reviews → sampled to 10k for speed.

## 📸 Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Recommendations

![Recommendations](screenshots/recommendations.png)

### Sentiment Analysis

![Sentiment Analysis](screenshots/sentiment.png)

### Cart

![Cart](screenshots/cart.png)

## 📊 Project Results

* Processed 10,000+ Amazon food reviews
* Built a content-based recommendation engine using TF-IDF and cosine similarity
* Implemented sentiment analysis using VADER and TextBlob
* Generated personalized food recommendations based on review similarity
* Interactive visualizations using Plotly
* Full-stack application built with Flask, HTML, CSS, and JavaScript

## 🚀 Quick Start
```bash
cd food-ordering-ml-app
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000/ 

Auto-downloads dataset on first run!

## 🛠 Tech Stack
- **Backend**: Flask + scikit-learn (TF-IDF/CosineSim), VADER/TextBlob (sentiment)
- **Frontend**: HTML5 + TailwindCSS/JS + Plotly (interactive viz)
- **ML**: Content-based recs (review text similarity), sentiment polarity scores
- **Data**: Amazon food reviews CSV (productId, summary, reviewText, rating)

## ✨ Key Pages
1. **Home** 🍽️ - Food menu grid, search bar, top recs
2. **Recommendations** 🎯 - \"You might like\" based on selected food/review similarity
3. **Sentiment** 📈 - Review clouds, polarity charts, star ratings viz
4. **Cart** 🛒 - Order summary, total, checkout

## 📁 File Structure
```
food-ordering-ml-app/
├── app.py
├── requirements.txt
├── dataset/
│   └── reviews.csv
├── screenshots/
│   ├── home.png
│   ├── recommendations.png
│   ├── sentiment.png
│   └── cart.png
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── tests/
│   └── test_app.py
├── Dockerfile
└── README.md         # This!
```

## 🤖 ML Details
**Content-Based Recs**:
- TF-IDF on reviewText + summary
- Cosine similarity → top 5 matches
- Filter by category/rating >4 stars

**Sentiment Analysis**:
- VADER compound score: >0.05 positive, <-0.05 negative
- TextBlob polarity
- Visualize as bar charts / word clouds

## 🐳 Docker
```bash
docker build -t food-ml-app .
docker run -p 5000:5000 food-ml-app
```

## 📊 API Endpoints
| / | Home dashboard |
| /recommend/{food_id} | Get similar foods JSON |
| /sentiment/{food_id} | Review sentiments |
| /foods | All foods list |

## 🎉 Contributing
Fork → branch → PR!

**License**: MIT

