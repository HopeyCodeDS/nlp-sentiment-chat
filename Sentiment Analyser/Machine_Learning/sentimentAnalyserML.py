import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, f1_score, classification_report
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder
from textblob import TextBlob


class SentimentAnalyzer:
    def __init__(self, file_path, num_aspects=5):
        self.file_path = file_path
        self.num_aspects = num_aspects
        self.data = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.lda = None
        self.aspect_words = None
        self.sentiment_pipeline = None
        self.label_encoder = None

    def load_data(self):
        """Load the dataset and inspect the structure."""
        self.data = pd.read_csv(self.file_path, delimiter=',')
        print("Data head:", self.data.head())
        print("Data info:", self.data.info())

    def preprocess_data(self):
        """Fill missing values and transform text using TF-IDF for topic modeling."""
        self.data['reviewBody'] = self.data['reviewBody'].fillna('')
        self.tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(self.data['reviewBody'])

    def perform_topic_modeling(self):
        """Apply Latent Dirichlet Allocation for topic modeling to identify aspects."""
        self.lda = LatentDirichletAllocation(n_components=self.num_aspects, random_state=42)
        self.lda.fit(self.tfidf_matrix)

        self.aspect_words = {}
        for i, topic in enumerate(self.lda.components_):
            words = [self.tfidf_vectorizer.get_feature_names()[index] for index in topic.argsort()[-10:]]
            self.aspect_words[f'Aspect {i + 1}'] = words
        print("Aspect Words:", self.aspect_words)

    def get_sentiment(self, text):
        """Generate initial sentiment labels using TextBlob."""
        analysis = TextBlob(text)
        if analysis.sentiment.polarity > 0:
            return 'positive'
        elif analysis.sentiment.polarity < 0:
            return 'negative'
        else:
            return 'neutral'

    def add_sentiment_labels(self):
        """Add sentiment labels to the data using TextBlob."""
        self.data['Sentiment'] = self.data['reviewBody'].apply(self.get_sentiment)
        print("Sentiment Labels:", self.data[['reviewBody', 'Sentiment']].head(20))

    def train_sentiment_classifier(self):
        """Encode labels, split the data, and train a Naive Bayes sentiment classifier."""
        self.label_encoder = LabelEncoder()
        self.data['Sentiment'] = self.label_encoder.fit_transform(self.data['Sentiment'])

        X_train, X_test, y_train, y_test = train_test_split(
            self.data['reviewBody'], self.data['Sentiment'], test_size=0.2, random_state=42)

        self.sentiment_pipeline = Pipeline([
            ('vectorizer', CountVectorizer(stop_words='english')),
            ('classifier', MultinomialNB())
        ])

        self.sentiment_pipeline.fit(X_train, y_train)

        y_pred = self.sentiment_pipeline.predict(X_test)
        print("Accuracy:", accuracy_score(y_test, y_pred))
        print("F1 Score:", f1_score(y_test, y_pred, average='weighted'))
        print(classification_report(y_test, y_pred, target_names=self.label_encoder.classes_))

    def predict_aspects_and_sentiment(self, text):
        """Predict the primary aspect and sentiment for a given text."""
        transformed_text = self.tfidf_vectorizer.transform([text])
        topic_distribution = self.lda.transform(transformed_text)
        primary_aspect = topic_distribution.argmax()
        aspect = f'Aspect {primary_aspect + 1}'

        sentiment = self.sentiment_pipeline.predict([text])
        sentiment_label = self.label_encoder.inverse_transform(sentiment)[0]

        return aspect, sentiment_label

    def analyze(self):
        """Complete analysis workflow from loading data to predicting aspects and sentiment."""
        # Load and preprocess data
        self.load_data()
        self.preprocess_data()

        # Perform topic modeling to identify aspects
        self.perform_topic_modeling()

        # Add sentiment labels and train classifier
        self.add_sentiment_labels()
        self.train_sentiment_classifier()

        # Predict aspects and sentiment for all reviews
        self.data['Predicted Aspect & Sentiment'] = self.data['reviewBody'].apply(
            lambda text: self.predict_aspects_and_sentiment(text))

        print(self.data[['reviewBody', 'Predicted Aspect & Sentiment']].head())


# Example usage
if __name__ == "__main__":
    file_path = '../SentimentAssignmentReviewCorpus.csv'
    analyzer = SentimentAnalyzer(file_path)
    analyzer.analyze()

"""
Explanation

    Functions:
        load_data(): Loads and inspects data.
        preprocess_data(): Handles missing values and vectorizes text for topic modeling.
        perform_topic_modeling(): Identifies aspects (topics) within reviews using LDA.
        get_sentiment(): Labels sentiment as positive, neutral, or negative.
        add_sentiment_labels(): Applies initial sentiment labeling using TextBlob.
        train_sentiment_classifier(): Trains a Naive Bayes classifier on labeled sentiment data.
        predict_aspects_and_sentiment(): Predicts the primary aspect and sentiment for a given text.

    Main Process:
        Loads and preprocesses the data.
        Identifies aspects through LDA.
        Labels and trains sentiment classification.
        Predicts aspect and sentiment for each review.

"""