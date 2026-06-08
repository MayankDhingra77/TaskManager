from flask import Flask , request
from supabase_service import supabase

app = Flask(__name__)

@app.route("/users")
def get_users():
    response = supabase.table("users").select("*").execute()
    return response.data

@app.route("/tasks", methods=["POST"])
def create_task():

    data = request.get_json()

    response = supabase.table("tasks").insert({
        "title": data["title"],
        "description": data["description"],
        "assigned_to": data["assigned_to"],
        "created_by": data["created_by"]
    }).execute()

    return response.data

@app.route("/tasks", methods=["GET"])
def get_tasks():
    response = supabase.table("tasks").select("*").execute()
    return response.data

@app.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):
    data = request.json

    response = (
        supabase.table("tasks")
        .update({"status": data["status"]})
        .eq("id", id)
        .execute()
    )

    return response.data
@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    response = (
        supabase.table("tasks")
        .delete()
        .eq("id", id)
        .execute()
    )

    return response.data
if __name__ == "__main__":
    app.run(debug=True)