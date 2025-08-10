from flask import Flask, render_template, request, jsonify

app = Flask(__name__ , template_folder= "templates")

# حالة LED الافتراضية
led_state = "off"


@app.route("/")
def index():
    return render_template("index.html", state=led_state)

@app.route("/set_led")
def set_led():
    global led_state
    state = request.args.get("state")
    if state in ["on", "off"]:
        led_state = state
        return jsonify({"state": led_state})
    return jsonify({"error": "Invalid state"}), 400

@app.route("/get_led")
def get_led():
    return jsonify({"state": led_state})

if __name__ == "__main__":
    # شغل السيرفر على كل الـ IPs المتاحة عشان الـ ESP32 يقدر يتصل
    app.run(host="0.0.0.0", port=5000)
