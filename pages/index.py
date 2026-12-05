"""Interactive Homepage with PSX"""

from nextpy.psx import component, useState

@component
def Home(props=None):
    props = props or {}
    title = props.get("title", "Welcome to NextPy!")
    message = props.get("message", "Build amazing web apps with Python and True JSX")
    [count, setCount] = useState(0)

    return (
        <div class="flex flex-col items-center justify-between min-h-screen p-8 font-sans antialiased text-black bg-white selection:bg-gray-200">
            <div class=""></div>

            <div class="flex flex-col items-center max-w-xl gap-8 text-center">
                <h1 class="text-[56px] font-extrabold tracking-tighter leading-none select-none font-mono flex items-baseline">
                    <img src="/static/images/logo.png" alt="NextPy Logo" class="w-auto h-16" />
                </h1>

                <h2 class="text-4xl font-bold">{title}</h2>
                <p class="text-xl text-gray-600">{message}</p>

                <div class="flex items-center gap-4">
                    <button onclick={lambda e: setCount(count + 1)} class="px-6 py-3 font-semibold text-white bg-blue-600 rounded-lg hover:bg-blue-700">
                        Count: {count}
                    </button>
                    <a href="/features" class="px-6 py-3 font-semibold text-blue-600 bg-white border border-blue-600 rounded-lg hover:bg-blue-50">
                        Features
                    </a>
                </div>

                <ol class="list-decimal list-inside text-left text-[16px] font-mono text-gray-800 space-y-2.5">
                    <li>
                        Get started by editing
                        <code class="bg-black/[0.05] px-1.5 py-0.5 rounded font-bold text-black text-[13px]">
                            pages/index.py
                        </code>
                        .
                    </li>
                    <li>Save and see your changes instantly.</li>
                </ol>
            </div>

            <footer class="flex flex-wrap items-center justify-center text-[14px] font-medium text-gray-600 w-full max-w-2xl py-4 border-t border-gray-100 sm:border-none">
               The Python Web Framework for Everyone
            </footer>
        </div>
    )

def getServerSideProps(context):
    return {
        "props": {
            "title": "Welcome to NextPy!",
            "message": "Build amazing web apps with Python and True JSX"
        }
    }

default = Home
