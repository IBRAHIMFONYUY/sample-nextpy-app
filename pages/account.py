"""Protected account page — SSR auth guard + logout server action."""

from nextpy.psx import component, interactive_component, useState, useEffect, callServerAction, Motion


@interactive_component
def AccountPage(props=None):
    user = props.get("user") if props else None
    [_server_result, _setServerResult] = useState(None)

    def handle_logout():
        callServerAction("logout", {})

    def handle_result():
        if _server_result and _server_result.get("success"):
            window.nextpyHardNavigate("/login")

    useEffect(handle_result, [_server_result])

    if not user:
        return (
            <div class="flex min-h-[60vh] items-center justify-center px-4">
                <div class="text-center">
                    <h1 class="text-2xl font-bold text-gray-900">Not signed in</h1>
                    <a href="/login" class="mt-4 inline-block rounded-xl bg-indigo-600 px-6 py-3 font-semibold text-white hover:bg-indigo-700">
                        Go to login
                    </a>
                </div>
            </div>
        )

    return (
        <div class="mx-auto max-w-2xl px-4 py-16">
            <Motion
                initial={{"opacity": 0, "transform": "translateY(20px)"}}
                animate={{"opacity": 1, "transform": "translateY(0px)"}}
                transition={{"duration": 0.5, "easing": "ease-out"}}
            >
                <div class="rounded-2xl border border-gray-200 bg-white p-8 shadow-xl">
                    <h1 class="text-3xl font-bold text-gray-900">Account</h1>
                    <dl class="mt-6 space-y-3 text-gray-700">
                        <div class="flex justify-between border-b border-gray-100 pb-3">
                            <dt class="font-medium text-gray-500">Name</dt>
                            <dd>{user.get("full_name") or user.get("username")}</dd>
                        </div>
                        <div class="flex justify-between border-b border-gray-100 pb-3">
                            <dt class="font-medium text-gray-500">Username</dt>
                            <dd>{user.get("username")}</dd>
                        </div>
                        <div class="flex justify-between border-b border-gray-100 pb-3">
                            <dt class="font-medium text-gray-500">Email</dt>
                            <dd>{user.get("email")}</dd>
                        </div>
                        <div class="flex justify-between">
                            <dt class="font-medium text-gray-500">Role</dt>
                            <dd>{user.get("role")}</dd>
                        </div>
                    </dl>
                    <button onclick={handle_logout}
                        class="mt-8 w-full rounded-xl border border-red-200 px-4 py-3 font-semibold text-red-600 transition hover:bg-red-50">
                        Log out
                    </button>
                </div>
            </Motion>
        </div>
    )


def getServerSideProps(context):
    """SSR auth guard: resolve the session cookie on every request."""
    from nextpy.auth import get_user_id_from_request
    from nextpy.db import get_session, User

    request = context.get("request") or context.get("req")
    user_id = get_user_id_from_request(request) if request else None
    if user_id is None:
        return {"redirect": {"destination": "/login", "permanent": False}}

    db = get_session()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            return {"redirect": {"destination": "/login", "permanent": False}}
        return {
            "props": {
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "username": user.username,
                    "full_name": user.full_name or "",
                    "role": user.role or "user",
                }
            }
        }
    finally:
        db.close()


default = AccountPage
