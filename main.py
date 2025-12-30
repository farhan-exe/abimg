from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/api/abimg", methods=["GET"])
def abimg():
    uid = request.args.get("uid", "")

    if not uid:
        return jsonify({
            "status": "error",
            "message": "Plz Provide UID"
        })

    target_url = f"https://farhan-exe-info-api-v2.onrender.com/api/info?uid={uid}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        r = requests.get(
            target_url,
            headers=headers,
            timeout=15,
            allow_redirects=True
        )

        data = r.json()

        if "basicInfo" in data:
            return jsonify({
                "status": "success",
                "bannerId": data["basicInfo"].get("bannerId"),
                "headPic": data["basicInfo"].get("headPic")
            })
        else:
            return jsonify({
                "status": "error",
                "message": "Data not found in API response"
            })

    except requests.exceptions.RequestException as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
