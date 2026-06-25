from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ GEMINI_API_KEY not found in .env file.")
    exit()

# Create Gemini Client
client = genai.Client(api_key=api_key)

print("=" * 60)
print("      Automated Copywriting & Tone Transformer")
print("=" * 60)

# User Inputs
product_name = input("\nEnter Product Name: ")
product_description = input("Enter Product Description: ")

print("\nChoose Platform")
print("1. LinkedIn")
print("2. Instagram")
print("3. Email")

platform_choice = input("Enter Choice (1-3): ")

if platform_choice == "1":
    platform = "LinkedIn"
elif platform_choice == "2":
    platform = "Instagram"
elif platform_choice == "3":
    platform = "Email"
else:
    platform = "LinkedIn"

print("\nChoose Tone")
print("1. Professional")
print("2. Friendly")
print("3. Funny")
print("4. Luxury")

tone_choice = input("Enter Choice (1-4): ")

if tone_choice == "1":
    tone = "Professional"
elif tone_choice == "2":
    tone = "Friendly"
elif tone_choice == "3":
    tone = "Funny"
elif tone_choice == "4":
    tone = "Luxury"
else:
    tone = "Professional"

# Temperature
try:
    temperature = float(input("\nEnter Temperature (0.0 - 2.0): "))
except:
    temperature = 0.8

# Top P
try:
    top_p = float(input("Enter Top P (0.0 - 1.0): "))
except:
    top_p = 0.95

# Prompt
prompt = f"""
You are a professional AI Marketing Copywriter.

Generate a high-quality marketing copy.

Product Name:
{product_name}

Product Description:
{product_description}

Platform:
{platform}

Tone:
{tone}

Instructions:
- Make it engaging.
- Platform-specific.
- Include a strong Call-To-Action.
- Use emojis only if suitable.
- Keep the response concise and professional.
"""

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
            top_p=top_p
        )
    )

    print("\n" + "=" * 60)
    print(" GENERATED MARKETING COPY ")
    print("=" * 60)
    print(response.text)

except Exception as e:
    print("\n❌ Error:")
    print(e)