# Import the Flask framework to create our web application
from flask import Flask, render_template, request

# Import Google's Gemini AI library
from google import genai

# Import a function that reads variables from the .env file
from dotenv import load_dotenv

# Import Python's built-in os module to access environment variables
import os


# Read the .env file and load its contents into the program
load_dotenv()


# Create the Flask application
# __name__ tells Flask which Python file is running
app = Flask(__name__)


# Create a Gemini client (our connection to Google's AI servers)
# os.getenv() fetches the API key stored safely inside the .env file
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# Tell Flask that whenever someone visits the homepage "/",
# the function below should run.
@app.route("/")
def home():
    # Instead of returning plain text,
    # render the HTML page stored inside the templates folder.
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=user_message
    )

    return {
        "reply": response.text
    }


# This line checks whether this file is being run directly.
# If yes, start the Flask development server.
# If this file is imported into another Python file,
# this block will NOT run.
if __name__ == "__main__":

    # Start the web server.
    # debug=True automatically reloads the server whenever you save changes.
    app.run(debug=True)