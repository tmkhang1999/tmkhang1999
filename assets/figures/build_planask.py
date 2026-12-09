"""Build assets/planask-chat.svg and assets/planask-chat-dark.svg (animated, for the profile README).

Storyboard follows Figure 2 of the PlanAsk README: grounding in code, one model call (the
action step) picks a query spec, its own SQL, a question back or a plain reply; specs become
SQL in code, model SQL passes a guard; the query runs on views of this event and the rows are
checked before the answer. Lavender = plain code, peach = the model call, butter = no query runs,
mint = the answer (the same roles as the PlanAsk README and the portfolio demos).

Usage: python build_planask.py   (writes both themes next to this folder)
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svg_anim import Anim, Fig  # noqa: E402  (copy of the visual-figure-style engine)

DESC = ("How PlanAsk, the second version of the PlanZ AI backend, answers a chat message. "
        "Code first finds the names, dates and amounts the message points to in the event's data. "
        "One model call then picks a query spec, its own SQL, a question back or a plain reply. "
        "Code turns a spec into SQL, and model SQL must pass a guard. The query runs on views "
        "limited to this event, code checks the rows, and the answer is written.")


def branch(y_from, y_to, x0, x_turn, x1):
    """Right-angle route with small rounded bends from (x0, y_from) to (x1, y_to)."""
    if abs(y_to - y_from) < 1:
        return "M%d %d H%d" % (x0, y_from, x1)
    s = 1 if y_to > y_from else -1
    return ("M%d %d H%d Q%d %d %d %d V%d Q%d %d %d %d H%d"
            % (x0, y_from, x_turn - 10, x_turn, y_from, x_turn, y_from + 10 * s,
               y_to - 10 * s, x_turn, y_to, x_turn + 10, y_to, x1))


def build(theme, out):
    a = Anim(loop=9.0)
    fig = Fig(1000, 330, "How PlanAsk answers a chat message", DESC, a, theme=theme)
    t2 = fig.th["text2"]

    fig.node(20, 120, 120, 76, "neutral", t=0.3, label="Message", sub="VI or EN")
    fig.edge("M140 158 H166", 0.5, 0.9)
    fig.node(170, 120, 140, 76, "lavender", t=1.0, label="Grounding", sub="names, dates")
    fig.edge("M310 158 H336", 1.2, 1.6)
    fig.node(340, 114, 140, 88, "peach", t=1.7, label="Action step", sub="one model call")

    rows = [("Query spec", "code writes SQL", 30, False),
            ("Model SQL", "through a guard", 100, False),
            ("Question back", "names the options", 170, True),
            ("Plain reply", "no query", 240, True)]
    for label, sub, y, dashed in rows:
        cy = y + 28
        fig.edge(branch(158, cy, 480, 505, 526), 1.9, 2.4, dot=(not dashed))
        fig.node(530, y, 150, 56, "butter" if dashed else "neutral", t=2.5, label=label, sub=sub, dashed=dashed)

    fig.edge(branch(58, 100, 680, 705, 726), 2.8, 3.3)
    fig.edge(branch(128, 100, 680, 705, 726), 2.8, 3.3, dot=False)
    fig.node(730, 62, 130, 76, "lavender", t=3.4, label="Run, check", sub="event views")
    fig.edge("M860 100 H876", 3.6, 4.0)
    fig.node(880, 62, 100, 76, "mint", t=4.1, label="Answer", sub="+ its reading")

    fig.text(730, 228, "Questions back and plain", 15, anchor="start", fill=t2)
    fig.text(730, 248, "replies go straight to the user.", 15, anchor="start", fill=t2)
    fig.text(20, 316, "Lavender: plain code. Peach: the one model call. Butter: no query runs. Mint: the answer.",
             15, anchor="start", fill=t2)
    fig.save(out)


if __name__ == "__main__":
    assets = os.path.dirname(HERE)
    build("light", os.path.join(assets, "planask-chat.svg"))
    build("dark", os.path.join(assets, "planask-chat-dark.svg"))
