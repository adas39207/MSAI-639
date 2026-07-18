import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Embedding, Flatten, Dot
import random
import gradio as gr

# =========================================================
# 1. Mock Data Setup (Simulating Database / Data Lake)
# =========================================================
movies_data = {
    'item_id': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    'title': ['The Matrix', 'Inception', 'Toy Story', 'Die Hard', 'Titanic',
              'Alien', 'The Notebook', 'Gladiator', 'Shrek', 'Interstellar'],
    'genres': ['Sci-Fi,Action', 'Sci-Fi,Action', 'Animation,Comedy', 'Action,Thriller', 'Romance,Drama',
               'Sci-Fi,Horror', 'Romance,Drama', 'Action,Drama', 'Animation,Comedy', 'Sci-Fi,Drama']
}
movies_df = pd.DataFrame(movies_data)

# User 999 is intentionally left out to simulate a new user (Cold Start)
interactions = {
    'user_id': [1, 1, 1, 2, 2, 3, 3, 3],
    'item_id': [0, 1, 9, 2, 8, 4, 6, 7],
    'rating': [5, 5, 4, 5, 4, 5, 4, 5]
}
interactions_df = pd.DataFrame(interactions)

num_users = 1000
num_items = len(movies_df)

# =========================================================
# 2. Train Deep Learning Collaborative Filtering Model
# =========================================================
embedding_size = 16

user_input = Input(shape=(1,), name='user_input')
user_emb = Embedding(input_dim=num_users, output_dim=embedding_size)(user_input)
user_vec = Flatten()(user_emb)

item_input = Input(shape=(1,), name='item_input')
item_emb = Embedding(input_dim=num_items, output_dim=embedding_size)(item_input)
item_vec = Flatten()(item_emb)

dot_product = Dot(axes=1)([user_vec, item_vec])
model = Model(inputs=[user_input, item_input], outputs=dot_product)
model.compile(optimizer='adam', loss='mean_squared_error')

# Train quietly in the background
model.fit(x=[interactions_df['user_id'], interactions_df['item_id']],
          y=interactions_df['rating'], epochs=5, verbose=0)


# =========================================================
# 3. Recommendation Strategies
# =========================================================
def content_based_fallback(preferred_genres):
    """Cold-start mitigation: Recommends movies based on text/genre overlap."""
    recommended = []
    for genre in preferred_genres:
        matches = movies_df[movies_df['genres'].str.contains(genre, case=False, na=False)]
        recommended.extend(matches.to_dict('records'))

    unique_recommendations = {v['item_id']: v for v in recommended}.values()
    if not unique_recommendations:
        return "I couldn't find anything matching those exact genres right now."

    final_picks = random.sample(list(unique_recommendations), min(3, len(unique_recommendations)))
    return "\n".join([f"🎥 **{m['title']}** *( {m['genres']} )*" for m in final_picks])


def collaborative_filtering_prediction(user_id):
    """Deep learning predictions for established users."""
    rated_items = interactions_df[interactions_df['user_id'] == user_id]['item_id'].values
    all_items = movies_df['item_id'].values
    unrated_items = np.setdiff1d(all_items, rated_items)

    user_array = np.array([user_id] * len(unrated_items))
    predictions = model.predict([user_array, unrated_items], verbose=0)

    predicted_ratings = list(zip(unrated_items, predictions.flatten()))
    predicted_ratings.sort(key=lambda x: x[1], reverse=True)

    top_3_ids = [item_id for item_id, rating in predicted_ratings[:3]]
    top_3_movies = movies_df[movies_df['item_id'].isin(top_3_ids)]

    return "\n".join([f"🍿 **{row['title']}** *( {row['genres']} )*" for _, row in top_3_movies.iterrows()])


# =========================================================
# 4. Gradio Chatbot Logic (State Management)
# =========================================================
def recommendation_agent(message, history):
    """
    Evaluates the state of the conversation by looking at the history.
    """
    # State 1: New session, expecting a User ID
    if len(history) == 0:
        try:
            current_user = int(message.strip())
            has_history = current_user in interactions_df['user_id'].values

            if has_history:
                recs = collaborative_filtering_prediction(current_user)
                return f"Welcome back, User {current_user}! Based on your watch history, here is what I recommend:\n\n{recs}\n\nLet me know if you want to watch any of these! (Clear chat to restart)."
            else:
                return f"Welcome to the platform! I see you are a new user (ID: {current_user}). I don't have any behavioral data for you yet.\n\nTo get started, please reply with 3 movie genres you enjoy (e.g., Sci-Fi, Action, Comedy)."
        except ValueError:
            return "Invalid input. Please enter a numeric User ID to begin."

    # State 2: System previously asked for genres (Cold-Start Mitigation)
    elif len(history) > 0 and "3 movie genres you enjoy" in history[-1][1]:
        preferred_genres = [g.strip() for g in message.split(',')]
        recs = content_based_fallback(preferred_genres)
        return f"Thanks! Based on your genre preferences, here is a curated list:\n\n{recs}\n\nEnjoy the movie! (Clear chat to restart)."

    # State 3: End of flow
    else:
        return "I've provided my top recommendations for now! Please click the 'Clear' button to start a new session with a different ID."


# =========================================================
# 5. Launch Gradio Interface
# =========================================================
demo = gr.ChatInterface(
    fn=recommendation_agent,
    title="🤖 Intelligent Recommendation Agent",
    description="Enter your **User ID** to get personalized movie recommendations. \n\n*(Try User ID `1` for an established user, or `999` for a brand new user).* ",
    examples=["1", "2", "999"]
)

if __name__ == "__main__":
    demo.launch()