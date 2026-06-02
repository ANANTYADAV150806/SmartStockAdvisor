from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis"
)

def analyze_news(news_list):

    results = []

    for news in news_list:

        result = classifier(news)

        results.append(result)

    return results
