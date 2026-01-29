import json

import httpx
import openai
import requests
from django.http import HttpResponse,HttpResponseRedirect,JsonResponse

#调用ChatGPT
def info_concern_search_gpt(Prompt):
    api_key = "your_GPT_API"


    client = openai.OpenAI(api_key=api_key)


    response = client.chat.completions.create(
        model="gpt-3.5-turbo-0125",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": "You are a helpful assistant designed to output JSON."},
            {"role": "user",
             "content": Prompt}
        ]
    )

    result_dir = response.choices[0].message.content


    # 使用json.loads将字符串转换为字典
    result_dir = json.loads(result_dir)
    print("AAAAAresult_dir",result_dir)
    result = result_dir.get("result",[])

    return result




def get_related_concepts(word, rel="/r/RelatedTo", limit=50):
    """
    使用ConceptNet API获取与给定单词相关的英文概念。

    参数:
    - word: 字符串，需要查询的单词。
    - rel: 字符串，指定关系类型。默认为 "/r/RelatedTo"。
    - limit: 整数，限制返回的相关概念的数量。

    返回:
    - 一个包含相关概念的列表。
    """
    # 构建请求URL，只查询英文概念
    url = f"http://api.conceptnet.io/query?node=/c/en/{word}&rel={rel}&limit={limit}&filter=/c/en"

    # 发送 GET 请求
    response = requests.get(url)

    # 如果请求成功，解析 JSON 数据
    if response.status_code == 200:
        data = response.json()
        # 从返回的JSON数据中提取相关概念
        concepts = []
        for edge in data.get('edges', []):
            # 确保关系的另一端也是英文概念
            if edge['start']['language'] == 'en' and edge['end']['language'] == 'en':
                # 根据关系方向，确定相关概念的标签
                if edge['start']['label'].lower() == word.lower():
                    concepts.append(edge['end']['label'])
                else:
                    concepts.append(edge['start']['label'])
        return concepts
    else:
        print("Failed to fetch data from ConceptNet API，状态码：", response.status_code)
        return []


def gpt_conceptnet(_INPUT, _Related_Concepts):
    INPUT = _INPUT
    Related_Concepts = _Related_Concepts

    Prompt = f'''
        system_setup:
            """
            I hope to set you as an assistant with strong reasoning ability and creativity.
            """
        task_definition:
            """
            Our task is to support querying a concept, identify multiple physical objects(noun) associated with it,
            reason about the relationships between these physical objects(noun) and the concept.Then,only return a valid JSON object.
            """
        user_input:
            """
            user_input is {INPUT}.
            """
        Points to Note:
             """
            1.The content of the answer can not includes activities, such as running and swimming.
            2.The content of the answer can not includes categories, such as fruits and vegetables.
            3.The content of the answer can not includes abstract concept, such as Exercise and beautiful.
            """

        task_execution:
            """
            1.First, list 5 specific valid physical objects (nouns), and each of these physical objects (nouns) should have a metaphorical relationship with the {INPUT}.
            The physical object and the {INPUT} can be connected with the 'is like' structure, such as 'hope is like seeds', 'knowledge is like books'. 
             These objects should refer to physical entities (nouns), such as stones and leaves. You can select suitable physical objects (nouns) from external knowledge, or you can reason on your own.
             External knowledge may not necessarily meet the requirements of the task; it requires you to make a selection. 
             External knowledge includes: ###{Related_Concepts}###.


            2.Second, give the reasons why such an object (noun) has a metaphorical relationship with the {INPUT}.

            """


        result_return:

            """    
            Return the result of your calculation as a valid JSON object.
            Should be in the following JSON format:
            ###
            {{
            "result": [
            ["physical object(noun) 1", "reason 1"],
            ["physical object(noun) 2", "reason 2"],
            ["physical object(noun) 3", "reason 3"],
            ["physical object(noun) 4", "reason 4"],
            ["physical object(noun) 5", "reason 5"]
            ]
            }}
            ###
            For example,return
            ###
            {{
            "result": [
                ["Candle", "Because it provides light in darkness, akin to guiding principles in life"],
                ["Mirror", "As it reflects one's true self, similar to introspection and self-awareness"],
                ["Key", "Symbolizing unlocking opportunities or solutions, akin to discovering new perspectives"],
                ["Compass", "Representing guidance and direction in navigation, similar to finding purpose in life"],
                ["Seed", "Signifying growth and potential, akin to nurturing ideas and fostering development"]
                ]
            }}
            ###
            """
    '''

    return Prompt





def object1_and_object2(request):
    # 输入概念，交由conceptnet返回相关联的数据related_concepts。
    Input1 = request.GET.get('object1')
    Input1 = Input1.lower()
    # 输入概念，交由conceptnet返回相关联的数据related_concepts。
    Input2 = request.GET.get('object2')
    Input2 = Input2.lower()


    Related_Concepts = get_related_concepts(Input1)
    Related_Concepts = list(set(Related_Concepts))
    print("Related_Concepts1:")
    print(Related_Concepts)
    Prompt1 = gpt_conceptnet(Input1, Related_Concepts)
    object1_result=info_concern_search_gpt(Prompt1)
    print("object1_result")
    print(object1_result)

    Related_Concepts = get_related_concepts(Input2)
    Related_Concepts = list(set(Related_Concepts))
    print("Related_Concepts2:")
    print(Related_Concepts)
    Prompt2 = gpt_conceptnet(Input2, Related_Concepts)
    object2_result = info_concern_search_gpt(Prompt2)
    print("object2_result")
    print(object2_result)

    object1_att = object_attr(object1_result)
    object2_att = object_attr(object2_result)

    return JsonResponse({"object1": object1_result,"object2": object2_result,"object1_att": object1_att,"object2_att": object2_att})


def gpt_object_att(_INPUT, _Related_Concepts):
    INPUT = _INPUT
    Related_Concepts = _Related_Concepts

    Prompt = f'''
    system_setup:
        """
        I hope to set you as an assistant with strong reasoning ability and creativity.
        """
    task_definition:
        """
        Our task is to receive a list of entities, and then show the 5 most important visible physical attributes of every entity.
        Then,only return a valid JSON object.
        """
    user_input:
        """
        user_input is {INPUT}.
        """


    task_execution:
        """
        1.First, please list five attributes for each object. These attributes should be the most important and belong to the
        physical or tangible properties of the object, such as shape, size, color, or any property that directly describes the object's appearance and structure. 
        Additionally, ensure these attributes are visible to the naked eye, meaning they can be directly observed by human eyes.
        You cannot answer with general terms like size, color, or shape.For example. you can answer with red or round.

        You can select suitable physical attributes from external knowledge or you can reason on your own.
        External knowledge may not necessarily meet the requirements of the task; it requires you to make a selection.
        External knowledge includes:
        ###{Related_Concepts}###

        """


    result_return:

        """    
        Return the result of your calculation as a valid JSON object. 
        For each entity,return [1 entity and  5 most important visible physical attributes,total 6 elements.].
        Should be in the following JSON format:
        ###
        {{
        "result": [
        ["physical object 1", "<Visible physical attribute 1>","<Visible physical attribute 2>","<Visible physical attribute 3>","<Visible physical attribute 4>","<Visible physical attribute 5>"],
        ["physical object 2", "<Visible physical attribute 1>","<Visible physical attribute 2>","<Visible physical attribute 3>","<Visible physical attribute 4>","<Visible physical attribute 5>"],
        ["physical object 3", "<Visible physical attribute 1>","<Visible physical attribute 2>","<Visible physical attribute 3>","<Visible physical attribute 4>","<Visible physical attribute 5>"],
        ["physical object 4", "<Visible physical attribute 1>","<Visible physical attribute 2>","<Visible physical attribute 3>","<Visible physical attribute 4>","<Visible physical attribute 5>"],
        ["physical object 5", "<Visible physical attribute 1>","<Visible physical attribute 2>","<Visible physical attribute 3>","<Visible physical attribute 4>","<Visible physical attribute 5>"]
        ]
        }}
        ###
        For example,return
        ###
       {{
        "result": [
        ['yoga', 'stretching', 'meditative', 'flexible', 'focused', 'balance'], 
        ['jump rope', 'cardiovascular', 'coordination', 'rhythmic', 'agility', 'endurance'],
        ['bike', 'pedaling', 'two-wheeled', 'outdoor', 'transportation', 'gears'], 
        ['hiking', 'trail', 'scenery', 'backpack', 'exploration', 'nature'], 
        ['hula hoop', 'rotating', 'waist', 'colorful', 'spinning', 'fun']]
        }}

        ###

        """
    '''


    return Prompt


def object_attr(Object):
    Input = Object

    first_elements = [item[0].lower() for item in Input if item]

    Input = first_elements

    list1 = []
    for index, item in enumerate(Input):

        list_sub = get_related_concepts(item)
        list_sub = list(set(list_sub))
        list_sub.insert(0, item)
        list1.append(list_sub)

    Prompt = gpt_object_att(Input, list1)

    object1_att_result=info_concern_search_gpt(Prompt)

    # 去除每个子数组的第一个元素
    object1_att_modified_data = [item[1:] for item in object1_att_result if item]


    return object1_att_modified_data





def gpt_object_common(_Object1,_Common1,_Object2,_Common2):
    Entity1 = _Object1
    Common1 = _Common1

    Entity2 = _Object2
    Common2 = _Common2

    solutions_amount = 4

    Prompt = f'''

    system_setup:
        """
        You are a creative assistant for a designer.
        """
    task_definition:
        """
       Combine two objects by identifying shared attributes of connection, thereby creating a new object that integrates components from both.
        """
    user_input:
        """
        The first object is {Entity1}, the shared connecting attribute of {Entity1} could be {Common1}.
        The second object is {Entity2}, the shared connecting attribute of {Entity2} could be {Common2}.
        """
    task_execution:

        """
        First, thinking about how to merge {Entity1} and {Entity2} into one object by utilizing their commonalities: {Common1} of {Entity1} and {Common2} of {Entity2}.
       
        Second, justify the rationale for such combination.
       
        Third, iterate this process to produce 5 distinct combinations.
        """
    result_return:
        """
         Return the results as a valid JSON object in the following JSON format:
        ###
        {{
        "result":  [
            ["<scheme 1>","<reason 1>"],
            ["<scheme 2>","<reason 2>"],
            ["<scheme 3>","<reason 3>"],
            ["<scheme 4>","<reason 4>"],
            
            ...

            ]
        }}
        ###
        For example,return
        ###
        
        {{
        "result":   [
        ["Merge the shapes of an orange and a dumbbell plate together.","<Because both the shape of an orange and a dumbbell plate are circular.>"], 
        ["<scheme 2>","<reason 2>"],
        ...
        ]   
        }}
        ###
        """
    '''
    return Prompt


def object_common(request):
    Object1=request.GET.get('Object1')
    Common1=request.GET.get('Common1')
    Object2=request.GET.get('Object2')
    Common2=request.GET.get('Common2')

    Prompt = gpt_object_common(Object1,Common1,Object2,Common2)


    object_solusion=info_concern_search_gpt(Prompt)

    first_elements = [item[0].lower() for item in object_solusion if item]


    second_elements = [item[1].lower() for item in object_solusion if item]
    return JsonResponse(
        {"object_solusion": first_elements,"object_solusion_reason": second_elements,"object_solusion_all": object_solusion})



