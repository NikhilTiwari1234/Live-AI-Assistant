import pyautogui
from PIL import Image
import io
from google import genai
from google.genai import types
import time

client=genai.Client(api_key="Your_API_Key")

currentScreen= pyautogui.screenshot()
    
img_byte_arr = io.BytesIO()
currentScreen.save(img_byte_arr,format='PNG')
img_bytes=img_byte_arr.getvalue()

response = client.models.generate_content(
    model="gemini-2.5-flash-lite", 
    contents=[
        types.Part.from_text(text='Analyze this image and tell' \
            '1.Which application is open?' \
            '2. What is user doing?' \
            '3. is there any mistake, and if yes than what can be solution or right approach? ' \
            'Answer these questions in max 2 line for each'),
        types.Part.from_bytes(
            data=img_bytes,
            mime_type='image/png',
        )
    ]
)
print(response.text)
previousScreen= img_bytes
previousResponse=response.text
        
img_byte_arr.truncate(0)
img_byte_arr.seek(0)

while True:
    currentScreen= pyautogui.screenshot()
    
    img_byte_arr = io.BytesIO()
    currentScreen.save(img_byte_arr,format='PNG')
    img_bytes=img_byte_arr.getvalue()

    if (img_bytes!=previousScreen):
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite", 
            contents=[
                types.Part.from_text(text='Analyze this image and tell' \
                '1.Which application is open?' \
                '2. What is user doing?' \
                '3. is there any mistake, and if yes than what can be solution or right approach? ' \
                'Answer these questions in max 2 line for each' \
                'And if your response is approximately same to this response below, than return only "same" as response' \
                f'response to check similarity:{previousResponse}'),
            types.Part.from_bytes(
                data=img_bytes,
                mime_type='image/png',
            )
            ]
        )
        print(response.text)
        previousScreen= img_bytes
        previousResponse=response.text
        
        img_byte_arr.truncate(0)
        img_byte_arr.seek(0)
        time.sleep(5)
    