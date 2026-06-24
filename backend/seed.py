from datetime import datetime, timezone
import json

from app import create_app
from app.extensions import db
from app.models import Profile, Project, Article


def seed_database():
    app = create_app()
    with app.app_context():
        # PERFIL
        if not Profile.query.first():
            profile = Profile(
                name="Gustavo de Souza",
                title_pt="Desenvolvedor Full-Stack & Mobile",
                title_en="Full-Stack & Mobile Developer",
                bio_pt=(
                    "Desenvolvedor full-stack e mobile com mais de 4 anos de "
                    "experiência construindo software para o setor público brasileiro. "
                    "Atualmente em transição para engenharia de dados, mantendo atuação "
                    "em Laravel, Vue, Angular e Java Android."
                ),
                bio_en=(
                    "Full-stack and mobile developer with over 4 years of experience "
                    "building software for the Brazilian public sector. Currently "
                    "transitioning into data engineering while continuing to work "
                    "with Laravel, Vue, Angular and Java Android."
                ),
                location="Maringá, PR",
                email="gustavo.de.souza@hotmail.com",
                github_url="https://github.com/Gustavoo01",
                linkedin_url="",
            )
            db.session.add(profile)
            print("Perfil criado (PT/EN).")

        # PROJETOS
        if Project.query.count() == 0:
            projects_data = [
                {
                    "slug": "data-engineering-portfolio",
                    "title_pt": "Data Engineering Portfolio",
                    "title_en": "Data Engineering Portfolio",
                    "description_pt": "Pipeline ELT moderno: Python + Airflow + Snowflake + dbt.",
                    "description_en": "Modern ELT pipeline: Python + Airflow + Snowflake + dbt.",
                    "long_description_pt": (
                        "Em construção. Pipeline ELT ponta a ponta para análise "
                        "de dados de mercado cripto, demonstrando stack moderna "
                        "de data engineering."
                    ),
                    "long_description_en": (
                        "Under construction. End-to-end ELT pipeline for crypto market "
                        "data analysis, showcasing a modern data engineering stack."
                    ),
                    "stack": "Python, Airflow, dbt, Snowflake, AWS S3",
                    "github_url": "https://github.com/Gustavoo01/data-engineering-portfolio",
                    "is_featured": True,
                    "display_order": 0,
                    "images": json.dumps([]),
                },
                {
                    "slug": "mytrips",
                    "title_pt": "MyTrips",
                    "title_en": "MyTrips",
                    "description_pt": "Planejador de roteiros de viagem com exportação em PDF.",
                    "description_en": "Travel itinerary planner with PDF export.",
                    "long_description_pt": (
                        "Aplicação web Laravel 12 + Vue 3 para planejamento de "
                        "roteiros de viagem com exportação em PDF via Browsershot. "
                        "Inclui sistema de etapas, mapas integrados e cálculo de "
                        "orçamento por dia."
                    ),
                    "long_description_en": (
                        "Laravel 12 + Vue 3 web application for travel itinerary "
                        "planning with PDF export via Browsershot. Includes a "
                        "step-based system, integrated maps, and per-day budget "
                        "calculation."
                    ),
                    "stack": "Laravel, Vue 3, Tailwind, PostgreSQL, Browsershot",
                    "github_url": "https://github.com/Gustavoo01/mytrips",
                    "is_featured": True,
                    "display_order": 1,
                    "images": json.dumps([]),
                },
                {
                    "slug": "jethrolinks",
                    "title_pt": "JethroLinks",
                    "title_en": "JethroLinks",
                    "description_pt": "SaaS de bio-link com temas e drag-and-drop.",
                    "description_en": "Bio-link SaaS with theming and drag-and-drop.",
                    "long_description_pt": (
                        "SaaS de bio-link com Laravel 12 + Vue 3, suporte a temas "
                        "claro/escuro, internacionalização via vue-i18n e organização "
                        "de links via drag-and-drop."
                    ),
                    "long_description_en": (
                        "Bio-link SaaS built with Laravel 12 + Vue 3, featuring "
                        "light/dark theming, internationalization via vue-i18n, and "
                        "drag-and-drop link ordering."
                    ),
                    "stack": "Laravel, Vue 3, Pinia, MySQL, vue-i18n",
                    "github_url": "https://github.com/Gustavoo01/jethrolinks",
                    "is_featured": True,
                    "display_order": 2,
                    "images": json.dumps([]),
                },
            ]

            for data in projects_data:
                project = Project(**data)
                db.session.add(project)
            print(f"{len(projects_data)} projetos criados (PT/EN).")

        # ARTIGO
        if Article.query.count() == 0:
            article = Article(
                slug="migrando-para-engenharia-de-dados",
                title_pt="Por que estou migrando de full-stack para engenharia de dados",
                title_en="Why I'm transitioning from full-stack to data engineering",
                excerpt_pt=(
                    "Reflexões sobre transição de carreira, alavancagem técnica e "
                    "por que dados é o próximo capítulo lógico para devs experientes."
                ),
                excerpt_en=(
                    "Reflections on career transition, technical leverage, and why "
                    "data is the next logical chapter for experienced developers."
                ),
                content_pt=(
                    "# Por que estou migrando para engenharia de dados\n\n"
                    "Depois de mais de 4 anos como dev full-stack, decidi iniciar "
                    "transição para engenharia de dados. Aqui está o raciocínio.\n\n"
                    "## O contexto\n\n"
                    "Trabalho em sistemas de saúde pública há anos. Vi muito SQL "
                    "ruim, muita query lenta, muita decisão tomada sem dados.\n\n"
                    "## A oportunidade\n\n"
                    "O mercado de dados está em crescimento sustentado..."
                ),
                content_en=(
                    "# Why I'm transitioning to data engineering\n\n"
                    "After more than 4 years as a full-stack developer, I decided to "
                    "start transitioning to data engineering. Here's the reasoning.\n\n"
                    "## The context\n\n"
                    "I've worked on public health systems for years. I've seen plenty "
                    "of bad SQL, slow queries, and decisions made without data.\n\n"
                    "## The opportunity\n\n"
                    "The data market is in sustained growth..."
                ),
                tags="carreira, dados, transicao",
                is_published=True,
                published_at=datetime.now(timezone.utc),
            )
            db.session.add(article)
            print("Artigo de exemplo criado (PT/EN).")

        db.session.commit()
        print("Seed concluído.")


if __name__ == "__main__":
    seed_database()
