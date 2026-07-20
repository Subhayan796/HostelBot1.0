from flask import Flask # Import the Flask framework to create our web application
from google import genai # Import Google's Gemini AI library
from dotenv import load_dotenv # Import a function that reads variables from the .env file
import os # Import Python's built-in os module to access environment variables

load_dotenv()# Read the .env file and load its contents into the program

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

    # Send a prompt to Gemini
    response = client.models.generate_content(   # Choose which AI model to use
        model="gemini-3.5-flash",
        contents="Say hello to HostelBot!"  # The prompt we want to send to Gemini
    )

    return response.text
    # Gemini sends back a large response object.
    # .text extracts only the generated text from that object.


# This line checks whether this file is being run directly.
# If yes, start the Flask development server.
# If this file is imported into another Python file,
# this block will NOT run.
if __name__ == "__main__":
    app.run(debug=True)
# Start the web server.
    # debug=True automatically reloads the server whenever you save changes.


    