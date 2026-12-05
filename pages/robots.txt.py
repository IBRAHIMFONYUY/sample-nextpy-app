"""Robots.txt page for SEO"""

def get_template():
    return "robots.txt"

async def get_server_side_props(context):
    """Generate robots.txt"""
    import os
    from fastapi.responses import Response

    base_url = os.getenv("FRONTEND_URL", "http://localhost:8000")

    robots_content = f"""User-agent: *
Allow: /

# Block common non-content or sensitive paths
Disallow: /api/
Disallow: /_nextpy_debug/
Disallow: /static/
Disallow: *.py$
Disallow: *.html$

# Sitemap location
Sitemap: {base_url}/sitemap.xml
"""

    return Response(content=robots_content, media_type="text/plain")
