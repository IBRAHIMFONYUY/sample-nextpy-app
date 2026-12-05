"""Dynamic SSG page — getStaticPaths + getStaticProps demo.

Every item in ITEMS is pre-rendered at build time; unknown ids 404.
"""

from nextpy import get_static_paths, get_static_props
from nextpy.core.data_fetching import PropsResult, StaticPathsResult
from nextpy.psx import component

ITEMS = {
    "astro": {"id": "astro", "name": "Astro Lamp", "price": 49.0, "description": "A warm lamp for late-night stargazing sessions."},
    "nova": {"id": "nova", "name": "Nova Chair", "price": 199.0, "description": "Sculptural seating with a galaxy-grade finish."},
    "comet": {"id": "comet", "name": "Comet Desk", "price": 349.0, "description": "A floating desk that tracks your orbit."},
}


@component
def CatalogItem(props=None):
    props = props or {}
    item = props.get("item")

    if not item:
        return (
            <div class="flex min-h-[50vh] items-center justify-center">
                <div class="text-center">
                    <h1 class="text-3xl font-bold text-gray-900">Item not found</h1>
                    <a href="/catalog" class="mt-4 inline-block text-indigo-600 hover:underline">Back to catalog</a>
                </div>
            </div>
        )

    return (
        <div class="mx-auto max-w-2xl px-4 py-16">
            <a href="/catalog" class="text-sm font-medium text-indigo-600 hover:underline">&larr; All items</a>
            <h1 class="mt-4 text-4xl font-extrabold text-gray-900">{item["name"]}</h1>
            <p class="mt-2 text-2xl font-semibold text-indigo-600">${item["price"]}</p>
            <p class="mt-6 text-lg text-gray-600">{item["description"]}</p>
            <div class="mt-8 rounded-xl bg-gray-50 p-4 font-mono text-xs text-gray-500">
                Pre-rendered by getStaticPaths + getStaticProps at build time
            </div>
        </div>
    )


@get_static_paths
async def getStaticPaths():
    return StaticPathsResult(
        paths=[{"params": {"item": item_id}} for item_id in ITEMS.keys()],
        fallback=False,
    )


@get_static_props
async def getStaticProps(context):
    item_id = context.get("params", {}).get("item", "")
    item = ITEMS.get(item_id)
    if item is None:
        return PropsResult(not_found=True)
    return PropsResult(props={"item": item})


default = CatalogItem
