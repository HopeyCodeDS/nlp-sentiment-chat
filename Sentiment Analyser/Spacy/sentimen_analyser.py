import spacy
import pandas as pd
from spacy.matcher import Matcher


from emoticons import positive_emoticons, negative_emoticons


def analyze_sentiment(text):
    def remove_replacement_char_from_doc(text):
        doc = nlp(text)

        # Rebuild the text excluding the � character
        filtered_tokens = [token.text for token in doc if token.text != '�']

        # Join filtered tokens to form the modified text
        filtered_text = " ".join(filtered_tokens)

        # Re-process the text to create a new doc without �
        new_doc = nlp(filtered_text)

        return new_doc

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

    # Process the original text with spaCy without �


    doc = remove_replacement_char_from_doc(text)


    # Remove stop words, punctuation, and lemmatize
    filtered_tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and token.text != '�']

    # # Rebuild the filtered text
    # filtered_text = ' '.join(filtered_tokens)
    #
    # # Create a new doc from the filtered text
    # filtered_doc = nlp(filtered_text)

    # Function to check negation for each token

    def check_negation(filtered_tokens, original_doc):
        checked_tokens = set()
        negation_results = []

        # List of extra negation words to check
        negation_words = {"no", "not", "never", "none", "nobody", "neither", "hardly", "barely", "scarcely"}

        for token in original_doc:
            negated = False

            # Check if the token is one of the filtered tokens (match on lemma)
            if token.lemma_ in filtered_tokens:

                # Check for negation directly on the token or its children
                for child in token.children:
                    if child.dep_ == 'neg' or child.text.lower() in negation_words:
                        negated = True
                        break

                # Check for indirect negation if the token is an adjective (amod)
                if token.dep_ == 'amod':  # Adjectival modifier (e.g., "free" modifying "gift")
                    head = token.head  # The noun it modifies, e.g., "gift"
                    for ancestor in head.ancestors:  # Traverse back to check the verb governing the noun
                        if ancestor.pos_ == 'VERB':
                            for verb_child in ancestor.children:
                                if verb_child.dep_ == 'neg' or verb_child.text.lower() in negation_words:
                                    negated = True
                                    break

                # Handle "no + noun" constructions (e.g., "no time")
                if token.pos_ == 'NOUN':
                    for left in token.lefts:
                        if left.text.lower() in negation_words:
                            negated = True
                            break

                checked_tokens.add(token.text)
                negation_results.append((token.text, negated))

        return negation_results
    # Perform the negation check
    tokens_negation = check_negation(filtered_tokens, doc)

    # Function to find aspects (nouns) and associated sentiment words
    def get_aspect_sentiments(doc, filtered_tokens, tokens_negation, positive_words, negative_words):
        positive_score = 0
        negative_score = 0
        aspect_sentiments = []
        negation_map = {text: negated for text, negated in tokens_negation}

        # Add emoticon sentiment score calculation (if applicable)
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

                    # Handle adjectives linked to nouns via prepositions (e.g., "Great for small kitchens")
                        # Handle adjectives linked to nouns
                    if token.pos_ == 'ADJ':
                            # Check for prepositions like 'for'
                            for child in token.children:
                                if child.dep_ == 'prep' and child.pos_ == 'ADP':
                                    # Find the noun following the preposition (e.g., "Great for small kitchens")
                                    for prep_obj in child.children:
                                        if prep_obj.pos_ == 'NOUN':
                                            aspect = prep_obj.text

                                            # Check for compounds (e.g., "small kitchens")
                                            compounds = [comp.text for comp in prep_obj.children if
                                                         comp.dep_ == 'compound']
                                            if compounds:
                                                aspect = ' '.join(
                                                    compounds + [aspect])  # Combine compounds with the main noun

                                            # Add the aspect and its sentiment
                                            aspect_sentiments.append((aspect, is_positive))
                                            break
                                    continue  # Skip further checks if we've already found an aspect

                            # Handle direct noun-adjective relation
                            if token.head.pos_ == 'NOUN':
                                aspect = token.head.text

                                # Check if the noun has any compound modifiers
                                compounds = [comp.text for comp in token.head.children if comp.dep_ == 'compound']
                                if compounds:
                                    aspect = ' '.join(compounds + [aspect])  # Join compound modifiers with the noun

                                # Add the aspect and its sentiment
                                aspect_sentiments.append((aspect, is_positive))

                            elif token.head.pos_ == 'AUX':  # Look for auxiliary verb
                                # Look for a noun connected to the verb
                                for child in token.head.children:
                                    if child.dep_ in {'nsubj', 'dobj', 'attr'} and child.pos_ == 'NOUN':
                                        aspect = child.text

                                        # Check if the noun has any compound modifiers
                                        compounds = [comp.text for comp in child.children if comp.dep_ == 'compound']
                                        if compounds:
                                            aspect = ' '.join(compounds + [aspect])

                                        aspect_sentiments.append((aspect, is_positive))

                    elif token.pos_ == 'VERB':
                        # Look for direct objects (dobj) associated with the verb
                        direct_objects = [w for w in token.children if w.dep_ == 'dobj' and w.pos_ == 'NOUN']
                        for dobj in direct_objects:
                            # Start with the base noun (direct object)
                            aspect = dobj.text

                            # Check for compounds (e.g., "wheel spinning thing")
                            compounds = [comp.text for comp in dobj.children if comp.dep_ == 'compound']



                            # Combine compound nouns and adjectives with the aspect
                            if compounds:
                                aspect = ' '.join(compounds + [aspect]) # Combine into a single aspect string

                            aspect_sentiments.append((aspect, is_positive))  # Append the noun direct object and its sentiment


                # Handle "too" used with adjectives => negative sentiment
                    else:
                        if token.pos_ == 'ADJ':
                            if "too" in [t.text.lower() for t in token.children]:
                                if not negation_map.get(token.text):
                                    negative_score += 1  # Treat "too" with adjectives negatively
                                else:
                                    positive_score += 1  # Treat "too" with adjectives positively
                                # Find associated aspect (nouns)
                                for child in token.head.children:
                                    if child.dep_ in {'nsubj', 'dobj', 'attr'} and child.pos_ == 'NOUN':
                                        aspect = child.text
                                        compounds = [comp.text for comp in child.children if comp.dep_ == 'compound']
                                        if compounds:
                                            aspect = ' '.join(compounds + [aspect])
                                        aspect_sentiments.append((aspect, not negation_map.get(token.text)))

        return aspect_sentiments, positive_score, negative_score

    # Perform aspect-based sentiment analysis
    aspect_sentiments = get_aspect_sentiments(doc, filtered_tokens, tokens_negation, positive_words, negative_words)

    # Output the results
    return aspect_sentiments


# #
# df = pd.read_csv('../SentimentAssignmentReviewCorpus.csv')
# # Analyze reviews from index 10 to 19
# for i in range(50, 60):  # This will get the next 10 reviews
#     text = df['reviewBody'][i]
#     if isinstance(text, str) and text.strip():
#         print("____________")
#
#         print(text)
#
#         # Analyzing sentiment for the current review
#     # text = "Excellent quality. Easily on-par with much more expensive batery life, and in some cases much better. This is my second W&W strap and it won’t be my last."
#         aspect_sentiments = analyze_sentiment(text)
#
#             # Print results
#         print("Aspect : isPositive", aspect_sentiments[0])  # Print aspects with their positivity
#         print("Positive Score:", aspect_sentiments[1])  # Print the positive score
#         print("Negative Score:", aspect_sentiments[2])  # Print the negative score
#

text = "It is perfect for small kitchens"
aspect_sentiments = analyze_sentiment(text)
#
# Print results
print("Aspect : isPositive", aspect_sentiments[0])  # Print aspects with their positivity
print("Positive Score:", aspect_sentiments[1])  # Print the positive score
print("Negative Score:", aspect_sentiments[2])  # Print the negative score
