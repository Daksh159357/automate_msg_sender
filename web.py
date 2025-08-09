from flask import Flask, request, render_template
import pandas as pd
import pywhatkit as kit
import time

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send', methods=['POST'])
def send():
    file = request.files['file']
    message = request.form['message']

    if not file or not message:
        return "Missing file or message", 400

    # Read Excel file
    df = pd.read_excel(file)
    numbers = df.iloc[:, 0].tolist()  # First column (A)

    # Send message to each number
    for number in numbers:
        number = str(number)
        if not number.startswith("+"):
            number = "+91" + number  # Default to India, change if needed

        print(f"Sending to {number}...")
        kit.sendwhatmsg_instantly(number, message, wait_time=15, tab_close=True)
        time.sleep(5)  # wait to avoid rate limit

    return "Messages sent!"

if __name__ == '__main__':
    app.run(debug=True)
