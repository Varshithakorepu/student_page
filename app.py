from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello index.html {index.html} is running"
if __name__ == "__main__":
    app.listen(port=8081)