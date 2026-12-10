import json, math, pathlib, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = pathlib.Path(__file__).resolve().parents[1]
DADOS = RAIZ.parent / "atividade-3" / "dados-salas"
SAIDA = RAIZ / "images"
AGENTE, HUMANO, CINZA, TEXTO = "#c0392b", "#16857a", "#8a8f98", "#222222"
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Times", "STIXGeneral", "DejaVu Serif"],
                     "mathtext.fontset": "stix", "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "axes.edgecolor": "#555555",
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "pdf.fonttype": 42})

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)

def contagens(arquivo, autor, grupo):
    d = json.load(open(DADOS / arquivo))
    apelidos = {p["id"]: p["apelido"] for p in d["participantes"].values()}
    R = d["respondentes"]
    c = [0, 0, 0, 0]
    for j in d["julgamentos"]:
        e_autor = apelidos[j["juiz_id"]] == autor
        if grupo == "autor" and not e_autor or grupo == "leigos" and e_autor:
            continue
        agente = R[j["respondente_id"]]["tipo"] == "agente"
        maquina = j["veredito"] == "maquina"
        c[0 if agente else 2] += 1
        c[1 if agente else 3] += maquina
    return c

def soma(*cs):
    return [sum(x) for x in zip(*cs)]

linhas = [
    ("R4, sala completa", contagens("sala-TJCH.json", "alpha", "todos")),
    ("R4, sem o autor", contagens("sala-TJCH.json", "alpha", "leigos")),
    ("R3, sem o autor", contagens("sala-BBGV.json", "vafs", "leigos")),
    ("Leigos, R3+R4", soma(contagens("sala-TJCH.json", "alpha", "leigos"), contagens("sala-BBGV.json", "vafs", "leigos"))),
    ("Autor, R3+R4", soma(contagens("sala-TJCH.json", "alpha", "autor"), contagens("sala-BBGV.json", "vafs", "autor"))),
]
fig, ax = plt.subplots(figsize=(3.5, 2.7))
for i, (rotulo, (na, pa, nh, ah)) in enumerate(linhas):
    y = -i
    for k, n, cor, dy, marca in ((pa, na, AGENTE, 0.15, "o"), (ah, nh, HUMANO, -0.15, "s")):
        lo, hi = wilson(k, n)
        ax.plot([lo * 100, hi * 100], [y + dy] * 2, color=cor, lw=1.1)
        ax.plot([k / n * 100], [y + dy], marca, color=cor, ms=4)
        ax.text(hi * 100 + 1.5, y + dy, f"{k}/{n}", va="center", fontsize=6.5, color=TEXTO)
ax.axhline(-3.5, color=CINZA, lw=0.5, ls=":")
ax.set_yticks([-i for i in range(len(linhas))], [l[0] for l in linhas])
ax.set_xlim(0, 112); ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
ax.set_xlabel("Vereditos \u201cmáquina\u201d (ponto) e IC95% de Wilson")
ax.plot([], [], "o", color=AGENTE, ms=4, label="sobre agentes (detecção)")
ax.plot([], [], "s", color=HUMANO, ms=4, label="sobre humanos (falsa acusação)")
ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=2, frameon=False, handletextpad=0.3, columnspacing=1.0, borderaxespad=0.1)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.tick_params(axis="y", length=0)
fig.tight_layout(pad=0.3)
fig.savefig(SAIDA / "fig-subestudo.pdf"); plt.close(fig)

rodadas = [("R1\n4/11", 1.0, None, "5+4"), ("R2\n25/11", 6 / 10, 0.8, "2+4"), ("R3\n26/11", 8 / 15, 0.6, "3+3"), ("R4\n10/12", 18 / 40, 0.5, "5+8")]
fig, ax = plt.subplots(figsize=(3.5, 1.9))
for i, (rot, ac, reg, _) in enumerate(rodadas):
    ax.bar(i, ac * 100, width=0.55, color=CINZA if i == 0 else AGENTE, alpha=0.85)
    topo = max(ac, reg or 0) * 100
    ax.text(i, topo + 3, f"{ac*100:.0f}%", ha="center", fontsize=7)
    if reg is not None:
        ax.plot([i - 0.36, i + 0.36], [reg * 100] * 2, color=TEXTO, lw=1.2)
ax.plot([], [], color=TEXTO, lw=1.2, label="régua do acaso")
ax.legend(loc="upper right", frameon=False)
ax.set_xticks(range(4), [f"{r[0]}\n({r[3]})" for r in rodadas])
ax.set_ylim(0, 115); ax.set_yticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
ax.set_ylabel("Acerto dos vereditos")
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
fig.tight_layout(pad=0.3)
fig.savefig(SAIDA / "fig-rodadas.pdf"); plt.close(fig)
print("ok")
