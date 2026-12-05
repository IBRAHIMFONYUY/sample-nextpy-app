"""
NextPy PSX About Page - Demonstrating advanced PSX features
All PSX utilities, hooks, and components are auto-imported
"""

from nextpy import component, psx, clsx

@component
def About(props=None):
    """About page with advanced PSX features"""
    props = props or {}
    title = props.get("title", "About NextPy")
    description = props.get("description", "Revolutionary Python web framework")
    
    return (
        <div class="min-h-screen bg-gray-50">
            <div class="container px-4 py-16 mx-auto">
                <div class="max-w-4xl mx-auto">
                    <div class="mb-12 text-center">
                        <h1 class="mb-4 text-4xl font-bold text-gray-900">{title}</h1>
                        <p class="text-xl text-gray-600">{description}</p>
                    </div>
                    
                    <div class="grid gap-8 mb-12 md:grid-cols-2">
                        {for section in [
                            {
                                "title": "True JSX Syntax",
                                "content": "Write exact JSX syntax in Python with no compilation step needed",
                                "code": "Use @component on a Python function and return JSX."
                            },
                            {
                                "title": "Python Logic in JSX",
                                "content": "Use real Python for loops, if conditions, and try-catch in your JSX",
                                "code": "Use a Python for loop directly inside JSX braces."
                            },
                            {
                                "title": "Virtual DOM",
                                "content": "Optimized rendering with diffing and patching for maximum performance",
                                "code": "The renderer builds and diffs virtual nodes for you."
                            },
                            {
                                "title": "Server-Side Rendering",
                                "content": "Full SSR support with getServerSideProps and getStaticProps",
                                "code": "Return props from getServerSideProps(context)."
                            }
                        ]:
                            <div class="p-6 bg-white rounded-lg shadow-lg">
                                <h3 class="mb-2 text-xl font-semibold">{section["title"]}</h3>
                                <p class="mb-4 text-gray-600">{section["content"]}</p>
                                <pre class="p-3 overflow-x-auto text-sm text-green-400 bg-gray-900 rounded">
                                    {section["code"]}
                                </pre>
                            </div>
                        }
                    </div>
                    
                    <div class="text-center">
                        <a href="/" class="inline-block px-8 py-3 font-semibold text-white transition-colors bg-blue-600 rounded-lg shadow-lg hover:bg-blue-700">
                            Back to Home
                        </a>
                    </div>
                </div>
            </div>
        </div>
    )

def getServerSideProps(context):
    """Server-side props for about page"""
    return {
        "props": {
            "title": "About NextPy",
            "description": "Revolutionary Python web framework with True JSX"
        }
    }

default = About
