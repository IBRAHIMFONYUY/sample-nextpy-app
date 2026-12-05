"""Features showcase page"""

from nextpy.psx import component

@component
def Features(props=None):
    props = props or {}
    features = [
        {
            "icon": "page",
            "title": "File-Based Routing",
            "description": "Create pages by adding Python files to pages/",
            "link": "/documentation"
        },
        {
            "icon": "rocket",
            "title": "Server-Side Rendering",
            "description": "Render pages on the server with get_server_side_props",
            "link": "/documentation"
        },
        {
            "icon": "lightning",
            "title": "Static Generation",
            "description": "Pre-render pages at build time with get_static_props",
            "link": "/documentation"
        },
        {
            "icon": "database",
            "title": "Database Integration",
            "description": "SQLAlchemy ORM with SQLite, PostgreSQL, MySQL",
            "link": "/db_example"
        },
        {
            "icon": "wrench",
            "title": "API Routes",
            "description": "Create REST APIs with FastAPI in pages/api/",
            "link": "/api/hello"
        },
        {
            "icon": "palette",
            "title": "Components",
            "description": "20+ pre-built UI components",
            "link": "/examples"
        },
        {
            "icon": "fire",
            "title": "Live Reload",
            "description": "Instant updates during development",
            "link": "/documentation"
        },
        {
            "icon": "shield",
            "title": "Authentication",
            "description": "Built-in auth with cookie sessions",
            "link": "/login"
        }
    ]

    return (
        <div class="min-h-screen py-8 bg-gray-50">
            <div class="container px-4 mx-auto">
                <div class="max-w-6xl mx-auto">
                    <h1 class="mb-12 text-4xl font-bold text-center">Features</h1>
                    <div class="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
                        {for feature in features:
                            <a href={feature["link"]} class="block p-6 bg-white rounded-lg shadow-lg transition-shadow hover:shadow-xl">
                                <div class="flex items-center mb-4">
                                    <span class="text-2xl">{feature["icon"]}</span>
                                    <h3 class="ml-3 text-xl font-semibold">{feature["title"]}</h3>
                                </div>
                                <p class="text-gray-600">{feature["description"]}</p>
                            </a>
                        }
                    </div>
                </div>
            </div>
        </div>
    )

def getServerSideProps(context):
    return {"props": {"title": "Features"}}

default = Features
