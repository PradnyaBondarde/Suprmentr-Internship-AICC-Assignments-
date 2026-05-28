# NLP Mini App: Keyword Extractor using TF-IDF

from sklearn.feature_extraction.text import TfidfVectorizer

# Sample text (you can change this)
text = """
Artificial Intelligence is transforming industries by enabling machines to learn from data.
Machine learning and deep learning are subsets of AI that are widely used in real-world applications.
"""

# Convert text into TF-IDF features
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform([text])

# Get feature names and scores
feature_names = vectorizer.get_feature_names_out()
scores = tfidf_matrix.toarray()[0]

# Combine words with scores
word_scores = list(zip(feature_names, scores))

# Sort by score (descending)
sorted_words = sorted(word_scores, key=lambda x: x[1], reverse=True)

# Extract top 5 keywords
top_keywords = sorted_words[:5]

print("Top Keywords:")
for word, score in top_keywords:
    print(f"{word} ({score:.3f})")