"""
Card Component - Reusable PSX card component
"""

from nextpy.psx import component

@component
def Card(props=None):
    """Reusable card component"""
    props = props or {}
    title = props.get("title", "Card Title")
    description = props.get("description", "Card description")
    children = props.get("children", None)
    
    return (
        <div class="max-w-md p-6 bg-white rounded-lg shadow-lg">
            <h3 class="mb-2 text-xl font-semibold">{title}</h3>
            <p class="mb-4 text-gray-600">{description}</p>
            {children if children else ""}
        </div>
    )
