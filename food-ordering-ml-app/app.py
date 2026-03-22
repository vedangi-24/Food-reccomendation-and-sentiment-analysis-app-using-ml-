from flask import Flask, render_template, jsonify, request
import pandas as pd
import numpy as np
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import json

app = Flask(__name__)

DATA_PATH = 'dataset/reviews.csv'

# Global models
food_df = None
analyzer = SentimentIntensityAnalyzer()

def load_data():
    global food_df
    if not os.path.exists(DATA_PATH):
        print("Dataset missing - generating new one!")
        generate_dataset()
    df = pd.read_csv(DATA_PATH).drop_duplicates('food_id')
    food_df = df
    print("Data loaded:", len(food_df), "unique foods")

def generate_dataset():
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    
    food_data = [
        ('Chicken Rolls 🔥', 'Starters'),
        ('Buffalo Wings 🌶️', 'Starters'),
        ('Onion Pakora 🧅', 'Starters'),
        ('Veg Vada Pav 🌮', 'Fast Food'),
        ('Onion Rings 🍟', 'Starters'),
        ('Chicken Tikka Dry 🍗', 'Starters'),
        ('Fish Fingers 🐟', 'Starters'),
        ('Burger Delight 🍔', 'Fast Food'),
        ('Pepperoni Pizza 🍕', 'Fast Food'),
        ('Chicken Noodles 🍜', 'Fast Food'),
        ('Veg Ramen 🍜', 'Fast Food'),
        ('Shawarma Roll 🌯', 'Fast Food'),
        ('Chicken 65 🌶️', 'Starters'),
        ('Dal Tadka 🫘', 'Main Course'),
        # Starters 🧞
        ('Chicken 65 🌶️', 'Starters'),
        ('Aloo Tikki 🥔', 'Starters'),
        ('Seekh Kebab 🍢', 'Starters'),
        ('Fish Pakora 🐟', 'Starters'),
        ('Paneer Tikka 🧀', 'Starters'),
        ('Veg Manchurian 🥟', 'Starters'),
        # **NEW FAST FOOD** 🍔🍕
        ('Burger Delight 🍔', 'Fast Food'),
        ('Pepperoni Pizza 🍕', 'Fast Food'),
        ('Chicken Noodles 🍜', 'Fast Food'),
        ('Veg Ramen 🍜', 'Fast Food'),
        ('Shawarma Roll 🌯', 'Fast Food'),
        # Main Course 🍛
        ('Dal Tadka 🫘', 'Main Course'),
        ('Chicken 65 🌶️', 'Starters'),
        ('Aloo Tikki 🥔', 'Starters'),
        ('Seekh Kebab 🍢', 'Starters'),
        ('Fish Pakora 🐟', 'Starters'),
        ('Paneer Tikka 🧀', 'Starters'),
        ('Veg Manchurian 🥟', 'Starters'),
        ('Dal Tadka 🫘', 'Main Course'),
        ('Palak Paneer 🥬', 'Main Course'),
        ('Butter Chicken 🧈', 'Main Course'),
        ('Prawn Masala 🦐', 'Main Course'),
        ('Biryani 🍛', 'Main Course'),
        ('Rogan Josh 🥩', 'Main Course'),
        ('Pasta Alfredo 🍝', 'Main Course'),
        ('Grilled Salmon 🐟', 'Main Course'),
        ('Steak 🥩', 'Main Course'),
        ('Falafel Bowl 🌯', 'Main Course'),
        ('Veggie Curry 🥦', 'Main Course'),
        ('Thai Curry 🥬', 'Main Course'),
        ('Gulab Jamun 🍮', 'Desserts'),
        ('Rasmalai 🥛', 'Desserts'),
        ('Ice Cream 🍦', 'Desserts'),
        ('Brownie 🍫', 'Desserts'),
        ('Tiramisu ☕', 'Desserts'),
        ('Fruit Salad 🍓', 'Desserts'),
        ('Lassi 🥛', 'Drinks'),
        ('Mango Shake 🥭', 'Drinks'),
        ('Iced Tea 🍹', 'Drinks'),
        ('Fresh Lime 🍋', 'Drinks'),
        ('Coconut Water 🥥', 'Drinks'),
        ('Mocktail 🍹', 'Drinks')
    ]
    
    data = []
    summaries = ['Delicious!', 'Amazing!', 'Perfect!', 'Average', 'Good', 'Great!', 'Yummy']
    
    for food_idx, (food_name, category) in enumerate(food_data * 400):  
        food_id = food_idx % len(food_data)
        summary = np.random.choice(summaries)
        review = f"This {food_name.lower()} is {summary.lower()}. Excellent taste!"
        rating = round(np.random.normal(4.2, 0.8), 1)
        rating = max(1.0, min(5.0, rating))
        
        vader_score = analyzer.polarity_scores(review)['compound']
        
        data.append({
            'food_id': food_id,
            'food_name': f"{food_name} ⭐⭐⭐⭐⭐",
            'summary': summary,
            'reviewText': review,
            'rating': rating,
            'sentiment_vader': vader_score,
            'sentiment_blob': vader_score,
            'category': category,
            'price': round(np.random.uniform(80, 650), 2),
            'image': f"https://via.placeholder.com/300x200/ff6b35/white?text={food_name[:4].upper()}"
        })
    
    df = pd.DataFrame(data[:10000])
    df.to_csv(DATA_PATH, index=False)
    print(f"✅ Generated 10000 reviews, {len(food_data)} unique foods!")

load_data()

@app.route('/')
def index():
    top_foods = food_df.sample(n=12, random_state=42).to_dict('records')
    stats = {
        'total_foods': len(food_df),
        'avg_rating': food_df['rating'].mean(),
        'categories': food_df['category'].value_counts().to_dict()
    }
    return render_template('index.html', top_foods=top_foods, stats=stats)

@app.route('/api/foods')
def get_foods():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    start = (page - 1) * per_page
    category = request.args.get('category', '')
    
    filtered = food_df.copy()

    if category and category != '':
        # Exact category match + keyword match for better results
        cat_lower = category.lower().strip()
        mask_category = filtered['category'].str.strip().str.lower() == cat_lower
        mask_keywords = filtered['food_name'].str.contains('|'.join(category.split('|')), case=False, na=False, regex=True)
        mask = mask_category | mask_keywords
        filtered = filtered[mask]
        print(f"DEBUG FILTER: category='{category}' -> {len(filtered)} items")

    
    foods = filtered.iloc[start:start + per_page].to_dict('records')
    return jsonify({'foods': foods, 'total': len(filtered), 'page': page, 'has_more': start + per_page < len(filtered)})

@app.route('/api/recommend/<int:food_id>')
def recommend(food_id):
    idx = food_df[food_df['food_id'] == food_id].index[0]
    # Simple random recs for demo
    rec_ids = np.random.choice(food_df['food_id'], 5, replace=False)
    recs = food_df[food_df['food_id'].isin(rec_ids)].to_dict('records')
    return jsonify(recs)

@app.route('/api/sentiment/<int:food_id>')
def sentiment(food_id):
    reviews = food_df[food_df['food_id'] == food_id]['reviewText'].head(5).tolist()
    sentiments = [{'review': r[:100], 'score': analyzer.polarity_scores(r)['compound']} for r in reviews]
    return jsonify(sentiments)

@app.route('/api/cart', methods=['POST'])
def cart_add():
    return jsonify({'status': 'added'})

@app.route('/api/mood-foods/<mood>')
def get_mood_foods(mood):
    print(f"=== LOADING MOOD: {mood} ===")
    
    with open('dataset/mood_food_map.json') as f:
        mood_map = json.load(f)
    
    mood_keywords = [k.lower().strip(' ⭐⭐⭐⭐⭐') for k in mood_map.get(mood, [])]
    print(f"Mood keywords: {mood_keywords}")
    
    def matches_mood(name):
        name_lower = name.lower().strip(' ⭐⭐⭐⭐⭐')
        match = any(kw in name_lower for kw in mood_keywords)
        print(f"  '{name_lower}' -> {match}")
        return match
    
    mood_foods = food_df[food_df['food_name'].apply(matches_mood)].head(8)
    print(f"FOUND {len(mood_foods)} foods: {list(mood_foods['food_name'])}")
    
    return jsonify(mood_foods.to_dict('records'))

@app.route('/mood/')
def mood_page():
    return render_template('mood.html')

@app.route('/mood/<mood>')
def mood_result(mood):
    return render_template('mood.html', mood=mood)

@app.route('/cart')
def cart():
    return render_template('cart.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)

