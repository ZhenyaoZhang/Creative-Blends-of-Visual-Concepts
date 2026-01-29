import spacy
from django.http import HttpResponse,HttpResponseRedirect,JsonResponse

from DjangoDemo.views1 import info_concern_search_gpt

#隐喻含义理解prompt设计
def metaphor_prompt(metaphor_prompt1):
    Input = metaphor_prompt1

    Prompt = f'''
    system_setup:
        """
        I hope to set you as an assistant with strong reasoning ability and creativity.
        """

    task_definition:
        """
        Our task is to find the hidden meaning in the sentence: "{Input}".

        """
    user_input:
        """
        {Input}.
        """


    task_execution:
        """
      Summarize the hidden meaning of the sentence ({Input}) in one sentence.

        """


    result_return:

        """    
        Return the result of your calculation as a valid JSON object. 

        Should be in the following JSON format:
        ###
        {{
        "result": xxx

        }}
        ###


        """
    '''

    return Prompt


def get_spacy(request):
    # 载入英语模型
    nlp = spacy.load("en_core_web_sm")

    # 你的句子
    sentence = request.GET.get('sentence')

    # 处理句子
    doc = nlp(sentence)

    # 提取概念（这里选取名词、专有名词、形容词和动词作为概念）
    concepts = [token.text for token in doc if token.pos_ in ['NOUN', 'PROPN', 'ADJ', 'VERB']]

    print(concepts)
    print("Sentence:", sentence)

    # 提取隐喻含义
    prompt = metaphor_prompt(sentence)
    metaphor = info_concern_search_gpt(prompt)

    print("Metaphormetaphor:", metaphor)

    return JsonResponse(
        {"Concepts": concepts, "Metaphor": metaphor})

