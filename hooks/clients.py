from __future__ import annotations

from functools import lru_cache
from html import escape as esc
import re
from pathlib import Path
from typing import Any

import yaml
from material.extensions.emoji import twemoji

TARGET_PAGES = {
    "startup/client/client.md": None,
    "startup/client/client.en.md": "en",
    "startup/client/client.ru.md": "ru",
}

MARKER_RE = re.compile(
    r"<!--\s*CLIENTS_TABLE_START\s*-->.*?<!--\s*CLIENTS_TABLE_END\s*-->",
    re.DOTALL,
)

CLIENTS_STYLE = """<style>
.mc-clients-toolbar {
  display: grid; grid-template-columns: max-content 1fr; align-items: start; gap: .6rem .75rem;
  margin: 1rem 0; padding: .85rem 1rem; border-radius: .5rem;
  border: 1px solid var(--md-default-fg-color--lightest); background: var(--md-code-bg-color);
}
.mc-toolbar-divider { grid-column: 1 / -1; height: 1px; background: var(--md-default-fg-color--lightest); }
.mc-filter-label { font-size: .72rem; font-weight: 600; color: var(--md-default-fg-color--light); line-height: 1.85rem; white-space: nowrap; }
.mc-chip-group { display: flex; flex-wrap: wrap; align-items: center; gap: .38rem; }
.mc-search-bar { grid-column: 1 / -1; display: flex; align-items: center; gap: .75rem; }
.mc-search-input {
  flex: 1 1 auto; min-width: 0; height: 1.95rem; padding: 0 .75rem; border-radius: 999px;
  border: 1px solid var(--md-default-fg-color--lightest); background: var(--md-default-bg-color);
  color: var(--md-default-fg-color); font-size: .74rem; outline: none; transition: border-color .15s;
}
.mc-search-input:focus { border-color: var(--md-accent-fg-color); }
.mc-count { font-size: .72rem; color: var(--md-default-fg-color--light); white-space: nowrap; flex-shrink: 0; }
.mc-chip {
  display: inline-flex; align-items: center; gap: .3rem; height: 1.85rem; padding: 0 .62rem;
  border: 1px solid var(--md-default-fg-color--lightest); border-radius: 999px;
  background: var(--md-default-bg-color); color: var(--md-default-fg-color);
  font-size: .72rem; line-height: 1; cursor: pointer; transition: background-color .15s, border-color .15s, color .15s;
}
.mc-chip:hover { border-color: var(--md-accent-fg-color); color: var(--md-accent-fg-color); }
.mc-chip.is-active { background: var(--md-accent-fg-color); border-color: var(--md-accent-fg-color); color: var(--md-accent-bg-color); }
.mc-chip .twemoji, .mc-plat-badge .twemoji { display: inline-flex; align-items: center; height: 1em; }
.mc-chip svg { width: .95em; height: .95em; fill: currentColor; }
.mc-clients-table-wrap { overflow-x: auto; }
.mc-clients-table { width: 100%; border-collapse: collapse; font-size: .78rem; }
.mc-clients-table th, .mc-clients-table td {
  padding: .55rem .75rem; border-bottom: 1px solid var(--md-default-fg-color--lightest); text-align: left; vertical-align: middle;
}
.mc-clients-table thead th { font-weight: 600; white-space: nowrap; border-bottom-width: 2px; }
.mc-clients-table tbody tr:hover { background: var(--md-default-fg-color--lightest); }
.mc-col-name { white-space: nowrap; font-weight: 500; }
.mc-col-plats, .mc-col-status { white-space: nowrap; }
.mc-col-note { width: 100%; }
.mc-plat-list { display: inline-flex; flex-wrap: nowrap; align-items: center; gap: .32rem; }
.mc-plat-badge {
  display: inline-flex; align-items: center; justify-content: center; width: 1.65rem; height: 1.65rem;
  border-radius: .35rem; border: 1px solid transparent; background: var(--md-code-bg-color);
  color: var(--md-default-fg-color--light); cursor: pointer; padding: 0; flex-shrink: 0;
  transition: color .15s, border-color .15s, background-color .15s;
}
.mc-plat-badge:hover, .mc-plat-badge.is-highlighted {
  color: var(--md-accent-fg-color); border-color: var(--md-accent-fg-color); background: var(--md-default-bg-color);
}
.mc-plat-badge svg { width: 1.05em; height: 1.05em; fill: currentColor; }
.mc-status-badge {
  display: inline-flex; align-items: center; gap: .35rem; padding: .14rem .5rem;
  border-radius: 999px; font-size: .7rem; font-weight: 500; white-space: nowrap;
}
.mc-status-badge::before { content: ""; width: .42rem; height: .42rem; border-radius: 50%; background: currentColor; }
.mc-status-maintained { color: #16a34a; background: rgba(22, 163, 74, .12); }
.mc-status-unmaintained { color: #9ca3af; background: rgba(156, 163, 175, .16); }
[data-md-color-scheme="slate"] .mc-status-maintained { color: #4ade80; background: rgba(74, 222, 128, .14); }
.mc-empty-row td { text-align: center; padding: 1.5rem .75rem; color: var(--md-default-fg-color--light); }
.mc-hidden { display: none !important; }
@media (max-width: 640px) {
  .mc-clients-toolbar { grid-template-columns: 1fr; gap: .4rem; padding: .75rem; }
  .mc-toolbar-divider { margin: .2rem 0; }
  .mc-filter-label { line-height: 1.2; }
  .mc-clients-table-wrap { overflow-x: visible; }
  .mc-clients-table, .mc-clients-table tbody, .mc-empty-row, .mc-empty-row td { display: block; width: 100%; }
  .mc-clients-table thead { display: none; }
  .mc-row {
    display: grid; grid-template-columns: 1fr auto; gap: .45rem .5rem; align-items: center;
    grid-template-areas: "name status" "plats plats" "note note";
    padding: .75rem .25rem; border-bottom: 1px solid var(--md-default-fg-color--lightest);
  }
  .mc-row td { display: block; padding: 0; border: none; }
  .mc-row .mc-col-name { grid-area: name; white-space: normal; word-break: break-word; font-size: .84rem; }
  .mc-row .mc-col-status { grid-area: status; justify-self: end; }
  .mc-row .mc-col-plats { grid-area: plats; white-space: normal; }
  .mc-row .mc-plat-list { flex-wrap: wrap; }
  .mc-row .mc-col-note { grid-area: note; width: auto; font-size: .72rem; color: var(--md-default-fg-color--light); }
  .mc-row .mc-col-note:empty { display: none; }
}
</style>"""

CLIENTS_SCRIPT = """<script>
(() => {
  const init = () => {
    const root = document.getElementById("mc-clients-app");
    if (!root || root.dataset.init) return;
    root.dataset.init = "1";

    const platBtns = [...root.querySelectorAll("[data-filter-platform]")];
    const statusBtns = [...root.querySelectorAll("[data-filter-status]")];
    const rows = [...root.querySelectorAll("tbody tr.mc-row")].map((el) => ({
      el,
      plats: new Set(el.dataset.platforms.split(",")),
      status: el.dataset.status,
      search: el.dataset.search || "",
      badges: [...el.querySelectorAll("[data-row-platform]")],
    }));
    const searchInput = root.querySelector("[data-filter-search]");
    const countEl = root.querySelector("[data-filter-count]");
    const emptyRow = root.querySelector("tbody tr.mc-empty-row");
    const countTpl = root.dataset.countTemplate || "{shown} / {total}";

    const params = new URLSearchParams(location.search);
    let plat = params.get("platform") || "all";
    let prevPlat = null;
    let status = params.get("status") || "all";
    let query = (params.get("q") || "").trim();
    if (searchInput && query) searchInput.value = query;

    const update = (sync = true) => {
      let shown = 0;
      const q = query.toLowerCase();
      const platChanged = plat !== prevPlat;
      prevPlat = plat;
      if (platChanged) {
        platBtns.forEach((b) => b.classList.toggle("is-active", b.dataset.filterPlatform === plat));
      }
      statusBtns.forEach((b) => b.classList.toggle("is-active", b.dataset.filterStatus === status));
      for (const r of rows) {
        const ok = (plat === "all" || r.plats.has(plat))
          && (status === "all" || r.status === status)
          && (!q || r.search.includes(q));
        r.el.classList.toggle("mc-hidden", !ok);
        if (ok) shown += 1;
        if (platChanged) {
          for (const b of r.badges) {
            b.classList.toggle("is-highlighted", plat !== "all" && b.dataset.rowPlatform === plat);
          }
        }
      }
      if (emptyRow) emptyRow.classList.toggle("mc-hidden", shown > 0);
      if (countEl) countEl.textContent = countTpl.replace("{shown}", shown).replace("{total}", rows.length);
      if (!sync) return;
      const next = new URLSearchParams();
      if (plat !== "all") next.set("platform", plat);
      if (status !== "all") next.set("status", status);
      if (query) next.set("q", query);
      const qs = next.toString();
      try { history.replaceState(null, "", location.pathname + (qs ? "?" + qs : "") + location.hash); } catch {}
    };

    root.addEventListener("click", (ev) => {
      const btn = ev.target.closest("[data-filter-platform],[data-filter-status],[data-row-platform]");
      if (!btn) return;
      if (btn.dataset.filterPlatform) {
        const v = btn.dataset.filterPlatform;
        plat = plat === v && v !== "all" ? "all" : v;
      } else if (btn.dataset.rowPlatform) {
        const v = btn.dataset.rowPlatform;
        plat = plat === v ? "all" : v;
      } else if (btn.dataset.filterStatus) {
        const v = btn.dataset.filterStatus;
        status = status === v && v !== "all" ? "all" : v;
      }
      update();
    });

    searchInput?.addEventListener("input", () => { query = searchInput.value.trim(); update(); });
    update(false);
  };

  if (typeof document$ !== "undefined" && document$.subscribe) document$.subscribe(init);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
</script>"""


def _detect_locale(src_uri: str, config: Any) -> str:
    if explicit := TARGET_PAGES.get(src_uri):
        return explicit
    lang = str(config.theme.get("language") or "zh").lower()
    return "en" if lang.startswith("en") else "ru" if lang.startswith("ru") else "zh"


def _t(value: Any, locale: str, default: str = "zh") -> str:
    if not value:
        return ""
    if isinstance(value, dict):
        return str(value.get(locale) or value.get(default) or next(iter(value.values()), ""))
    return str(value)


@lru_cache(maxsize=1)
def _emoji_index() -> dict[str, Any]:
    return twemoji({}, None).get("emoji", {})


SVG_RE = re.compile(r"^<svg\b([^>]*)>(.*)</svg>$", re.DOTALL)
VIEWBOX_RE = re.compile(r'viewBox="([^"]+)"')


@lru_cache(maxsize=64)
def _icon_parts(code: str) -> tuple[str, str] | None:
    entry = _emoji_index().get(code) if code else None
    if not (entry and entry.get("path")):
        return None
    svg = Path(entry["path"]).read_text(encoding="utf-8").strip()
    m = SVG_RE.match(svg)
    if not m:
        return None
    vb = VIEWBOX_RE.search(m.group(1))
    return (vb.group(1) if vb else "0 0 24 24", m.group(2).strip())


def _build_sprite(platforms: list[dict[str, Any]]) -> tuple[str, dict[str, str]]:
    symbols, uses = [], {}
    for p in platforms:
        pid, code = p["id"], p.get("icon", "")
        parts = _icon_parts(code)
        if parts:
            vb, inner = parts
            sym_id = f"mc-i-{esc(pid)}"
            symbols.append(f'<symbol id="{sym_id}" viewBox="{esc(vb)}">{inner}</symbol>')
            uses[pid] = f'<span class="twemoji" aria-hidden="true"><svg viewBox="{esc(vb)}"><use href="#{sym_id}"/></svg></span>'
        elif code:
            uses[pid] = esc(code)
        else:
            uses[pid] = ""
    sprite = (
        '<svg aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">'
        f'<defs>{"".join(symbols)}</defs></svg>'
        if symbols else ""
    )
    return sprite, uses


def _render_clients_widget(data: dict[str, Any], locale: str) -> str:
    i18n = data.get("i18n", {})
    cols, ui = i18n.get("columns", {}), i18n.get("ui", {})
    statuses, notes_dict = i18n.get("status", {}), i18n.get("notes", {})
    platforms, clients = data.get("platforms", []), data.get("clients", [])
    plat_by_id = {p["id"]: p for p in platforms}
    sprite_svg, icon_uses = _build_sprite(platforms)

    label_all = esc(_t(ui.get("all"), locale) or "All")
    search_ph = esc(_t(ui.get("search_placeholder"), locale) or "Search…")
    count_tpl = esc(_t(ui.get("count_template"), locale) or "{shown} / {total}")

    plat_chips = [f'<button type="button" class="mc-chip is-active" data-filter-platform="all">{label_all}</button>']
    for p in platforms:
        short = esc(_t(p.get("short_title") or p["title"], locale))
        plat_chips.append(
            f'<button type="button" class="mc-chip" data-filter-platform="{esc(p["id"])}" '
            f'title="{esc(_t(p["title"], locale))}">{icon_uses.get(p["id"], "")}<span>{short}</span></button>'
        )

    status_chips = [
        f'<button type="button" class="mc-chip is-active" data-filter-status="all">{label_all}</button>',
        *(
            f'<button type="button" class="mc-chip" data-filter-status="{k}">{esc(_t(statuses.get(k, k), locale))}</button>'
            for k in ("maintained", "unmaintained")
        ),
    ]

    row_htmls: list[str] = []
    for c in clients:
        name, status_key = c["name"], c.get("status", "maintained")
        raw_note = c.get("note")
        note_text = _t(notes_dict[raw_note], locale) if isinstance(raw_note, str) and raw_note in notes_dict else _t(raw_note, locale)
        c_plats = [pid for pid in c.get("platforms", []) if pid in plat_by_id]

        badges, terms = [], [name, note_text]
        for pid in c_plats:
            p = plat_by_id[pid]
            title = _t(p["title"], locale)
            terms.extend((title, pid))
            badges.append(
                f'<button type="button" class="mc-plat-badge" data-row-platform="{esc(pid)}" '
                f'title="{esc(title)}" aria-label="{esc(title)}">{icon_uses.get(pid, "")}</button>'
            )

        status_cls = "mc-status-maintained" if status_key == "maintained" else "mc-status-unmaintained"
        row_htmls.append(
            f'<tr class="mc-row" data-platforms="{esc(",".join(c_plats))}" data-status="{esc(status_key)}" '
            f'data-search="{esc(" ".join(terms).lower())}">'
            f'<td class="mc-col-name"><a href="{esc(c["url"])}" target="_blank" rel="noopener noreferrer">{esc(name)}</a></td>'
            f'<td class="mc-col-plats"><div class="mc-plat-list">{"".join(badges)}</div></td>'
            f'<td class="mc-col-status"><span class="mc-status-badge {status_cls}">{esc(_t(statuses.get(status_key, status_key), locale))}</span></td>'
            f'<td class="mc-col-note">{esc(note_text)}</td></tr>'
        )

    total = len(clients)
    init_count = count_tpl.replace("{shown}", str(total)).replace("{total}", str(total))
    ths = "".join(f"<th>{esc(_t(cols.get(k), locale) or k.title())}</th>" for k in ("project", "platforms", "status", "note"))

    return "\n".join([
        CLIENTS_STYLE,
        f'<div id="mc-clients-app" data-count-template="{count_tpl}">',
        sprite_svg,
        '<div class="mc-clients-toolbar">',
        f'<span class="mc-filter-label">{esc(_t(ui.get("filter_platform"), locale) or "Platform")}</span>'
        f'<div class="mc-chip-group">{"".join(plat_chips)}</div>',
        '<div class="mc-toolbar-divider"></div>',
        f'<span class="mc-filter-label">{esc(_t(ui.get("filter_status"), locale) or "Status")}</span>'
        f'<div class="mc-chip-group">{"".join(status_chips)}</div>',
        '<div class="mc-toolbar-divider"></div>',
        f'<div class="mc-search-bar"><input type="search" class="mc-search-input" data-filter-search '
        f'placeholder="{search_ph}" aria-label="{search_ph}" /><span class="mc-count" data-filter-count>{init_count}</span></div>',
        "</div>",
        '<div class="mc-clients-table-wrap"><table class="mc-clients-table">',
        f"<thead><tr>{ths}</tr></thead><tbody>",
        *row_htmls,
        f'<tr class="mc-empty-row mc-hidden"><td colspan="4">{esc(_t(ui.get("empty"), locale) or "No matching clients found")}</td></tr>',
        "</tbody></table></div></div>",
        CLIENTS_SCRIPT,
    ])


def on_page_markdown(markdown: str, *, page: Any, config: Any, files: Any) -> str:
    src_uri = page.file.src_uri.replace("\\", "/")
    if src_uri not in TARGET_PAGES:
        return markdown

    hide = list(page.meta.get("hide") or [])
    if "toc" not in hide:
        page.meta["hide"] = [*hide, "toc"]

    data_path = Path(config["docs_dir"]) / "startup" / "client" / "clients.yml"
    data = yaml.safe_load(data_path.read_text(encoding="utf-8"))
    rendered = _render_clients_widget(data, _detect_locale(src_uri, config))
    return MARKER_RE.sub(lambda _: rendered, markdown, count=1) if MARKER_RE.search(markdown) else f"{markdown.rstrip()}\n\n{rendered}\n"


def on_page_context(context: dict[str, Any], *, page: Any, config: Any, nav: Any) -> dict[str, Any]:
    src_uri = page.file.src_uri.replace("\\", "/")
    if src_uri in TARGET_PAGES and getattr(page, "edit_url", None):
        page.edit_url = re.sub(r"client(?:\.(?:en|ru))?\.md$", "clients.yml", page.edit_url)
    return context
