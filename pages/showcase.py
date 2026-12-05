"""Framework showcase — server actions, notes CRUD, animations, refs.

Demonstrates the interactive PSX stack: useState, callServerAction,
Motion entrance animations, AnimatePresence exits, and data-psx-ref.
"""

from nextpy.psx import component, interactive_component, useState, useEffect, callServerAction, Motion, AnimatePresence


@interactive_component
def Showcase(props=None):
    [count, setCount] = useState(0)
    [name, setName] = useState("World")
    [noteText, setNoteText] = useState("")
    [notes, setNotes] = useState([])
    [taskLog, setTaskLog] = useState([])
    [panelOpen, setPanelOpen] = useState(True)
    [greeting, setGreeting] = useState("")
    [refStatus, setRefStatus] = useState("not checked")
    [_server_result, _setServerResult] = useState(None)
    [_server_loading, _setServerLoading] = useState(False)

    def handle_result():
        if not _server_result:
            return
        op = _server_result.get("op")
        if op == "greet":
            setGreeting(_server_result.get("message", ""))
        elif op == "add_note":
            setNoteText("")
            callServerAction("list_notes", {})
        elif op == "list_notes":
            setNotes(list(_server_result.get("notes", [])))
        elif op == "clear_notes":
            setNotes([])
        elif op == "bg":
            callServerAction("get_task_log", {})
        elif op == "task_log":
            setTaskLog(list(_server_result.get("tasks", [])))

    useEffect(handle_result, [_server_result])

    def check_ref():
        el = window.nextpy.getRef(window.nextpy._componentId, "showcase_card")
        setRefStatus("found" if el else "missing")

    input_cls = "w-full rounded-xl border border-gray-300 bg-gray-50/50 px-4 py-3 text-gray-900 placeholder-gray-400 transition focus:border-indigo-500 focus:bg-white focus:outline-none focus:ring-4 focus:ring-indigo-500/10"
    btn_cls = "rounded-xl bg-indigo-600 px-5 py-2.5 font-semibold text-white transition hover:bg-indigo-700 active:scale-[0.98] disabled:opacity-60"

    return (
        <div class="mx-auto max-w-4xl px-4 py-16">
            <h1 class="mb-2 text-4xl font-extrabold tracking-tight text-gray-900">Framework Showcase</h1>
            <p class="mb-12 text-lg text-gray-500">Every major NextPy capability, working.</p>

            {/* Server actions */}
            <section class="mb-10 rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">
                <h2 class="mb-4 text-xl font-bold text-gray-900">Server Actions</h2>
                <div class="flex flex-wrap items-center gap-4">
                    <input value={name} oninput={lambda e: setName(e.target.value)} placeholder="Your name"
                        class={input_cls + " max-w-xs"} />
                    <button onclick={lambda e: callServerAction("greet", {"name": name})} class={btn_cls}>
                        {"Working..." if _server_loading else "Greet me"}
                    </button>
                    <button onclick={lambda e: callServerAction("list_notes", {})} class={btn_cls + " bg-gray-700 hover:bg-gray-800"}>
                        Refresh notes
                    </button>
                </div>
                {if greeting:
                    <p class="mt-4 rounded-lg bg-indigo-50 px-4 py-3 font-medium text-indigo-700">{greeting}</p>
                }

                <div class="mt-6 flex gap-3">
                    <input value={noteText} oninput={lambda e: setNoteText(e.target.value)} placeholder="Write a note..."
                        class={input_cls} />
                    <button onclick={lambda e: callServerAction("add_note", {"content": noteText})} class={btn_cls}>
                        Add note
                    </button>
                    <button onclick={lambda e: callServerAction("clear_notes", {})} class={btn_cls + " bg-red-600 hover:bg-red-700"}>
                        Clear
                    </button>
                </div>
                <ul class="mt-4 space-y-2">
                    {for note in notes:
                        <li class="flex items-center justify-between rounded-lg border border-gray-100 bg-gray-50 px-4 py-2 text-sm text-gray-700">
                            <span>{note["content"]}</span>
                            <span class="text-xs text-gray-400">#{note["id"]}</span>
                        </li>
                    }
                </ul>
            </section>

            {/* Background tasks */}
            <section class="mb-10 rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">
                <h2 class="mb-4 text-xl font-bold text-gray-900">Background Tasks</h2>
                <p class="mb-4 text-sm text-gray-500">Enqueued via <code class="rounded bg-gray-100 px-1.5 py-0.5 font-mono text-xs">nextpy.enqueue</code> — the request returns instantly.</p>
                <button onclick={lambda e: callServerAction("run_background_demo", {"item": "report-" + str(count)})} class={btn_cls}>
                    Run background task
                </button>
                <ul class="mt-4 space-y-2">
                    {for line in taskLog:
                        <li class="rounded-lg border border-gray-100 bg-gray-50 px-4 py-2 font-mono text-xs text-gray-600">{line}</li>
                    }
                </ul>
            </section>

            {/* Local state + animations */}
            <section class="mb-10 rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">
                <h2 class="mb-4 text-xl font-bold text-gray-900">State & Animations</h2>
                <div class="flex items-center gap-6">
                    <button onclick={lambda e: setCount(count + 1)} class={btn_cls}>
                        Count: {count}
                    </button>
                    <button onclick={lambda e: setPanelOpen(not panelOpen)} class={btn_cls + " bg-gray-700 hover:bg-gray-800"}>
                        {"Close panel" if panelOpen else "Open panel"}
                    </button>
                </div>
                <Motion
                    initial={{"opacity": 0, "transform": "translateY(20px) scale(0.95)"}}
                    animate={{"opacity": 1, "transform": "translateY(0px) scale(1)"}}
                    transition={{"duration": 0.4, "easing": "ease-out"}}
                    className="mt-6 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 p-6 text-white"
                >
                    <p class="font-semibold">This card animated in with the Web Animations API.</p>
                </Motion>
                <AnimatePresence>
                    {if panelOpen:
                        <Motion
                            initial={{"opacity": 0, "transform": "scale(0.9)"}}
                            animate={{"opacity": 1, "transform": "scale(1)"}}
                            exit={{"opacity": 0, "transform": "scale(0.9) translateY(-8px)"}}
                            transition={{"duration": 0.3}}
                            className="mt-4 rounded-xl border border-emerald-200 bg-emerald-50 p-6 text-emerald-800"
                        >
                            <p class="font-semibold">AnimatePresence exit animation</p>
                            <p class="mt-1 text-sm">Closing the panel plays the exit animation before removal.</p>
                        </Motion>
                    }
                </AnimatePresence>
            </section>

            {/* Refs */}
            <section class="rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">
                <h2 class="mb-4 text-xl font-bold text-gray-900">Refs</h2>
                <div ref="showcase_card" class="mb-4 rounded-xl border-2 border-dashed border-indigo-300 p-6 text-center text-indigo-500">
                    <code class="font-mono text-sm">ref="showcase_card"</code>
                </div>
                <button onclick={check_ref} class={btn_cls}>Check ref ({refStatus})</button>
            </section>
        </div>
    )


default = Showcase
