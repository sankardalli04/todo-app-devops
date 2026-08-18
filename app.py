from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/")
def home():
    html = """
    <h1>Task Manager</h1>

    <form action="/add" method="post">
        <input type="text" name="task" placeholder="Enter task" required>
        <button type="submit">Add Task</button>
    </form>

    <hr>

    <ul>
    """

    for i, task in enumerate(tasks):
        html += f"""
        <li>
            {task}
            <a href="/delete/{i}">Delete</a>
        </li>
        """

    html += """
    </ul>
    """

    return html


@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        tasks.append(task)
    return redirect("/")


@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5006)