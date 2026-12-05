"""Contact page with form"""

from nextpy.psx import component

@component
def Contact(props=None):
    props = props or {}
    title = props.get("title", "Contact Us")
    description = props.get("description", "Get in touch with NextPy team")

    return (
        <div class="min-h-screen py-8 bg-gray-50">
            <div class="container px-4 mx-auto">
                <div class="max-w-2xl mx-auto text-center">
                    <h1 class="mb-4 text-4xl font-bold">{title}</h1>
                    <p class="mb-8 text-xl text-gray-600">{description}</p>
                    <form class="space-y-6">
                        <div>
                            <label class="block mb-2 text-sm font-medium text-gray-700">Name</label>
                            <input type="text" name="name" class="w-full px-4 py-2 border rounded-lg" required />
                        </div>
                        <div>
                            <label class="block mb-2 text-sm font-medium text-gray-700">Email</label>
                            <input type="email" name="email" class="w-full px-4 py-2 border rounded-lg" required />
                        </div>
                        <div>
                            <label class="block mb-2 text-sm font-medium text-gray-700">Message</label>
                            <textarea name="message" rows="4" class="w-full px-4 py-2 border rounded-lg" required></textarea>
                        </div>
                        <button type="submit" class="w-full px-6 py-3 font-semibold text-white bg-blue-600 rounded-lg hover:bg-blue-700">
                            Send Message
                        </button>
                    </form>
                </div>
            </div>
        </div>
    )

def getServerSideProps(context):
    return {
        "props": {
            "title": "Contact Us",
            "description": "Get in touch with NextPy team"
        }
    }

default = Contact
