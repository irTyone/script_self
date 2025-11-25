import json



def json_load():
    with open("h:/LLM-self/DATASET-ch/text_10-19-11-31-14.json",'r',encoding='utf-8') as f :
        file=json.load(f)
    count=0
    for  i in file:
        count=count+1
        if count ==3:
            break;
        print(i["text"])



if __name__ == '__main__':
   json_load()