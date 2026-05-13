from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form.get("task", "").strip()
        if task:
            tasks.append({"text": task, "done": False})
            return redirect(url_for("home"))

    completed = sum(1 for t in tasks if t["done"])
    remaining = len(tasks) - completed

    return render_template(
        "index.html",
        tasks=tasks,
        completed=completed,
        remaining=remaining,
    )

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for("home"))

@app.route("/complete/<int:index>")
def complete(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        task = tasks.pop(index)
        tasks.append(task)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
