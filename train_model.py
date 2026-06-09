import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import os
import scipy.sparse

print("Loading dataset...")
df = pd.read_csv('dataset/job_dataset.csv')

print("Training TF-IDF Vectorizer on 100,000 rows...")
corpus = df['description'] + " " + df['skills']

vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
dataset_vectors = vectorizer.fit_transform(corpus)

print("Saving model and precomputed vectors to model.pkl...")
with open('model.pkl', 'wb') as f:
    pickle.dump({
        'vectorizer': vectorizer,
        'dataset': df,
        'dataset_vectors': dataset_vectors
    }, f)

print("Training complete! Model saved successfully.")
