"""
Button Component - Reusable PSX button component
All PSX utilities, hooks, and components are auto-imported
"""

from nextpy import component, clsx

@component
def Button(props=None):
    """Reusable button component with variants"""
    props = props or {}
    variant = props.get("variant", "primary")
    size = props.get("size", "md")
    children = props.get("children", "Button")
    
    # Base classes
    base_classes = "font-semibold rounded-lg transition-colors"
    
    # Size classes
    size_classes = {
        "sm": "px-3 py-1.5 text-sm",
        "md": "px-4 py-2 text-base",
        "lg": "px-6 py-3 text-lg"
    }.get(size, "px-4 py-2 text-base")
    
    # Variant classes
    variant_classes = {
        "primary": "bg-blue-500 hover:bg-blue-600 text-white",
        "secondary": "bg-gray-200 hover:bg-gray-300 text-gray-800",
        "success": "bg-green-500 hover:bg-green-600 text-white",
        "danger": "bg-red-500 hover:bg-red-600 text-white"
    }.get(variant, "bg-blue-500 hover:bg-blue-600 text-white")
    
    return (
        <button class={f"{base_classes} {size_classes} {variant_classes}"}>
            {children}
        </button>
    )
