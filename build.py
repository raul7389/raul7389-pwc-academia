#!/usr/bin/env python3
import re, json, random, html, sys, os

SRC = os.path.join(os.path.dirname(__file__), "src")

def read(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        return f.read()

# ---------- Guide markdown -> HTML (lightweight) ----------
def md_to_html(md):
    lines = md.split("\n")
    out = []
    in_table = False
    table_rows = []
    in_list = False
    in_quote = False

    def flush_table():
        nonlocal in_table, table_rows
        if not table_rows:
            in_table = False
            return
        header = table_rows[0]
        body = table_rows[2:] if len(table_rows) > 1 else []
        out.append('<table class="gtbl">')
        out.append("<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in header) + "</tr></thead>")
        out.append("<tbody>")
        for row in body:
            out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
        out.append("</tbody></table>")
        table_rows = []
        in_table = False

    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    def close_quote():
        nonlocal in_quote
        if in_quote:
            out.append("</blockquote>")
            in_quote = False

    def inline(s):
        s = html.escape(s, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
        s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
        return s

    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()

        if stripped.startswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if re.match(r"^:?-+:?$", cells[0].replace(" ", "")) and all(re.match(r"^:?-+:?$", c.replace("","")) for c in cells):
                table_rows.append(cells)  # separator row kept as placeholder (index1)
            else:
                table_rows.append(cells)
            in_table = True
            continue
        elif in_table:
            flush_table()

        if stripped == "---":
            close_list(); close_quote()
            out.append("<hr>")
            continue
        if stripped == "":
            close_list(); close_quote()
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            close_list(); close_quote()
            level = len(m.group(1)) + 1  # shift so # -> h2 .. #### -> h5
            level = min(level, 6)
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            continue
        if stripped.startswith(">"):
            if not in_quote:
                close_list()
                out.append("<blockquote>")
                in_quote = True
            out.append(f"<p>{inline(stripped.lstrip('> ').strip())}</p>")
            continue
        else:
            close_quote()
        m = re.match(r"^[-*]\s+(.*)$", stripped)
        if m:
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(m.group(1))}</li>")
            continue
        m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m:
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(m.group(1))}</li>")
            continue
        close_list()
        if stripped.startswith("*") and stripped.endswith("*") and len(stripped) > 2:
            out.append(f"<p class='src'>{inline(stripped.strip('*'))}</p>")
            continue
        out.append(f"<p>{inline(stripped)}</p>")

    if in_table:
        flush_table()
    close_list(); close_quote()
    return "\n".join(out)

# ---------- Flashcards parser: "P:"/"R:" or "Q:"/"A:" pairs ----------
def parse_cards(md):
    cards = []
    q = None
    for raw in md.split("\n"):
        line = raw.strip()
        if not line:
            continue
        m = re.match(r"^(?:P|Q):\s*(.*)$", line)
        if m:
            q = m.group(1).strip()
            continue
        m = re.match(r"^(?:R|A):\s*(.*)$", line)
        if m and q is not None:
            cards.append([q, m.group(1).strip()])
            q = None
    return cards

# ---------- Quiz parser (clean format with ANSWER:/EXPLAIN:/HINT:) ----------
def parse_quiz(md, seed):
    rng = random.Random(seed)
    blocks = re.split(r"\n(?=\d+\.\s)", md.strip())
    questions = []
    for b in blocks:
        b = b.strip()
        if not b:
            continue
        m = re.match(r"^\d+\.\s*(.*?)\nA\)\s*(.*?)\nB\)\s*(.*?)\nC\)\s*(.*?)\nD\)\s*(.*?)\n(?:HINT:\s*(.*?)\n)?ANSWER:\s*([A-D])\s*\nEXPLAIN:\s*(.*)$", b, re.S)
        if not m:
            print("PARSE FAIL:\n", b[:200], file=sys.stderr)
            continue
        qtext, a, bb, c, d, hint, ans_letter, expl = m.groups()
        opts = [a.strip(), bb.strip(), c.strip(), d.strip()]
        idx = {"A":0,"B":1,"C":2,"D":3}[ans_letter]
        correct_text = opts[idx]
        order = [0,1,2,3]
        rng.shuffle(order)
        new_opts = [opts[i] for i in order]
        new_idx = new_opts.index(correct_text)
        questions.append({
            "q": qtext.strip(),
            "o": new_opts,
            "a": new_idx,
            "h": (hint or "").strip(),
            "e": (expl or "").strip(),
        })
    return questions

def build_day(day_id, label, topic_es, topic_en, module_es, module_en, seed):
    guide_es = md_to_html(read(f"{day_id}_guide_es.md"))
    guide_en = md_to_html(read(f"{day_id}_guide_en.md"))
    cards_es = parse_cards(read(f"{day_id}_cards_es.md"))
    cards_en = parse_cards(read(f"{day_id}_cards_en.md"))
    quiz_es = parse_quiz(read(f"{day_id}_quiz_es.md"), seed)
    quiz_en = parse_quiz(read(f"{day_id}_quiz_en.md"), seed)
    return {
        "id": day_id,
        "label": label,
        "topic": topic_es, "topic_en": topic_en,
        "module": module_es, "module_en": module_en,
        "guide": guide_es, "guide_en": guide_en,
        "cards": cards_es, "cards_en": cards_en,
        "quiz": quiz_es, "quiz_en": quiz_en,
    }

def build_exam(seed):
    quiz_es = parse_quiz(read("Exam_es.md"), seed)
    quiz_en = parse_quiz(read("Exam_en.md"), seed)
    assert len(quiz_es) == 50, len(quiz_es)
    assert len(quiz_en) == 50, len(quiz_en)
    return {
        "id": "Examen",
        "label": "Examen Final",
        "topic": "Examen Final Combinado — 50 preguntas, los 4 días",
        "topic_en": "Combined Final Exam — 50 questions, all 4 days",
        "module": "Evaluación Final",
        "module_en": "Final Assessment",
        "guide": "", "guide_en": "",
        "cards": [], "cards_en": [],
        "quiz": quiz_es, "quiz_en": quiz_en,
        "exam": True,
        "pass_pct": 85,
    }

days = [
    build_day("D1", "Día 1", "Integridad de Pozo, Barreras y Caso Macondo", "Well Integrity, Barriers and the Macondo Case",
              "Fundamentos y Barreras", "Fundamentals and Barriers", 101),
    build_day("D2", "Día 2", "WBEAC, Barreras por Operación, Responsabilidades y Caso Mar del Norte",
              "WBEAC, Barriers by Operation, Responsibilities and North Sea Case",
              "Fundamentos y Barreras", "Fundamentals and Barriers", 102),
    build_day("D3", "Día 3", "Presiones, Kicks, Métodos Convencionales y Kick Tolerance",
              "Pressures, Kicks, Conventional Methods and Kick Tolerance",
              "Control de Pozo Convencional", "Conventional Well Control", 103),
    build_day("D4", "Día 4", "Equipo, Shut-in, Migración de Gas y Métodos No Convencionales",
              "Equipment, Shut-in, Gas Migration and Unconventional Methods",
              "Control de Pozo Convencional", "Conventional Well Control", 104),
]
exam = build_exam(205)

data = {"days": days + [exam]}

out_path = os.path.join(os.path.dirname(__file__), "data.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)

# sanity report
for d in data["days"]:
    print(d["id"], "quiz_es:", len(d["quiz"]), "quiz_en:", len(d["quiz_en"]), "cards_es:", len(d["cards"]), "guide_len:", len(d["guide"]))
print("TOTAL bytes:", os.path.getsize(out_path))
