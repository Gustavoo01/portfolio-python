import json
from flask import Blueprint, jsonify, request
from app.extensions import db
from app.models import Project
from app.auth import require_admin
from app.routes_profile import get_lang

bp = Blueprint("projects", __name__, url_prefix="/api/projects")


@bp.get("")
def list_projects():
    lang = get_lang()
    projects = (
        Project.query
        .order_by(
            Project.is_featured.desc(),
            Project.display_order.asc(),
            Project.created_at.desc(),
        )
        .all()
    )
    return jsonify([p.localized(lang) for p in projects])


@bp.get("/<slug>")
def get_project(slug: str):
    project = Project.query.filter_by(slug=slug).first()
    if not project:
        return jsonify({"error": "project not found"}), 404
    return jsonify(project.localized(get_lang()))


@bp.post("")
@require_admin
def create_project():
    data = request.get_json() or {}

    required = [
        "slug", "stack",
        "title_pt", "title_en",
        "description_pt", "description_en",
    ]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return jsonify({"error": "missing fields", "fields": missing}), 400

    if Project.query.filter_by(slug=data["slug"]).first():
        return jsonify({"error": "slug already exists"}), 409

    images = data.get("images", [])
    if isinstance(images, list):
        images = json.dumps(images)

    project = Project(
        slug=data["slug"],
        title_pt=data["title_pt"],
        title_en=data["title_en"],
        description_pt=data["description_pt"],
        description_en=data["description_en"],
        long_description_pt=data.get("long_description_pt"),
        long_description_en=data.get("long_description_en"),
        stack=data["stack"],
        github_url=data.get("github_url"),
        demo_url=data.get("demo_url"),
        images=images,
        is_featured=data.get("is_featured", False),
        display_order=data.get("display_order", 0),
    )
    db.session.add(project)
    db.session.commit()

    return jsonify(project.localized(get_lang())), 201


@bp.put("/<int:project_id>")
@require_admin
def update_project(project_id: int):
    project = Project.query.get_or_404(project_id)
    data = request.get_json() or {}

    allowed = {
        "slug", "stack",
        "title_pt", "title_en",
        "description_pt", "description_en",
        "long_description_pt", "long_description_en",
        "github_url", "demo_url",
        "is_featured", "display_order",
    }
    for field in allowed:
        if field in data:
            setattr(project, field, data[field])

    if "images" in data:
        images = data["images"]
        if isinstance(images, list):
            images = json.dumps(images)
        project.images = images

    db.session.commit()
    return jsonify(project.localized(get_lang()))


@bp.delete("/<int:project_id>")
@require_admin
def delete_project(project_id: int):
    project = Project.query.get_or_404(project_id)
    db.session.delete(project)
    db.session.commit()
    return "", 204
