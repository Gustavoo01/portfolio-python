from flask import Blueprint, jsonify, request
from app.extensions import db
from app.models import Profile
from app.auth import require_admin

bp = Blueprint("profile", __name__, url_prefix="/api/profile")


def get_lang() -> str:
    lang = request.args.get("lang")
    if lang in ("pt", "en"):
        return lang

    accept = request.headers.get("Accept-Language", "").lower()
    if accept.startswith("en"):
        return "en"
    return "pt"


@bp.get("")
def get_profile():
    profile = Profile.query.first()
    if not profile:
        return jsonify({"error": "profile not configured"}), 404
    return jsonify(profile.localized(get_lang()))


@bp.put("")
@require_admin
def update_profile():
    data = request.get_json() or {}

    profile = Profile.query.first()
    if not profile:
        required = ["name", "title_pt", "title_en", "bio_pt", "bio_en"]
        missing = [f for f in required if not data.get(f)]
        if missing:
            return jsonify({"error": "missing fields", "fields": missing}), 400
        profile = Profile()
        db.session.add(profile)

    allowed_fields = {
        "name",
        "title_pt", "title_en",
        "bio_pt", "bio_en",
        "location", "email",
        "github_url", "linkedin_url", "twitter_url", "avatar_url",
    }
    for field in allowed_fields:
        if field in data:
            setattr(profile, field, data[field])

    db.session.commit()
    return jsonify(profile.localized(get_lang()))
