"""Sustituto mínimo de `streamlit` SOLO para pruebas de humo de la lógica de las vistas.
No renderiza nada: guarda el HTML que cada vista intentó mostrar para poder inspeccionarlo."""
from __future__ import annotations

import types
from contextlib import contextmanager


def build(widget_values: dict | None = None, query: dict | None = None):
    st = types.ModuleType("streamlit")
    st.output: list[str] = []
    st.widgets = widget_values if widget_values is not None else {}
    st.query_params = dict(query or {})

    def cache_data(*a, **k):
        if a and callable(a[0]) and not k:
            return a[0]
        return lambda fn: fn

    @contextmanager
    def _ctx():
        yield

    def markdown(body, unsafe_allow_html=False, **k):
        st.output.append(body)

    def columns(spec, **k):
        n = spec if isinstance(spec, int) else len(spec)
        return [_ctx() for _ in range(n)]

    def text_input(label, key=None, value="", **k):
        return st.widgets.get(key, value)

    def radio(label, options, key=None, **k):
        return st.widgets.get(key, options[0])

    st.cache_data = cache_data
    st.markdown = markdown
    st.columns = columns
    st.text_input = text_input
    st.radio = radio
    st.set_page_config = lambda **k: None
    return st
