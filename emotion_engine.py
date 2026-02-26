
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_text_emotion(text):
    scores = analyzer.polarity_scores(text)
    compound = scores["compound"]
    
    if compound >= 0.5:
        emotion = "Very Positive"
    elif compound > 0.1:
        emotion = "Positive"
    elif compound <= -0.5:
        emotion = "Highly Stressed"
    elif compound < -0.1:
        emotion = "Negative"
    else:
        emotion = "Neutral"
        
    return emotion, compound
