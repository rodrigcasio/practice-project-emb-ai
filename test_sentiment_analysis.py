import unittest
from SentimentAnalysis.sentiment_analysis import sentiment_analyzer

class TestSentimentAnalyser(unittest.TestCase):
    def test_sentiment_analyzer(self):
        result_1 = sentiment_analyzer("I love working with Python") 
        self.assertEqual(result_1['label'], "SENT_POSITIVE")    # first test (positive sentiment)

        result_2 = sentiment_analyzer("I hate working with Python") 
        self.assertEqual(result_2['label'],"SENT_NEGATIVE") # second test (negative sentiment)

        result_3 = sentiment_analyzer("I am neutral on Python") 
        self.assertEqual(result_3['label'], "SENT_NEUTRAL") # third test (neutral sentiment)


unittest.main()
