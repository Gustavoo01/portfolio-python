from datetime import datetime, timezone
import markdown as md
from flask import Blueprint, jsonify, request
from app.extensions import db
from app.models import Article
from app.auth import require_admin
from app.routes_profile import get_lang

bp = Blueprint("articles", __name__, url_prefix="/api/articles")


@bp.get("")
def list_articles():
    lang = get_lang()
    show_drafts = request.args.get("drafts") == "true"

    query = Article.query
    if not show_drafts:
        query = query.filter_by(is_published=True)

    articles = query.order_by(
        Article.published_at.desc().nullslast()
    ).all()

    result = []
    for article in articles:
        if lang in article.available_languages():
            localized = article.localized(lang, fallback=False)
            if localized:
                localized.pop("content", None)
                result.append(localized)

    return jsonify(result)


@bp.get("/<slug>")
def get_article(slug: str):
    article = Article.query.filter_by(slug=slug).first()
    if not article:
        return jsonify({"error": "article not found"}), 404

    lang = get_lang()
    localized = article.localized(lang, fallback=True)

    if not localized or not localized.get("content"):
        return jsonify({"error": "article has no content"}), 404

    html_content = md.markdown(
        localized["content"],
        extensions=["fenced_code", "codehilite", "tables", "toc"],
    )
    localized["content_html"] = html_content

    return jsonify(localized)


@bp.post("")
@require_admin
def create_article():
    data = request.get_json() or {}

    if not data.get("slug"):
        return jsonify({"error": "slug is required"}), 400

    has_pt = bool(data.get("title_pt") and data.get("content_pt"))
    has_en = bool(data.get("title_en") and data.get("content_en"))

    if not has_pt and not has_en:
        return jsonify({
            "error": "at least one language version required",
            "detail": "provide either (title_pt + content_pt) or (title_en + content_en)"
        }), 400

    if Article.query.filter_by(slug=data["slug"]).first():
        return jsonify({"error": "slug already exists"}), 409

    is_published = data.get("is_published", False)
    article = Article(
        slug=data["slug"],
        title_pt=data.get("title_pt"),
        title_en=data.get("title_en"),
        excerpt_pt=data.get("excerpt_pt"),
        excerpt_en=data.get("excerpt_en"),
        content_pt=data.get("content_pt"),
        content_en=data.get("content_en"),
        tags=data.get("tags"),
        is_published=is_published,
        published_at=datetime.now(timezone.utc) if is_published else None,
    )
    db.session.add(article)
    db.session.commit()

    lang = get_lang()
    result = article.localized(lang, fallback=True)
    return jsonify(result), 201


@bp.put("/<int:article_id>")
@require_admin
def update_article(article_id: int):
    article = Article.query.get_or_404(article_id)
    data = request.get_json() or {}

    allowed = {
        "slug",
        "title_pt", "title_en",
        "excerpt_pt", "excerpt_en",
        "content_pt", "content_en",
        "tags",
    }
    for field in allowed:
        if field in data:
            setattr(article, field, data[field])

    if "is_published" in data:
        new_state = bool(data["is_published"])
        if new_state and not article.is_published:
            article.published_at = datetime.now(timezone.utc)
        article.is_published = new_state

    db.session.commit()

    lang = get_lang()
    return jsonify(article.localized(lang, fallback=True))


@bp.delete("/<int:article_id>")
@require_admin
def delete_article(article_id: int):
    article = Article.query.get_or_404(article_id)
    db.session.delete(article)
    db.session.commit()
    return "", 204
