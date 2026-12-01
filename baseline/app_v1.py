"""Baseline (v1) student management API.

This is the INITIAL version of the code, kept on purpose so that the
refactoring in Task 2 can be demonstrated against it. It works, but it has
two maintainability problems:

  1. Business logic (validation + grade rules) lives inside the route
     handlers and is DUPLICATED in the POST and PUT handlers.
  2. Magic numbers / strings (0, 100, 90, 80, ... and the error messages)
     are repeated all over the file.
"""
from flask import Flask, request, jsonify

app = Flask(__name__)
s = []
n = 1


@app.route("/students", methods=["GET", "POST"])
def students():
    global n
    if request.method == "GET":
        return jsonify(s), 200
    else:
        d = request.get_json(silent=True)
        if d is None:
            return jsonify({"error": "invalid json"}), 400
        if "name" not in d or "mark" not in d:
            return jsonify({"error": "name and mark are required"}), 400
        if not isinstance(d["name"], str) or d["name"].strip() == "":
            return jsonify({"error": "name must be a non-empty string"}), 400
        if not isinstance(d["mark"], (int, float)) or isinstance(d["mark"], bool):
            return jsonify({"error": "mark must be a number"}), 400
        if d["mark"] < 0 or d["mark"] > 100:
            return jsonify({"error": "mark must be between 0 and 100"}), 400
        r = {"id": n, "name": d["name"].strip(), "mark": d["mark"]}
        if d["mark"] >= 90:
            r["grade"] = "A"
        elif d["mark"] >= 80:
            r["grade"] = "B"
        elif d["mark"] >= 70:
            r["grade"] = "C"
        elif d["mark"] >= 60:
            r["grade"] = "D"
        else:
            r["grade"] = "F"
        n += 1
        s.append(r)
        return jsonify(r), 201


@app.route("/students/<int:i>", methods=["PUT", "DELETE"])
def one(i):
    x = None
    for t in s:
        if t["id"] == i:
            x = t
    if x is None:
        return jsonify({"error": "student not found"}), 404
    if request.method == "DELETE":
        s.remove(x)
        return jsonify({"message": "student deleted", "id": i}), 200
    else:
        d = request.get_json(silent=True)
        if d is None:
            return jsonify({"error": "invalid json"}), 400
        if "name" not in d or "mark" not in d:
            return jsonify({"error": "name and mark are required"}), 400
        if not isinstance(d["name"], str) or d["name"].strip() == "":
            return jsonify({"error": "name must be a non-empty string"}), 400
        if not isinstance(d["mark"], (int, float)) or isinstance(d["mark"], bool):
            return jsonify({"error": "mark must be a number"}), 400
        if d["mark"] < 0 or d["mark"] > 100:
            return jsonify({"error": "mark must be between 0 and 100"}), 400
        x["name"] = d["name"].strip()
        x["mark"] = d["mark"]
        if d["mark"] >= 90:
            x["grade"] = "A"
        elif d["mark"] >= 80:
            x["grade"] = "B"
        elif d["mark"] >= 70:
            x["grade"] = "C"
        elif d["mark"] >= 60:
            x["grade"] = "D"
        else:
            x["grade"] = "F"
        return jsonify(x), 200


if __name__ == "__main__":
    app.run(debug=True)
