"""Real-time demo — WebSocket pub/sub through ``nextpy.websocket.manager``.

The page subscribes to the ``demo`` channel; the "Broadcast" button runs
the ``broadcast_demo`` server action which publishes to every connected
client.  Open this page in two tabs to see live fan-out.  The socket
client lives in ``public/js/live-feed.js``.
"""

from nextpy.psx import component, interactive_component, useState, callServerAction


@interactive_component
def LivePage(props=None):
    [_server_result, _setServerResult] = useState(None)
    [_server_loading, _setServerLoading] = useState(False)

    def broadcast():
        callServerAction("broadcast_demo", {"message": "Live update from NextPy!"})

    return (
        <div class="mx-auto max-w-2xl px-4 py-16">
            <h1 class="mb-2 text-4xl font-extrabold text-gray-900">Live Feed</h1>
            <p class="mb-8 text-gray-500">
                Server actions publish to the <code class="rounded bg-gray-100 px-1.5 py-0.5 font-mono text-sm">demo</code> channel;
                this page subscribes over the <code class="rounded bg-gray-100 px-1.5 py-0.5 font-mono text-sm">/ws</code> WebSocket.
            </p>

            <button onclick={broadcast} disabled={_server_loading}
                class="mb-8 rounded-xl bg-indigo-600 px-6 py-3 font-semibold text-white transition hover:bg-indigo-700 disabled:opacity-60">
                {"Broadcasting..." if _server_loading else "Broadcast to all clients"}
            </button>

            <div id="live-feed" class="space-y-2">
                <div class="rounded-lg border border-dashed border-gray-300 p-4 text-center text-sm text-gray-400">
                    Waiting for events...
                </div>
            </div>

            <script src="/js/live-feed.js"></script>
        </div>
    )


default = LivePage
