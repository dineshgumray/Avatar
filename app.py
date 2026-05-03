from flask import Flask, request, jsonify, render_template
import openai
import os
import json

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/message", methods=["POST"])
def chat():
    user_input = request.json["message"]

    prompt = (
        f"The user said: \"{user_input}\".\n"
        "Reply like a friendly assistant and include sentiment: positive, neutral, or negative.\n"
        "Respond as JSON:\n"
        "{ \"response\": \"your reply\", \"sentiment\": \"positive|neutral|negative\" }"
    )

    try:
        print("here")
        result = openai.ChatCompletion.create(
            deployment_id="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a friendly assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        content = result.choices[0].message["content"].replace("json", "").replace('`', '').strip()
        print(content)
        data = json.loads(content)
        print(data)
        return jsonify(data)

    except Exception as e:
        print(e)
        return jsonify({"response": "Sorry, something went wrong.", "sentiment": "neutral", "error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)