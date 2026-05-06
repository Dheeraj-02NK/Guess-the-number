from flask import Flask, request
import random

app = Flask(__name__)

# Generate random number once when service starts
secret_number = random.randint(1, 10)

@app.route('/')
def home():
    return "🎮 Game Backend Running"

@app.route('/guess')
def guess():
    try:
        user_guess = int(request.args.get('number'))
    except:
        return "❌ Please enter a valid number"

    if user_guess == secret_number:
        return "🎉 Correct Guess!"
    elif user_guess < secret_number:
        return "📉 Too Low!"
    else:
        return "📈 Too High!"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)