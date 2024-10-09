import spacy
import pandas as pd
from spacy.matcher import Matcher

from emoticons import positive_emoticons, negative_emoticons


def analyze_sentiment(text):
    # Load spaCy's English model
    nlp = spacy.load('en_core_web_md')

    # Load positive and negative words from text files
    positive_words = pd.read_csv('positive-words.txt', header=None)
    negative_words = pd.read_csv('negative-words.txt', header=None)

    # Create a Matcher object
    matcher = Matcher(nlp.vocab)

    # Create patterns for positive and negative emoticons
    positive_patterns = [[{"TEXT": emoticon}] for emoticon in positive_emoticons]
    negative_patterns = [[{"TEXT": emoticon}] for emoticon in negative_emoticons]

    # Add patterns to the matcher
    matcher.add("POSITIVE_EMOTICONS", positive_patterns)
    matcher.add("NEGATIVE_EMOTICONS", negative_patterns)

    # Process the original text with spaCy
    doc = nlp(text)

    # Remove stop words, punctuation, and lemmatize
    filtered_tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]

    # Rebuild the filtered text
    filtered_text = ' '.join(filtered_tokens)

    # Create a new doc from the filtered text
    filtered_doc = nlp(filtered_text)

    # Function to check negation for each token
    def check_negation(filtered_doc, original_doc):
        checked_tokens = set()
        negation_results = []

        for token in filtered_doc:
            negated = False
            for original_token in original_doc:
                if (token.text.lower() == original_token.lemma_.lower() and
                        original_token.text not in checked_tokens):  # Match on lemma
                    for child in original_token.children:
                        if child.dep_ == 'neg':  # Negation found
                            negated = True
                            break
                    if original_token.dep_ in {'amod', 'acomp', 'attr'}:  # Modifier or complement
                        for sibling in original_token.head.children:
                            if sibling.dep_ == 'neg':
                                negated = True
                                break
                    checked_tokens.add(original_token.text)
                    if negated:
                        break
            negation_results.append((token.text, negated))

        return negation_results

    # Perform the negation check
    tokens_negation = check_negation(filtered_doc, doc)

    # Function to find aspects (nouns) and associated sentiment words
    def get_aspect_sentiments(doc, filtered_tokens, tokens_negation, positive_words, negative_words):
        positive_score = 0
        negative_score = 0
        aspect_sentiments = []
        negation_map = {text: negated for text, negated in tokens_negation}

        # Add emoticon sentiment score calculation
        matches = matcher(doc)
        for match_id, start, end in matches:
            if match_id == nlp.vocab["POSITIVE_EMOTICONS"]:
                positive_score += 1
            elif match_id == nlp.vocab["NEGATIVE_EMOTICONS"]:
                negative_score += 1

        for token in doc:
            if token.lemma_ in filtered_tokens:
                # Check if token is in positive or negative word lists
                if token.lemma_ in positive_words[0].values or token.lemma_ in negative_words[0].values:
                    sentiment = token.lemma_
                    is_positive = sentiment in positive_words[0].values  # Check if the sentiment is positive

                    # Check for negation
                    if negation_map.get(token.text, False):
                        is_positive = not is_positive  # Negate the sentiment if negated

                    # Update scores based on sentiment
                    if is_positive:
                        positive_score += 1
                    else:
                        negative_score += 1

                    # Find the associated aspect (nouns) with compound handling
                    for child in token.head.children:
                        if child.dep_ in {'nsubj', 'dobj', 'attr'} and child.pos_ == 'NOUN':
                            # Start with the base noun (aspect)
                            aspect = child.text

                            # Check if the noun has any compound modifiers
                            compounds = [comp.text for comp in child.children if comp.dep_ == 'compound']
                            if compounds:
                                aspect = ' '.join(compounds + [aspect])  # Combine compounds with the main noun

                            # Append aspect and positivity as boolean
                            aspect_sentiments.append((aspect, is_positive))

        return aspect_sentiments, positive_score, negative_score

    # Perform aspect-based sentiment analysis
    aspect_sentiments = get_aspect_sentiments(doc, filtered_tokens, tokens_negation, positive_words, negative_words)

    # Output the results
    return aspect_sentiments


# Example usage


text = ":D"
# print(f"\nAnalyzing sentiment for review {i + 1}:\n")
aspect_sentiments = analyze_sentiment(text)
print("Aspect : isPositive", aspect_sentiments[0])  # Print aspects with their positivity
print("Positive Score:", aspect_sentiments[1])  # Print the positive score
print("Negative Score:", aspect_sentiments[2])  # Print the negative score
