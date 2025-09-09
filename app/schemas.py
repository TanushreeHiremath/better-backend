# backend/app/schemas.py
from marshmallow import Schema, fields, validate

class CommentCreateSchema(Schema):
    body = fields.String(required=True, validate=validate.Length(min=1))
    author = fields.String(required=False, allow_none=True)

class CommentSchema(CommentCreateSchema):
    id = fields.Integer(dump_only=True)
    task_id = fields.Integer(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
