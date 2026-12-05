"""
NextPy PSX Examples - Showcasing all PSX features
All PSX utilities, hooks, and components are auto-imported
"""

from nextpy import component, psx, useState, useEffect

@component
def Examples(props=None):
    """Examples page demonstrating PSX features"""
    return (
        <div class="min-h-screen py-8 bg-gray-50">
            <div class="container px-4 mx-auto">
                <div class="max-w-6xl mx-auto">
                    <h1 class="mb-12 text-4xl font-bold text-center">PSX Examples</h1>
                    
                    {/* Python Logic Examples */}
                    <section class="mb-12">
                        <h2 class="mb-6 text-2xl font-semibold">Python Logic in JSX</h2>
                        
                        <div class="grid gap-6 md:grid-cols-2">
                            <div class="p-6 bg-white rounded-lg shadow">
                                <h3 class="mb-3 font-semibold">For Loop</h3>
                                <div class="space-y-2">
                                    {for i in range(3):
                                        <div class="p-3 bg-blue-100 rounded">
                                            Item {i + 1}
                                        </div>
                                    }
                                </div>
                            </div>
                            
                            <div class="p-6 bg-white rounded-lg shadow">
                                <h3 class="mb-3 font-semibold">Conditional Rendering</h3>
                                {if True:
                                    <div class="p-3 bg-green-100 rounded">
                                        This is shown when condition is true
                                    </div>
                                }
                            </div>
                        </div>
                    </section>
                    
                    {/* Component Examples */}
                    <section class="mb-12">
                        <h2 class="mb-6 text-2xl font-semibold">Component Examples</h2>
                        
                        <div class="grid gap-6 md:grid-cols-3">
                            {for card in [
                                {"title": "Card 1", "color": "blue"},
                                {"title": "Card 2", "color": "green"},
                                {"title": "Card 3", "color": "purple"}
                            ]:
                                <div class="p-6 transition-shadow bg-white rounded-lg shadow hover:shadow-lg">
                                    <div class={"w-full h-32 bg-" + card["color"] + "-200 rounded mb-4"}></div>
                                    <h3 class="font-semibold">{card["title"]}</h3>
                                </div>
                            }
                        </div>
                    </section>
                    
                    <div class="text-center">
                        <a href="/" class="inline-block px-8 py-3 font-semibold text-white transition-colors bg-blue-600 rounded-lg shadow-lg hover:bg-blue-700">
                            Back to Home
                        </a>
                    </div>
                </div>
            </div>
        </div>
    )

default = Examples
