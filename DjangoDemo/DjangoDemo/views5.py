from .views1  import get_related_concepts,info_concern_search_gpt
from django.http import HttpResponse,HttpResponseRedirect,JsonResponse

def object1_reason_att(request):
    Input1 = request.GET.get('object1')
    Input2 = request.GET.get('concept1')
    Input1 = Input1.lower()
    Input2 = Input2.lower()
    Related_Concepts = get_related_concepts(Input1)
    print("实体重构：")
    print(Input1)


    Prompt1 = gpt_object_reason_att(Input1,Input2, Related_Concepts)

    object1_result=info_concern_search_gpt(Prompt1)

    return JsonResponse({"object1": object1_result})


def gpt_object_reason_att(_INPUT,_INPUT2, _Related_Concepts):
    INPUT = _INPUT
    INPUT2 = _INPUT2
    Related_Concepts = _Related_Concepts

    Prompt = f'''
    system_setup:
        """
        I hope to set you as an assistant with strong reasoning ability and creativity.
        """
    task_definition:
        """
        Our task involves receiving a noun and analyzing its relationships with the concept. 
        Subsequently, we aim to identify and display the five most critical visible physical attributes of the noun. 
        """
    user_input:
        """
        Noun is {INPUT},Concept is {INPUT2}
        """


    task_execution:
        """
        1.First,Infer how the noun ({INPUT}) reflects the concept ({INPUT2}).
        2.Second, please list five attributes of the noun ({INPUT}). These attributes should be the most important and belong to the
        physical properties of the entity, such as shape, size, color, or any property that directly describes the object's appearance and structure. 
        Additionally, ensure these attributes are visible to the naked eye, meaning they can be directly observed by human eyes.



        You cannot directly answer with general terms like size, color, or shape.To be specific answer with you can big,red or round.

        You can select suitable physical attributes from external knowledge or you can reason on your own.
        External knowledge may not necessarily meet the requirements of the task; it requires you to make a selection.
        External knowledge includes:
        ###{Related_Concepts}###

        """


    result_return:

        """    
        Return the result of your calculation as a valid JSON object. 
        Return [1 reason and  5 most important visible physical attributes,total 6 elements.].
        Should be in the following JSON format:
        ###
        {{
        "result": [
        ["Reason1", "<Visible physical attribute 1>","<Visible physical attribute 2>","<Visible physical attribute 3>","<Visible physical attribute 4>","<Visible physical attribute 5>"],
       ]
        }}
        ###
        For example,return
        ###
       {{
        "result": [
        ['Because it provides comfort and support for the head and neck during sleep', 'stretching', 'meditative', 'flexible', 'focused', 'balance']   
        }}

        ###

        """
    '''

    return Prompt

