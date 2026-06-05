from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

# Gemini API Key
key = os.getenv("geminiapikey")
client = genai.Client(api_key=key)

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'GET':
        return render_template('index.html')

    elif request.method == 'POST':

        v1 = request.form['name']
        v2 = int(request.form['age'])
        v3 = request.form['des']
        v4 = int(request.form['budget'])
        v5 = int(request.form['days'])
        v6 = int(request.form['num_of_people'])
        v7 = request.form['hotel']
        v8 = request.form['transport']
        v9 = request.form['food']
        v10 = request.form['climate']

        prompt = f"""
You are an expert travel planner and travel storyteller.

Traveler Name: {v1}
Age: {v2}
Destination: {v3}
Budget: ₹{v4}
Group Size: {v6}
Duration: {v5} Days
Hotel Preference: {v7}
Transport: {v8}
Food Preference: {v9}
Season: {v10}

Create a highly creative and visually attractive travel plan.

Requirements:

- Return ONLY HTML.
- Include inline CSS styling.
- Use modern card design.
- Use gradients, shadows and colorful sections.
- Add emojis throughout the travel plan.
- Create a Budget Breakdown Table.
- Create a Detailed Day-wise Itinerary.
- Suggest Hotels according to budget.
- Suggest Food according to preference.
- Suggest Best Tourist Attractions.
- Add Weather Specific Travel Tips.
- Add Emergency Safety Tips.
- Add Local Shopping Recommendations.
- Add Estimated Cost Per Person.
- Make the output cinematic and exciting.
- Make it suitable for AI voice narration.
- Use headings, tables, lists and cards.
- Do NOT return markdown.
- Do NOT explain anything.
- Return only valid HTML code.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        return render_template(
            'result.html',
            result=response.text
        )


if __name__ == "__main__":
    app.run(debug=True)