import httpx
import openai
import requests
import os
from openai import OpenAI
from django.http import HttpResponse,HttpResponseRedirect,JsonResponse
def download_image(url, save_path):
    try:
        # 发送HTTP请求获取图片数据
        response = requests.get(url)
        # 检查请求的状态码是否为200
        if response.status_code == 200:
            # 将图片数据写入本地文件
            with open(save_path, 'wb') as f:
                f.write(response.content)
            print(f"图片已成功下载并保存到 {save_path}")
        else:
            print("图片下载失败")
    except Exception as e:
        print(f"发生异常: {str(e)}")



def DALLE_Genetate(prompt):
  # 设置API密钥

  api_key = "your_GPT_API"

  client = openai.OpenAI(api_key=api_key)
  # client = openai.OpenAI(
  #     base_url="https://api.xty.app/v1",
  #     api_key=api_key,
  #     http_client=httpx.Client(
  #         base_url="https://api.xty.app/v1",
  #         follow_redirects=True,
  #     ),
  # )

  response = client.images.generate(
      model="dall-e-3",
      prompt=prompt,
      size="1024x1024",
      quality="standard",
      n=1,
  )
  image_url = response.data[0].url
  print(image_url)
  return image_url


def DALLE_Start(request):
  # Prompt
  Prompt = request.GET.get('Prompt1')
  # Prompt = "cat and dog"
  ImageName=request.GET.get('ImageName1')
  Prompt = str(Prompt)
  print(ImageName)
  print(Prompt)
  # 获取当前脚本所在目录
  current_directory = os.path.dirname(os.path.abspath(__file__))
  # 保存图片的本地路径
  save_path = "D:/0/img/"
  save_path=save_path+ImageName
  image_url=DALLE_Genetate(Prompt)
  download_image(image_url,save_path)
  print("DALLE DONE")
  return JsonResponse(
      {"ImageName": ImageName,"Prompt": Prompt})





