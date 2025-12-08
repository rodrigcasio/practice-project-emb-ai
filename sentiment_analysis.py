
import requests, json

def sentiment_analyzer(text_to_analyze):
    url = "https://sn-watson-sentiment-bert.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/SentimentPredict"
    header = { "grpc-metadata-mm-model-id": "sentiment_aggregated-bert-workflow_lang_multi_stock"}
    
    myobject = { "raw_document": { "text": text_to_analyze } }

    response = requests.post(url, json = myobject, headers=header)
    
    formatted_response = json.loads(response.text)
    print('response formated.')

    label = formatted_response['documentSentiment']['label']
    score = formatted_response['documentSentiment']['score']
    
    filtered_response = { "label": label, "score": score }
    
    return filtered_response

