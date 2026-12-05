"""Static catalog page — getStaticProps / ISR revalidation demo."""

from nextpy import get_static_props
from nextpy.core.data_fetching import PropsResult
from nextpy.psx import component

ITEMS = [
    {"id": "astro", "name": "Astro Lamp", "price": 49.0},
    {"id": "nova", "name": "Nova Chair", "price": 199.0},
    {"id": "comet", "name": "Comet Desk", "price": 349.0},
]


@component
def Catalog(props=None):
    props = props or {}
    items = props.get("items", [])

    return (
        <div class="mx-auto max-w-4xl px-4 py-16">
            <h1 class="mb-2 text-4xl font-extrabold text-gray-900">Catalog</h1>
            <p class="mb-10 text-gray-500">Rendered at build time with <code class="rounded bg-gray-100 px-1.5 py-0.5 font-mono text-sm">getStaticProps</code> + ISR.</p>
            <div class="grid gap-6 sm:grid-cols-3">
                {for item in items:
                    <a href="/catalog/{item['id']}" class="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm transition hover:shadow-lg">
                        <h2 class="text-lg font-bold text-gray-900">{item["name"]}</h2>
                        <p class="mt-2 text-indigo-600 font-semibold">${item["price"]}</p>
                    </a>
                }
            </div>
        </div>
    )


@get_static_props
async def getStaticProps(context):
    # Revalidate every 60s — stale pages are served while a fresh copy
    # is generated in the background (Incremental Static Regeneration).
    return PropsResult(props={"items": ITEMS}, revalidate=60)


default = Catalog
