# from google import genai

# client = genai.Client(api_key="AIzaSyCiW0PMUEN54rMzDOdsomQAsy5d97sguik")

# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents="Explain how AI works in a few words",
# )

# print(response.text)

from google import genai
from google.genai import types

with open('cat.png', 'rb') as f:
    image_bytes = f.read()

client = genai.Client(api_key="AIzaSyCiW0PMUEN54rMzDOdsomQAsy5d97sguik")
response = client.models.generate_content(
model='gemini-2.5-flash',
contents=[
    types.Part.from_bytes(
    data=image_bytes,
    mime_type='image/jpeg',
    ),
    'Caption this image.'
]
)

print(response.text)