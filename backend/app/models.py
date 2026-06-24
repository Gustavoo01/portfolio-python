from datetime import datetime, timezone
from app.extensions import db


class Profile(db.Model):
    __tablename__ = "profiles"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)

    # Campos bilíngues
    title_pt = db.Column(db.String(200), nullable=False)
    title_en = db.Column(db.String(200), nullable=False)
    bio_pt = db.Column(db.Text, nullable=False)
    bio_en = db.Column(db.Text, nullable=False)

    # Invariantes
    location = db.Column(db.String(120))
    email = db.Column(db.String(200))
    github_url = db.Column(db.String(300))
    linkedin_url = db.Column(db.String(300))
    twitter_url = db.Column(db.String(300))
    avatar_url = db.Column(db.String(300))

    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def localized(self, lang: str) -> dict:
        lang = lang if lang in ("pt", "en") else "pt"
        return {
            "id": self.id,
            "name": self.name,
            "title": getattr(self, f"title_{lang}"),
            "bio": getattr(self, f"bio_{lang}"),
            "location": self.location,
            "email": self.email,
            "github_url": self.github_url,
            "linkedin_url": self.linkedin_url,
            "twitter_url": self.twitter_url,
            "avatar_url": self.avatar_url,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "lang": lang,
        }

    def __repr__(self) -> str:
        return f"<Profile {self.name}>"


class Project(db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(200), unique=True, nullable=False)

    # Campos bilíngues
    title_pt = db.Column(db.String(200), nullable=False)
    title_en = db.Column(db.String(200), nullable=False)
    description_pt = db.Column(db.Text, nullable=False)
    description_en = db.Column(db.Text, nullable=False)
    long_description_pt = db.Column(db.Text)
    long_description_en = db.Column(db.Text)

    stack = db.Column(db.String(500), nullable=False)
    github_url = db.Column(db.String(300))
    demo_url = db.Column(db.String(300))
    images = db.Column(db.Text)  # JSON

    is_featured = db.Column(db.Boolean, default=False)
    display_order = db.Column(db.Integer, default=0)

    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc)
    )
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def stack_list(self) -> list[str]:
        if not self.stack:
            return []
        return [s.strip() for s in self.stack.split(",") if s.strip()]

    def image_list(self) -> list[str]:
        import json
        if not self.images:
            return []
        try:
            return json.loads(self.images)
        except (json.JSONDecodeError, TypeError):
            return []

    def localized(self, lang: str) -> dict:
        lang = lang if lang in ("pt", "en") else "pt"
        return {
            "id": self.id,
            "slug": self.slug,
            "title": getattr(self, f"title_{lang}"),
            "description": getattr(self, f"description_{lang}"),
            "long_description": getattr(self, f"long_description_{lang}"),
            "stack": self.stack,
            "stack_list": self.stack_list(),
            "github_url": self.github_url,
            "demo_url": self.demo_url,
            "image_list": self.image_list(),
            "is_featured": self.is_featured,
            "display_order": self.display_order,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "lang": lang,
        }

    def __repr__(self) -> str:
        return f"<Project {self.title_pt}>"


class Article(db.Model):
    __tablename__ = "articles"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(300), unique=True, nullable=False)

    title_pt = db.Column(db.String(300))
    title_en = db.Column(db.String(300))
    excerpt_pt = db.Column(db.String(500))
    excerpt_en = db.Column(db.String(500))
    content_pt = db.Column(db.Text)
    content_en = db.Column(db.Text)

    tags = db.Column(db.String(300))

    is_published = db.Column(db.Boolean, default=False)
    published_at = db.Column(db.DateTime)

    created_at = db.Column(
        db.DateTime, default=lambda: datetime.now(timezone.utc)
    )
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def tag_list(self) -> list[str]:
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    def available_languages(self) -> list[str]:
        langs = []
        if self.content_pt and self.title_pt:
            langs.append("pt")
        if self.content_en and self.title_en:
            langs.append("en")
        return langs

    def localized(self, lang: str, fallback: bool = True):
        lang = lang if lang in ("pt", "en") else "pt"
        available = self.available_languages()

        if not available:
            return None

        actual_lang = lang
        is_fallback = False

        if lang not in available:
            if not fallback:
                return None
            actual_lang = available[0]
            is_fallback = True

        return {
            "id": self.id,
            "slug": self.slug,
            "title": getattr(self, f"title_{actual_lang}"),
            "excerpt": getattr(self, f"excerpt_{actual_lang}"),
            "content": getattr(self, f"content_{actual_lang}"),
            "tags": self.tags,
            "tag_list": self.tag_list(),
            "is_published": self.is_published,
            "is_fallback": is_fallback,
            "requested_lang": lang,
            "actual_lang": actual_lang,
            "available_languages": available,
            "reading_time": self.reading_time_minutes(actual_lang),
            "published_at": self.published_at.isoformat() if self.published_at else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def reading_time_minutes(self, lang: str = "pt") -> int:
        content = getattr(self, f"content_{lang}", None)
        if not content:
            return 0
        return max(1, round(len(content.split()) / 200))

    def __repr__(self) -> str:
        title = self.title_pt or self.title_en or "untitled"
        return f"<Article {title}>"
