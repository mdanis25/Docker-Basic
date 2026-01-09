from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World!\n"

@app.route("/health")
def health():
    return "OK\n"

@app.route("/get_total")
def get_total():
    total = 0 
    for i in range(1, 101):
        total += i
    return f"Total: {total}\n" 
 
 
 
if __name__ == "__main__":
    print("Server is running on :8080")
    app.run(host="0.0.0.0", port=8080)

 