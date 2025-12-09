"""
Creation of a sentiment analysis application using Watson NLP Library
This only works within the Skills Network Lab for having access of Watson NLP Library
"""
import requests, json

def sentiment_analyzer(text_to_analyze):
    """
    This function needs to send a POST request to the relevant model with the required
    text and the model will send the appropriate response. Uses the Watson NLP BERT Sentiment Analysis function
    """
    url = "https://sn-watson-sentiment-bert.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/SentimentPredict"   # url of the sentiment analysis service
    header = { "grpc-metadata-mm-model-id": "sentiment_aggregated-bert-workflow_lang_multi_stock"}                      # custom header specifying the model ID for the sentiment analysis service
    myobject = { "raw_document": { "text": text_to_analyze } }   # constructing the request payload in the expected format

    response = requests.post(url, json = myobject, headers=header)  # sending a POST request to the sentiment analysis API
    
    formatted_response = json.loads(response.text)   # parsing the JSON response from the API
    print('response formatted.')

    if response.status_code == 200:
        label = formatted_response['documentSentiment']['label'] # extracting the sentiment 'label' and 'score' from the formatted response
        score = formatted_response['documentSentiment']['score']
    elif response.status_code == 500:
        label = None
        score = None
    
    filtered_response = { "label": label, "score": score }
    
    return filtered_response    # returning a dict containing sentiment analysis results of label and score

# this only works within the Skils Network Lab to use the Watson NLP Library :(
"""
This can be run within the python shell python3.11

>> from sentiment_analysis import sentiment_analyzer
>> sentiment_analyzer("I love this new technology")
response formatted.
{ 'label': 'SENT_POSITIVE', 'score': 0.996954 }


-- IF it is within a package eg. 'SentimentAnalysis/__init__.py, sentiment_analysis.py '
Now that it is within a package we need to import it from the python shell like this:
(>> from package_name.module_name import function_name)

>> from SentimentAnalysis.sentiment_analysis import sentiment_analyzer
>> sentiment_analyzer("This is fun")
response formatted.
{ 'label': 'SENT_POSITIVE', 'score': 0.995189 }

"""
