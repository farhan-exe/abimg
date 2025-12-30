from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/api/abimg", methods=["GET"])
def abimg():
    uid = request.args.get("uid", "")

    if not uid:
        return jsonify({"status": "error", "message": "Plz Provide UID"})

    target_url = f"https://farhan-exe-info-api-v2.onrender.com/api/info?uid={uid}"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.get(target_url, headers=headers, timeout=15, allow_redirects=True)
        r_text = r.text.strip()

        if not r_text:
            return jsonify({"status": "error", "message": "Empty response from target API"})

        try:
            data = r.json()
        except ValueError:
            return jsonify({"status": "error", "message": "Invalid JSON from target API", "raw": r_text})

        if "basicInfo" in data:
            return jsonify({
                "status": "success",
                "bannerId": data["basicInfo"].get("bannerId"),
                "headPic": data["basicInfo"].get("headPic")
            })
        else:
            return jsonify({"status": "error", "message": "Data not found in API response", "raw": data})

    except requests.exceptions.RequestException as e:
        return jsonify({"status": "error", "message": str(e)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
