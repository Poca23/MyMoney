"""Routes protégées : tableau de bord, liste, archives."""

from app.features.auth.guard import protected
from app.features.payslip_list import store, view


def _page(archives):
    @protected
    def page(user, sid, ctx):
        items = store.lister(ctx["db"], user, archives, ctx["now"])
        return view.liste(items, archives)

    return lambda ctx: page(ctx["sid"], ctx)


@protected
def _dashboard(user, sid, ctx):
    return view.dashboard(store.recents(ctx["db"], user))


def register(routes):
    routes["/"] = lambda ctx: _dashboard(ctx["sid"], ctx)
    routes["/bulletins"] = _page(archives=False)
    routes["/archives"] = _page(archives=True)
