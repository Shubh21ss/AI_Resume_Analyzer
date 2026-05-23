from textblob import TextBlob


def check_grammar(text):

    blob = TextBlob(text)

    corrected = str(blob.correct())

    errors = 0

    original_words = text.split()
    corrected_words = corrected.split()

    for o, c in zip(original_words, corrected_words):

        if o != c:
            errors += 1

    return {
        "errors": errors,
        "details": []
    }