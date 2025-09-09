from flask import Blueprint, request
from .extensions import db
from .models import Task, Comment
from .schemas import CommentCreateSchema, CommentSchema
from marshmallow import ValidationError

comments_bp = Blueprint("comments", __name__, url_prefix="/api/comments")

@comments_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def create_comment(task_id):
    task = Task.query.get(task_id)
    if not task:
        return {"error": "Task not found"}, 404
    json_data = request.get_json() or {}
    try:
        data = CommentCreateSchema().load(json_data)
    except ValidationError as exc:
        return {"errors": exc.messages}, 400
    comment = Comment(task_id=task_id, body=data["body"], author=data.get("author"))
    db.session.add(comment)
    db.session.commit()
    return CommentSchema().dump(comment), 201

@comments_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def list_comments(task_id):
    task = Task.query.get(task_id)
    if not task:
        return {"error": "Task not found"}, 404
    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at.asc()).all()
    return CommentSchema(many=True).dump(comments), 200

@comments_bp.route("/<int:comment_id>", methods=["GET"])
def get_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return {"error": "Comment not found"}, 404
    return CommentSchema().dump(comment), 200

@comments_bp.route("/<int:comment_id>", methods=["PUT", "PATCH"])
def update_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return {"error": "Comment not found"}, 404
    json_data = request.get_json() or {}
    try:
        data = CommentCreateSchema().load(json_data, partial=True)
    except ValidationError as exc:
        return {"errors": exc.messages}, 400
    if "body" in data:
        comment.body = data["body"]
    if "author" in data:
        comment.author = data["author"]
    db.session.commit()
    return CommentSchema().dump(comment), 200

@comments_bp.route("/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return {"error": "Comment not found"}, 404
    db.session.delete(comment)
    db.session.commit()
    return {"message": "Comment deleted"}, 200
