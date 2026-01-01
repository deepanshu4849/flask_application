from flask import Flask, request, jsonify
app=Flask(__name__)

@app.route("/")
def home():
    return "This is my application"

@app.route("/v1", methods=["POST"])
def displayName():
    data=request.json
    name=data["name"]
    return jsonify({"message":f"Hellooo {name}"})


if __name__ == "__main__":
    app.run()