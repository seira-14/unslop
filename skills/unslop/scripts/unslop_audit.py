#!/usr/bin/env python3
"""unslop_audit — zero-dependency deterministic auditor for prose, UI, and code slop.

Supports three audit modes:
  - prose (.md, .txt, .tex, .rst, COMMIT_EDITMSG): runs 29 English regex checks drawn
    from the 38-pattern AI-writing catalogue, with domain profile carve-outs
    (blog, docs, academic, commit) and a sentence burstiness penalty. Lexical sets
    for Indonesian, Spanish, and Chinese are selected with --lang.
  - ui (.html, .css, .scss, .jsx, .tsx, .vue, .svelte): checks frontend UI slop
    (purple-blue gradients, Tailwind v4 theme gradients, Lorem Ipsum, decorative emoji
    icons, generic card shadows, unloaded Inter with font-sans, decorative pulse dots,
    clickable divs without role or tabIndex, unconstrained animations missing
    prefers-reduced-motion, apologetic error copy).
  - code (.py, .js, .ts, .mjs, .cjs, .go, .rs): checks LLM coding slop (silent
    exception swallowing, unimplemented stubs, elided code placeholders, AI narration
    comments, debug leftovers, TypeScript suppression shortcuts, chained type assertions).

Usage:
  python unslop_audit.py README.md
  python unslop_audit.py --profile=docs --strict README.md docs/
  python unslop_audit.py --against original.md --strict revised.md
  python unslop_audit.py --lang=id --strict artikel.md
  python unslop_audit.py --lang=es --strict articulo.md
  python unslop_audit.py --lang=zh --strict article.md
  python unslop_audit.py --mode=ui --strict src/
  python unslop_audit.py --mode=code --github src/
  python unslop_audit.py --mode=ui --sarif src/ > unslop-ui.sarif
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

PROSE_EXTS = {".md", ".markdown", ".txt", ".tex", ".rst", ".commit"}
UI_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
CODE_EXTS = {".py", ".js", ".ts", ".mjs", ".cjs", ".go", ".rs"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", "__pycache__", ".venv", "venv", ".next"}


@dataclass(frozen=True)
class ProsePattern:
    """Single regex-based AI-writing pattern with optional profile multipliers."""

    pid: int
    name: str
    regex: re.Pattern[str]
    weight: float = 1.0
    carveouts: dict[str, float] = field(default_factory=dict)

    def weight_for(self, profile: str) -> float:
        return self.weight * self.carveouts.get(profile, 1.0)


@dataclass(frozen=True)
class StaticRule:
    """Deterministic pattern rule for UI or code slop."""

    rule_id: str
    severity: str  # "warn" | "error"
    message: str
    regex: re.Pattern[str]


def _ic(pattern: str, flags: int = re.IGNORECASE) -> re.Pattern[str]:
    return re.compile(pattern, flags)


PROSE_PATTERNS: tuple[ProsePattern, ...] = (
    ProsePattern(1, "significance_inflation", _ic(r"\b(marking a pivotal moment|indelible mark|(?:evolving|digital|shifting) landscape|(?:key|pivotal) turning point|epochal shift)\b"), 1.6),
    ProsePattern(2, "notability_name_dropping", _ic(r"\b(featured in|covered by|leading expert|active social media presence)\b"), 1.0),
    ProsePattern(3, "superficial_ing_clause", _ic(r",\s*(highlighting|underscoring|emphasizing|symbolizing|reflecting|showcasing|demonstrating)\b"), 1.3),
    ProsePattern(4, "promotional_language", _ic(r"\b(nestled in the heart|breathtaking|stunning|vibrant|boasts?|renowned for|must[- ]visit|groundbreaking|seamless(?:ly)?|thrilled to unveil)\b"), 1.6),
    ProsePattern(5, "vague_attribution", _ic(r"\b(experts? (?:argue|believe|say|note)|industry (?:reports|observers)|some critics note)\b"), 1.5, {"commit": 0.0}),
    ProsePattern(6, "formulaic_challenges", _ic(r"\b(despite (?:its|these) challenges|continues to thrive|future outlook|future prospects)\b"), 1.5),
    ProsePattern(7, "borrowed_authority", _ic(r"\b(at its core|what really matters|the currency of|the architecture of|let that sink in)\b"), 1.6),
    ProsePattern(8, "ai_vocabulary", _ic(r"\b(delve[sd]?|delving|tapestry|testament|intricate|intricacies|interplay|pivotal|foster(?:s|ed|ing)?|garner(?:s|ed|ing)?|underscore[sd]?|elevate[sd]?)\b"), 1.2),
    ProsePattern(9, "copula_avoidance", _ic(r"\b(serves as|stands as|functions as)\s+(?:a|an|the)\b"), 0.9),
    ProsePattern(10, "negative_parallelism", _ic(r"\b(?:it['’]?s|this is)\s+not\s+(?:just|only|merely)\s+[^.!?\n]{1,60}[,;.]\s*(?:it['’]?s|but)\b"), 1.6),
    ProsePattern(11, "rule_of_three", _ic(r"\b[a-z]{3,},\s+[a-z]{3,},\s+and\s+[a-z]{3,}\b"), 0.5),
    ProsePattern(13, "false_ranges", _ic(r"\bfrom\s+(?:the\s+)?\w+\s+to\s+(?:the\s+)?\w+,\s+from\s+(?:the\s+)?\w+\s+to\s+(?:the\s+)?\w+\b"), 1.4),
    ProsePattern(14, "passive_voice", _ic(r"\b(is|are|was|were|been|being)\s+\w+ed\b"), 0.25, {"academic": 0.35}),
    ProsePattern(15, "stacked_hedging", _ic(r"\b(could potentially|might possibly|arguably might|may perhaps)\b"), 1.4),
    ProsePattern(16, "adverb_filler_bloat", _ic(r"\b(in order to|due to the fact that|at this point in time|in today['’]?s\s+\w+|let['’]?s dive in|here['’]?s the thing)\b"), 1.4),
    ProsePattern(17, "em_dash_overuse", re.compile(r"—"), 0.6, {"academic": 0.2}),
    ProsePattern(18, "boldface_decoration", re.compile(r"\*\*[^*\n]{1,35}\*\*"), 0.25, {"docs": 0.1}),
    ProsePattern(19, "inline_header_lists", re.compile(r"^\s*[-*]\s*\*\*[A-Z][^*\n]{1,40}\*\*[: ]", re.MULTILINE), 0.7, {"docs": 0.2}),
    ProsePattern(21, "emoji_bullets", re.compile(r"^\s*(?:[-*]\s*)?[\U0001f300-\U0001faff✅❌💡🚀🔥✨]", re.MULTILINE), 1.4),
    ProsePattern(24, "chatbot_artifacts", _ic(r"\b(great question!?|you['’]?re absolutely right|i hope this helps|happy to help|let me know if you['’]?d like|want me to go deeper|certainly[!,]\s+(?:here(?:'s| is)|below is)|as an ai(?: language model)?)\b"), 2.2),
    ProsePattern(25, "cutoff_disclaimers", _ic(r"\b(as of my (?:last )?(?:training|knowledge)|training cutoff)\b"), 2.0),
    ProsePattern(27, "meta_narration", _ic(r"\b(the rest of this (?:essay|post)|in this section,?\s+we['’]?ll|let me walk you through)\b"), 1.4),
    ProsePattern(29, "hyphenated_spam", _ic(r"\b(cross-functional|data-driven|battle-tested|ai-powered|client-facing|mission-critical|next-generation)\b"), 0.8),
    ProsePattern(30, "citation_laundering", _ic(r"\b(studies show|research (?:shows|suggests|indicates)|the literature reports)\b"), 1.5, {"blog": 0.5, "commit": 0.0}),
    ProsePattern(31, "manuscript_boilerplate", _ic(r"\b(to the best of our knowledge|fills a critical gap|lays the foundation for|of paramount importance)\b"), 1.8, {"blog": 0.4, "docs": 0.3, "commit": 0.0}),
    ProsePattern(32, "tutorial_scaffolding", _ic(r"\b(let['’]?s walk through|before we dive in|without further ado)\b"), 1.5),
    ProsePattern(34, "temporal_hedge_ladder", _ic(r"\b(at the time of writing|as of the present moment)\b"), 1.4),
    ProsePattern(36, "ai_commit_verbs", _ic(r"\b(improves? robustness|enhances? functionality|streamlines? workflow|leverages? \w+ to enhance)\b"), 1.8, {"blog": 0.5, "docs": 0.5, "academic": 0.4}),
    ProsePattern(37, "methodology_pseudo_precision", _ic(r"\b(rigorous analysis|comprehensive study|exhaustive review|meticulous examination|careful evaluation)\b"), 1.2),
)

# Language-neutral formatting checks reused by the Indonesian pattern set.
SHARED_FORMAT_PATTERN_IDS = frozenset({17, 18, 19, 21})

INDONESIAN_PROSE_PATTERNS: tuple[ProsePattern, ...] = (
    ProsePattern(
        101,
        "id_significance_inflation",
        _ic(
            r"\b(di era (?:digital|teknologi|modern) yang serba cepat(?: ini)?"
            r"|di tengah pesatnya (?:perkembangan|kemajuan) (?:teknologi|zaman)"
            r"|seiring (?:dengan )?(?:pesatnya )?perkembangan (?:teknologi|zaman)"
            r"|di zaman yang serba (?:cepat|digital)(?: ini)?"
            r"|membuka (?:babak|era) baru"
            r"|menjadi (?:tonggak|titik balik) (?:sejarah|penting)"
            r"|menghadirkan (?:angin segar|era baru))\b"
        ),
        1.8,
    ),
    ProsePattern(
        102,
        "id_negative_parallelism",
        _ic(
            r"\b(?:bukan|bukanlah|tidak|tak)\s+(?:sekadar|hanya|sebatas)\s+"
            r"[^.!?\n]{1,60}?[,;]?\s+(?:melainkan|tetapi|tapi|namun|bahkan)\b"
            r"|\blebih dari sekadar\b"
        ),
        1.6,
    ),
    ProsePattern(
        103,
        "id_chatbot_artifacts",
        _ic(
            r"\b(tentu(?: saja)?[!,]?\s+berikut(?: ini| adalah)?"
            r"|semoga (?:membantu|bermanfaat)"
            r"|jangan ragu untuk (?:bertanya|menghubungi)"
            r"|apakah (?:anda|kamu) ingin (?:saya|aku)"
            r"|senang bisa membantu"
            r"|dengan senang hati(?: saya)? (?:bantu|membantu))\b"
        ),
        2.0,
    ),
    ProsePattern(
        104,
        "id_borrowed_authority",
        _ic(
            r"\b(tidak dapat dipungkiri(?: bahwa)?"
            r"|tak dapat dipungkiri(?: bahwa)?"
            r"|tak bisa dipungkiri(?: bahwa)?"
            r"|sudah menjadi rahasia umum(?: bahwa)?)\b"
        ),
        1.6,
    ),
    ProsePattern(
        105,
        "id_promotional_language",
        _ic(
            r"\b(solusi (?:menyeluruh|terpadu|inovatif|terdepan)"
            r"|pendekatan (?:holistik|menyeluruh)"
            r"|transformasi digital"
            r"|revolusioner"
            r"|terdepan di (?:industri|bidangnya)"
            r"|kelas dunia"
            r"|tanpa cela"
            r"|wajib dimiliki"
            r"|pengalaman yang tak terlupakan"
            r"|mengubah (?:cara|wajah) (?:kerja|industri|dunia))\b"
        ),
        1.5,
    ),
    ProsePattern(
        106,
        "id_ai_vocabulary",
        _ic(
            r"\b(menyelami|menggali lebih dalam|menelusuri lebih dalam"
            r"|menjelajahi (?:dunia|kemungkinan)"
            r"|lanskap (?:digital|teknologi)"
            r"|merajut|menenun"
            r"|menjadi saksi(?: bisu)?"
            r"|berperan (?:penting|vital|krusial)"
            r"|memainkan peran (?:penting|vital|krusial)"
            r"|memegang peranan (?:penting|kunci))\b"
        ),
        1.2,
    ),
    ProsePattern(
        107,
        "id_throat_clearing",
        _ic(
            r"\b(penting untuk dicatat(?: bahwa)?"
            r"|perlu diketahui(?: bahwa)?"
            r"|patut dicatat(?: bahwa)?"
            r"|perlu diingat(?: bahwa)?"
            r"|tak hanya itu|tidak hanya itu|lebih jauh lagi"
            r"|tak berhenti sampai di situ)\b"
        ),
        1.1,
        {"docs": 0.5, "commit": 0.0},
    ),
    ProsePattern(
        108,
        "id_tutorial_scaffolding",
        _ic(
            r"\b(mari (?:kita )?(?:telusuri|bahas|selami|eksplorasi|lihat|simak)"
            r"|sebelum kita (?:masuk|bahas|mulai)"
            r"|tanpa berlama-lama lagi"
            r"|yuk,? (?:kita )?(?:simak|bahas))\b"
        ),
        1.5,
    ),
    ProsePattern(
        109,
        "id_fake_profundity",
        _ic(
            r"\b(pada akhirnya,? (?:semua|ini|hal ini) (?:tentang|adalah tentang)"
            r"|inti dari (?:segalanya|semua ini)"
            r"|inilah (?:inti|hakikat) dari"
            r"|yang (?:sebenarnya|paling) (?:penting|menentukan) adalah)\b"
        ),
        1.2,
    ),
    ProsePattern(
        110,
        "id_dramatic_closer",
        _ic(
            r"\b(biarkan(?: itu) (?:meresap|beresonansi)"
            r"|renungkan(?:lah)? (?:hal )?ini"
            r"|saatnya (?:kita )?(?:berubah|bangkit|melangkah)"
            r"|jadilah (?:bagian dari|yang pertama)"
            r"|bergabunglah (?:sekarang|bersama)"
            r"|wujudkan (?:impian|potensi)(?: anda|mu)?)\b"
        ),
        1.4,
    ),
    ProsePattern(
        111,
        "id_citation_laundering",
        _ic(
            r"\b(penelitian (?:menunjukkan|membuktikan|menyebutkan)"
            r"|studi (?:menunjukkan|membuktikan|menemukan)"
            r"|para ahli (?:menyebutkan|mengatakan|berpendapat)"
            r"|menurut (?:para )?ahli)\b"
        ),
        1.5,
        {"commit": 0.0, "docs": 0.6},
    ),
    ProsePattern(
        112,
        "id_methodology_puffery",
        _ic(
            r"\b(analisis yang (?:mendalam|komprehensif|rigor)"
            r"|kajian (?:menyeluruh|komprehensif|mendalam)"
            r"|pemahaman yang (?:mendalam|komprehensif)"
            r"|secara (?:komprehensif|holistik|mendalam))\b"
        ),
        1.3,
    ),
)

SPANISH_PROSE_PATTERNS: tuple[ProsePattern, ...] = (
    ProsePattern(
        201,
        "es_significance_inflation",
        _ic(
            r"\b(?:en la era (?:digital|tecnológica|de la información|actual)"
            r"|en el mundo (?:actual|digital|moderno)"
            r"|en la sociedad (?:actual|digital|moderna)"
            r"|marca(?:r)? un (?:antes y un después|hito)"
            r"|(?:deja|dejando) (?:una )?huella imborrable"
            r"|(?:el )?panorama (?:digital|cambiante|actual)"
            r"|punto de inflexión)\b"
        ),
        1.8,
    ),
    ProsePattern(
        202,
        "es_negative_parallelism",
        _ic(
            r"\b(?:no es solo|no solo es|no se trata solo de|no se trata únicamente de)\b"
            r"|\bmás que un(?:a)? (?:simple|mero|mera)\b"
        ),
        1.5,
    ),
    ProsePattern(
        203,
        "es_chatbot_artifacts",
        _ic(
            r"¡claro(?: que sí)?!?\s+aquí (?:tienes|está|te dejo)"
            r"|¡por supuesto!?\s+aquí"
            r"|espero que (?:esto|esta información|te sirva|ayude)"
            r"|no dudes en (?:preguntar|escribirme|contactarme)"
            r"|¿quieres que (?:profundice|amplíe|siga)"
            r"|con gusto te (?:ayudo|explico)"
        ),
        2.0,
    ),
    ProsePattern(
        204,
        "es_borrowed_authority",
        _ic(
            r"\b(?:no hay duda de que|sin lugar a dudas|es bien sabido que"
            r"|es un secreto a voces|todo el mundo sabe que)\b"
        ),
        1.6,
    ),
    ProsePattern(
        205,
        "es_promotional_language",
        _ic(
            r"\b(?:solución (?:integral|completa|definitiva|innovadora)"
            r"|(?:herramienta|experiencia) (?:revolucionaria|inolvidable|única)"
            r"|revolucionari[ao]s?"
            r"|de última generación|de clase mundial"
            r"|líder en (?:la industria|el mercado)"
            r"|sin precedentes|calidad excepcional|imprescindible)\b"
        ),
        1.5,
    ),
    ProsePattern(
        206,
        "es_ai_vocabulary",
        _ic(
            r"\b(?:sumerg(?:erse|irnos|ámonos|irse)|adentr(?:arse|arnos|émonos)"
            r"|zambull(?:irse|irnos)|explorar el mundo de"
            r"|(?:el )?panorama digital|tejer (?:una|la)|entrelazar"
            r"|juega(?:n)? un papel (?:crucial|fundamental|clave|importante)"
            r"|desempeña(?:n)? un papel (?:crucial|clave|fundamental))\b"
        ),
        1.2,
    ),
    ProsePattern(
        207,
        "es_throat_clearing",
        _ic(
            r"\b(?:cabe destacar que|es importante (?:señalar|mencionar|destacar) que"
            r"|vale la pena (?:mencionar|señalar|destacar) que"
            r"|hay que tener en cuenta que|dicho esto)\b"
        ),
        1.0,
        {"docs": 0.5, "commit": 0.0},
    ),
    ProsePattern(
        208,
        "es_tutorial_scaffolding",
        _ic(
            r"\b(?:vamos a (?:sumergirnos|explorar|adentrarnos|descubrir)"
            r"|antes de (?:empezar|comenzar|adentrarnos)"
            r"|sin más preámbulos"
            r"|en este (?:artículo|post|tutorial) vamos a"
            r"|te guiaré paso a paso)\b"
        ),
        1.5,
    ),
    ProsePattern(
        209,
        "es_fake_profundity",
        _ic(
            r"\b(?:en el fondo,? (?:todo )?se reduce a|al final del día"
            r"|lo verdaderamente importante es|en esencia,? se trata de"
            r"|la clave está en)\b"
        ),
        1.2,
    ),
    ProsePattern(
        210,
        "es_dramatic_closer",
        _ic(
            r"\b(?:déjalo asimilar|reflexiona sobre esto|el futuro es hoy"
            r"|es hora de dar el (?:salto|siguiente paso)"
            r"|únete a la revolución|haz realidad tus sueños"
            r"|desbloquea todo tu potencial)\b"
        ),
        1.4,
    ),
    ProsePattern(
        211,
        "es_citation_laundering",
        _ic(
            r"\b(?:los estudios (?:demuestran|muestran|indican)"
            r"|las investigaciones (?:demuestran|indican|sugieren)"
            r"|los expertos (?:aseguran|afirman|señalan)"
            r"|según (?:los )?expertos|está científicamente probado)\b"
        ),
        1.5,
        {"commit": 0.0, "docs": 0.6},
    ),
    ProsePattern(
        212,
        "es_methodology_puffery",
        _ic(
            r"\b(?:análisis (?:exhaustivo|riguroso|integral|minucioso)"
            r"|estudio (?:exhaustivo|riguroso|integral|minucioso)"
            r"|investigación (?:exhaustiva|rigurosa|integral|minuciosa)"
            r"|evaluación (?:integral|exhaustiva|minuciosa)"
            r"|comprensión holística|de manera integral)\b"
        ),
        1.3,
    ),
)

CHINESE_PROSE_PATTERNS: tuple[ProsePattern, ...] = (
    ProsePattern(
        301,
        "zh_significance_inflation",
        re.compile(
            r"在当今(?:这个)?(?:快速发展的|飞速发展的)?(?:数字|信息|科技)?(?:时代|世界)"
            r"|在数字化的浪潮中|具有里程碑意义|标志着(?:一个)?新的(?:时代|篇章)"
            r"|留下(?:了)?不可磨灭的印记|开启(?:了)?新的(?:篇章|纪元)"
        ),
        1.8,
    ),
    ProsePattern(
        302,
        "zh_negative_parallelism",
        re.compile(
            r"(?:不仅仅是|不只是|不仅是|不止于)[^。！？\n]{1,30}(?:而是|更是)"
            r"|与其说[^。！？\n]{1,30}不如说"
        ),
        1.6,
    ),
    ProsePattern(
        303,
        "zh_chatbot_artifacts",
        re.compile(
            r"当然可以[！!，,]|这是一个很好的问题"
            r"|希望(?:这些|以上)?(?:内容|信息)?(?:对你|对您)?(?:有所)?帮助"
            r"|如果(?:你|您)?还有(?:任何)?问题|随时(?:告诉|联系)我"
            r"|需要我(?:继续|进一步)(?:展开|解释)?吗|很(?:高兴|乐意)为(?:你|您)解答"
        ),
        2.0,
    ),
    ProsePattern(
        304,
        "zh_borrowed_authority",
        re.compile(r"众所周知|毫无疑问(?:地)?|不可否认(?:的是)?|毋庸置疑(?:的是)?|显而易见(?:的是)?"),
        1.5,
        {"docs": 0.5},
    ),
    ProsePattern(
        305,
        "zh_promotional_language",
        re.compile(
            r"一站式解决方案|全方位(?:的)?解决方案|革命性(?:的)?(?:突破|创新|产品)"
            r"|颠覆性(?:的)?(?:变革|创新)|划时代(?:的)?|世界级(?:的)?|无与伦比(?:的)?"
            r"|极致体验|不容错过|不可或缺的(?:利器|工具)|前所未有(?:的)?(?:体验|突破)"
        ),
        1.5,
    ),
    ProsePattern(
        306,
        "zh_ai_vocabulary",
        re.compile(
            r"深入探讨|深入剖析|深度解析|赋能|助力|打造(?:全)?新"
            r"|引领(?:未来|潮流|行业)|开启(?:了)?(?:新|全新)?的?篇章|描绘(?:出)?(?:宏伟)?蓝图"
            r"|保驾护航|至关重要|举足轻重|扮演着?(?:重要|关键|核心)的?角色"
            r"|(?:全新|崭新)的?(?:范式|篇章|纪元)"
        ),
        1.2,
    ),
    ProsePattern(
        307,
        "zh_throat_clearing",
        re.compile(r"值得注意的是|需要指出的是|必须指出的是|值得一提的是|不难(?:发现|看出)"),
        1.0,
        {"docs": 0.5, "commit": 0.0},
    ),
    ProsePattern(
        308,
        "zh_tutorial_scaffolding",
        re.compile(
            r"让我们(?:一起)?(?:来)?(?:探索|深入了解|揭开|看看)"
            r"|接下来(?:，)?(?:我们|让我们)一起|在开始之前|废话不多说|闲言少叙"
            r"|让我(?:们)?(?:一步步|带你)|带你(?:一探究竟|全面了解)"
        ),
        1.5,
    ),
    ProsePattern(
        309,
        "zh_fake_profundity",
        re.compile(
            r"归根结底[，,]?\s*(?:这|它)?(?:一切)?(?:都)?(?:是|在于)"
            r"|本质(?:上)?[，,]?\s*(?:就是|是)|真正重要的(?:是|在于)"
            r"|核心(?:在于|就是)|说到底[，,]"
        ),
        1.2,
        {"docs": 0.5},
    ),
    ProsePattern(
        310,
        "zh_dramatic_closer",
        re.compile(
            r"让(?:我们)?(?:共同|一起)?(?:拥抱|迎接|见证)(?:这个|新的|新)?(?:时代|未来|篇章)"
            r"|未来(?:已来|可期)|(?:是时候|现在正是)(?:行动|改变|拥抱)"
            r"|携手(?:共创|并进)|开启(?:属于你的|你的)?(?:新)?(?:旅程|篇章)"
            r"|梦想(?:的)?(?:起点|启航)"
        ),
        1.4,
    ),
    ProsePattern(
        311,
        "zh_citation_laundering",
        re.compile(
            r"研究表明|研究显示|数据显示|专家(?:指出|表示|认为)|调查(?:显示|表明)"
            r"|据统计|科学(?:研究)?(?:证明|表明)|有(?:研究|数据)(?:表明|显示)"
        ),
        1.5,
        {"commit": 0.0, "docs": 0.5},
    ),
    ProsePattern(
        312,
        "zh_methodology_puffery",
        re.compile(
            r"(?:全面|系统|深入|细致|严谨)(?:的)?(?:分析|研究|探讨|评估|梳理)"
            r"|(?:多维度|多角度|全方位)(?:的)?(?:剖析|考察|分析)"
        ),
        1.3,
    ),
)

UI_RULES: tuple[StaticRule, ...] = (
    StaticRule(
        "purple-gradient-slop",
        "error",
        "Avoid default AI purple-to-blue/pink gradient classes unless explicitly specified by the brand.",
        _ic(r"\bfrom-(?:purple|indigo|violet)-\d{2,3}[^\"'\n]*\bto-(?:blue|pink|cyan|fuchsia)-\d{2,3}\b"),
    ),
    StaticRule(
        "lorem-ipsum",
        "error",
        "Replace Lorem Ipsum placeholder text with real domain copy.",
        _ic(r"\blorem\s+ipsum\b"),
    ),
    StaticRule(
        "emoji-ui-icon",
        "warn",
        "Replace decorative Unicode emojis inside UI markup with a consistent SVG icon set.",
        re.compile(r">(?:[^<]{0,20})[🚀✨🔥💡🎉✅](?:[^<]{0,20})<"),
    ),
    StaticRule(
        "apologetic-error-copy",
        "warn",
        "Replace vague apologetic error copy ('Oops!') with specific cause and recovery action.",
        _ic(r"\b(oops!?\s+something went wrong|something went wrong!?)\b"),
    ),
    StaticRule(
        "generic-card-shadow",
        "warn",
        "Avoid repetitive default rgba(0,0,0,0.1) card shadows paired with generic card styling.",
        re.compile(r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.1\s*\)"),
    ),
    StaticRule(
        "default-inter-font",
        "warn",
        "Defaulting to Inter/Roboto without deliberate hierarchy often reads as templated UI.",
        _ic(r"font-family\s*:\s*['\"]?(?:Inter|Roboto)\b"),
    ),
    StaticRule(
        "decorative-pulse-bounce",
        "warn",
        "Avoid decorative animate-bounce / animate-pulse loops on static UI elements.",
        re.compile(r"\banimate-(?:bounce|pulse)\b"),
    ),
    StaticRule(
        "tailwind-theme-purple-gradient",
        "error",
        "Do not hard-code purple-to-blue gradients inside a Tailwind v4 @theme block; define neutral tokens or a brand-specific palette.",
        re.compile(
            r"@theme\b[^{]*\{[^}]*?(?:linear-gradient|radial-gradient)\s*\([^;]*?"
            r"(?:(?:purple|violet|indigo|fuchsia)[^;]*?(?:blue|cyan|pink|sky)"
            r"|(?:blue|cyan|pink|sky)[^;]*?(?:purple|violet|indigo|fuchsia))[^;]*?\)",
            re.IGNORECASE | re.DOTALL,
        ),
    ),
    StaticRule(
        "decorative-pulse-dot",
        "warn",
        "Remove decorative animate-pulse dots next to static labels; reserve pulse motion for real loading states and use role=\"status\" for live indicators.",
        re.compile(
            r"<span(?![^>]*\b(?:role=[\"']status[\"']|aria-live=))[^>]*\bclass=[\"'][^\"']*"
            r"(?:animate-pulse[^\"']*(?:rounded-full|size-\d|h-\d(?:\.\d)?\s+w-\d)"
            r"|(?:rounded-full|size-\d|h-\d(?:\.\d)?\s+w-\d)[^\"']*animate-pulse)"
            r"[^\"']*[\"'][^>]*>\s*</span>",
            re.IGNORECASE,
        ),
    ),
    StaticRule(
        "clickable-div",
        "warn",
        "Use a native <button> for click actions, or add role and tabIndex plus keyboard handling to a clickable <div>.",
        _ic(
            r"<div\b(?![^>]*(?:=>[^>]*)*\b(?:role\s*=|tabindex\s*=))[^>]*?"
            r"(?:\bonclick|\bon:click|@click)\s*="
        ),
    ),
)

CODE_RULES: tuple[StaticRule, ...] = (
    StaticRule(
        "silent-exception-swallow",
        "error",
        "Never swallow exceptions silently; handle the specific error or propagate it.",
        re.compile(r"except(?:\s+Exception)?\s*:\s*\n\s*pass\b|catch\s*\([^)]*\)\s*\{\s*\}"),
    ),
    StaticRule(
        "unfinished-stub",
        "error",
        "Replace placeholder NotImplementedError or TODO-only stubs with working implementation.",
        re.compile(r"\braise\s+NotImplementedError\b|(?:#|//)\s*(?:TODO|FIXME)\s*:?\s*(?:implement|add logic|handle)", re.IGNORECASE),
    ),
    StaticRule(
        "elided-code",
        "error",
        "Replace elided code placeholders such as '... existing code ...' with the actual implementation.",
        re.compile(
            r"(?im)(?://|#|/\*|\*|<!--)[ \t]*(?:\.{3,}|…)[ \t]*"
            r"(?:existing|rest of|remaining|unchanged|other|previous|omitted|elided|same|implementation|code)\b"
            r"|(?://|#|/\*|\*|<!--)[ \t]*"
            r"(?:rest of (?:the )?(?:code|file|implementation|function|method)|"
            r"existing code (?:stays|remains|follows|goes here))\b",
        ),
    ),
    StaticRule(
        "ai-narration-comment",
        "warn",
        "Cut chatty AI narration comments ('Here we...', 'In this step, we...'); explain why, not what.",
        re.compile(r"(?:#|//)\s*(?:Here we|Now we|In this (?:function|step|section),?\s+we|Let's)\b", re.IGNORECASE),
    ),
    StaticRule(
        "debug-console-leftover",
        "warn",
        "Remove leftover console.log debug statements before shipping.",
        re.compile(r"\bconsole\.log\s*\("),
    ),
    StaticRule(
        "type-suppression-shortcut",
        "warn",
        "Replace TypeScript suppression comments or any-casts with a typed fix or a comment stating the invariant.",
        re.compile(r"@ts-(?:ignore|nocheck)\b|\bas\s+any\b"),
    ),
    StaticRule(
        "chained-type-assertion",
        "warn",
        "Replace chained double type assertions through unknown with boundary parsing or a typed function.",
        re.compile(r"\bas\s+unknown\s+as\b"),
    ),
)


def detect_profile(path: Path) -> str:
    """Infer prose profile from filename or parent directory."""
    name = path.name.lower()
    parts = {p.lower() for p in path.parts}
    if name == "commit_editmsg" or name.endswith(".commit"):
        return "commit"
    if name.endswith(".tex") or "manuscript" in name or "thesis" in name or "paper" in name:
        return "academic"
    if name in {"readme.md", "readme.id.md", "changelog.md", "contributing.md"} or "docs" in parts or "references" in parts:
        return "docs"
    return "blog"


def detect_mode(path: Path) -> str:
    """Infer audit mode from file extension."""
    ext = path.suffix.lower()
    if ext in UI_EXTS:
        return "ui"
    if ext in CODE_EXTS:
        return "code"
    return "prose"


def strip_non_prose(text: str) -> str:
    """Remove YAML frontmatter, fenced code, inline code, blockquotes, and URLs."""
    text = re.sub(r"\A---\s*\n[\s\S]*?\n---\s*\n", "", text)
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"^\s*>.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"https?://\S+", "", text)
    return text


# These checks compare surface anchors rather than the meaning of the sentences.
_REVISION_ARTIFACT = re.compile(
    r"(?<!`)(?P<ticks>`+)(?!`)(?P<code>[^\n]*?)(?<!`)(?P=ticks)(?!`)"
    r"|(?P<url>https?://[^\s<>\"'`]+)"
    r"|(?P<flag>(?<![\w-])(?:--[A-Za-z][\w-]*|-[A-Za-z][A-Za-z0-9]*))",
)
_REVISION_NUMBER = re.compile(
    r"(?<!\w)(?P<number>[+−-]?(?:\d+(?:[.,]\d+)*|\.\d+)(?:[eE][+-]?\d+)?)"
    r"(?:[ \t]*(?P<unit>%|°[CF]|[kKMGT]i?B|[kKMGT]b|bytes?|B|"
    r"ns|µs|μs|ms|s|min|h|seconds?|minutes?|hours?|days?|weeks?|months?|years?|"
    r"mm|cm|km|m|mg|kg|g|mL|ml|L|Hz|kHz|MHz|GHz|W|kW|V|mV|A|mA|"
    r"USD|EUR|IDR|INR))?(?!\w)"
)
_REVISION_NEGATIONS = {
    "en": _ic(r"\b(?:not|no|never|neither|nor|without|cannot)\b|n['’]t\b"),
    "id": _ic(r"\b(?:tidak|tak|bukan|belum|jangan|tanpa)\b"),
    "es": _ic(r"\b(?:no|nunca|jamás|ni|sin|tampoco)\b"),
    "zh": re.compile(r"不|没|無|无|未|非|勿"),
}


def _revision_anchors(text: str, lang: str) -> tuple[Counter, int]:
    """Count literal prose anchors, including repeated occurrences."""
    text = re.sub(r"\A---[ \t]*\n[\s\S]*?\n---[ \t]*(?:\n|\Z)", "", text)
    text = re.sub(
        r"^ {0,3}(`{3,}|~{3,})[^\n]*\n[\s\S]*?(?:^ {0,3}\1[`~]*[ \t]*$|\Z)",
        "", text, flags=re.MULTILINE,
    )
    text = re.sub(r"^ {0,3}\d+[.)][ \t]+", "", text, flags=re.MULTILINE)
    anchors = Counter()

    def capture_artifact(match: re.Match) -> str:
        if match.group("code") is not None:
            kind, value = "inline-code", match.group("code")
            if value.startswith(" ") and value.endswith(" ") and value.strip():
                value = value[1:-1]
        elif match.group("url"):
            kind, value = "url", match.group("url").rstrip(".,;:!?")
            # Keep balanced parentheses in URLs while dropping Markdown delimiters.
            for opening, closing in (("(", ")"), ("[", "]"), ("{", "}")):
                while value.endswith(closing) and value.count(closing) > value.count(opening):
                    value = value[:-1]
            value = value.rstrip(".,;:!?")
        else:
            kind, value = "cli-flag", match.group("flag")
        anchors[kind, value] += 1
        return " " * len(match.group(0))

    prose = _REVISION_ARTIFACT.sub(capture_artifact, text)
    for match in _REVISION_NUMBER.finditer(prose):
        value = match.group("number")
        if match.group("unit"):
            value += " " + match.group("unit")
        anchors["number", value] += 1

    return anchors, len(_REVISION_NEGATIONS[lang].findall(prose))


def compare_revisions(original: str, revised: str, lang: str = "en") -> list[dict]:
    """Return missing anchors and changes in the count of negation markers."""
    before, before_negations = _revision_anchors(original, lang)
    after, after_negations = _revision_anchors(revised, lang)
    findings = []
    for (kind, value), count in sorted((before - after).items()):
        findings.append({
            "rule": f"missing-{kind}",
            "severity": "error",
            "excerpt": value,
            "count": count,
            "message": f"Missing {kind}: {value!r} ({count} occurrence(s))",
        })
    if before_negations != after_negations:
        change = after_negations - before_negations
        findings.append({
            "rule": "negation-count",
            "severity": "error" if change < 0 else "warn",
            "excerpt": f"{before_negations} -> {after_negations}",
            "count": abs(change),
            "message": f"Negation count changed from {before_negations} to {after_negations}.",
        })
    return findings


def compute_burstiness_cv(prose: str) -> float:
    """Return coefficient of variation (stdev / mean) of sentence word counts."""
    cleaned = re.sub(r"^#{1,6}\s+.*$", "", prose, flags=re.MULTILINE)
    sentences = [
        s.strip()
        for s in re.split(r"(?<=[.!?])\s+|\n\s*\n", cleaned)
        if len(s.split()) >= 3
    ]
    if len(sentences) < 4:
        return 1.0
    lengths = [len(s.split()) for s in sentences]
    mean_len = statistics.mean(lengths)
    if mean_len == 0:
        return 1.0
    return statistics.stdev(lengths) / mean_len


def line_number_for_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def prose_patterns_for(lang: str) -> tuple[ProsePattern, ...]:
    """Return the pattern set for a prose language code."""
    lexical_sets = {
        "id": INDONESIAN_PROSE_PATTERNS,
        "es": SPANISH_PROSE_PATTERNS,
        "zh": CHINESE_PROSE_PATTERNS,
    }
    if lang in lexical_sets:
        shared = tuple(p for p in PROSE_PATTERNS if p.pid in SHARED_FORMAT_PATTERN_IDS)
        return shared + lexical_sets[lang]
    return PROSE_PATTERNS


def audit_prose(path: Path, text: str, profile: str, lang: str = "en") -> dict:
    """Audit a prose file and return a 0-100 slop score plus pattern findings."""
    prose = strip_non_prose(text)
    word_count = max(len(prose.split()), 1)
    findings: list[dict] = []
    weighted_hits = 0.0

    for pat in prose_patterns_for(lang):
        w = pat.weight_for(profile)
        if w <= 0:
            continue
        matches = list(pat.regex.finditer(prose))
        if not matches:
            continue
        weighted_hits += len(matches) * w
        for m in matches[:3]:
            findings.append(
                {
                    "pattern": pat.name,
                    "pattern_id": pat.pid,
                    "line": line_number_for_offset(prose, m.start()),
                    "excerpt": m.group(0).strip(),
                    "weight": round(w, 2),
                }
            )

    burstiness_cv = round(compute_burstiness_cv(prose), 3)
    burstiness_penalty = 8.0 if burstiness_cv < 0.35 else 0.0
    if burstiness_penalty > 0:
        findings.append(
            {
                "pattern": "low_burstiness",
                "pattern_id": 99,
                "line": 1,
                "excerpt": f"sentence_cv={burstiness_cv} (< 0.35 uniform cadence)",
                "weight": 8.0,
            }
        )

    density_score = (weighted_hits / max(word_count / 100.0, 1.0)) * 14.0
    score = min(100, round(density_score + burstiness_penalty))

    verdict = (
        "clean"
        if score <= 20
        else "mild_residue"
        if score <= 40
        else "obvious_slop"
        if score <= 60
        else "heavy_slop"
    )

    return {
        "file": str(path),
        "mode": "prose",
        "profile": profile,
        "lang": lang,
        "words": word_count,
        "score": score,
        "verdict": verdict,
        "burstiness_cv": burstiness_cv,
        "findings": findings,
    }


def _scan_static_rules(path: Path, text: str, rules: tuple[StaticRule, ...], mode: str) -> dict:
    findings: list[dict] = []
    for rule in rules:
        for m in rule.regex.finditer(text):
            findings.append(
                {
                    "rule": rule.rule_id,
                    "severity": rule.severity,
                    "line": line_number_for_offset(text, m.start()),
                    "excerpt": m.group(0).strip().replace("\n", " ")[:80],
                    "message": rule.message,
                }
            )

    if mode == "ui" and path.suffix.lower() in {".css", ".scss"}:
        has_animation = bool(re.search(r"(@keyframes\b|animation\s*:)", text))
        if has_animation and "prefers-reduced-motion" not in text:
            findings.append(
                {
                    "rule": "missing-reduced-motion",
                    "severity": "error",
                    "line": 1,
                    "excerpt": "animation/@keyframes without prefers-reduced-motion",
                    "message": "Add @media (prefers-reduced-motion: reduce) when defining CSS animations.",
                }
            )

    if mode == "ui":
        font_sans = re.search(r"\bfont-sans\b", text)
        references_inter = re.search(r"\bInter\b", text)
        loads_inter = re.search(
            r"@font-face\b|fonts\.googleapis\.com|next/font|fontsource|@import\s+[^;]*Inter",
            text,
            re.IGNORECASE,
        )
        if font_sans and references_inter and not loads_inter:
            findings.append(
                {
                    "rule": "font-sans-inter-unloaded",
                    "severity": "warn",
                    "line": line_number_for_offset(text, font_sans.start()),
                    "excerpt": "font-sans paired with Inter without a font-face, next/font, or hosted loader",
                    "message": "Load Inter with next/font, @font-face, or a hosted stylesheet, or replace font-sans with a deliberate system or brand stack.",
                }
            )

    return {
        "file": str(path),
        "mode": mode,
        "errors": sum(1 for f in findings if f["severity"] == "error"),
        "warnings": sum(1 for f in findings if f["severity"] == "warn"),
        "findings": findings,
    }


def audit_ui(path: Path, text: str) -> dict:
    """Audit a frontend file for UI slop patterns and missing reduced-motion guards."""
    return _scan_static_rules(path, text, UI_RULES, "ui")


def audit_code(path: Path, text: str) -> dict:
    """Audit a source code file for LLM coding slop patterns."""
    return _scan_static_rules(path, text, CODE_RULES, "code")


def iter_target_files(paths: Iterable[str], mode: str) -> list[Path]:
    """Collect matching files from paths, skipping build/vendor directories."""
    allowed_map = {
        "prose": PROSE_EXTS,
        "ui": UI_EXTS,
        "code": CODE_EXTS,
        "auto": PROSE_EXTS | UI_EXTS | CODE_EXTS,
    }
    allowed_exts = allowed_map[mode]
    collected: list[Path] = []

    for raw in paths:
        p = Path(raw)
        if not p.exists():
            raise FileNotFoundError(f"Target path not found: {raw}")
        if p.is_file():
            collected.append(p)
            continue
        for child in sorted(p.rglob("*")):
            rel_parts = child.relative_to(p).parts
            if any(part in SKIP_DIRS for part in rel_parts):
                continue
            if child.is_file() and child.suffix.lower() in allowed_exts:
                collected.append(child)
    return collected


def run_audit(
    targets: list[str],
    mode: str = "auto",
    profile: str | None = None,
    max_score: int = 25,
    lang: str = "en",
    against: Path | None = None,
) -> tuple[list[dict], bool]:
    """Run audit across targets and return (results, passed)."""
    files = iter_target_files(targets, mode)
    results: list[dict] = []
    passed = True

    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        file_mode = detect_mode(f) if mode == "auto" else mode
        if file_mode == "ui":
            res = audit_ui(f, text)
            if res["errors"] > 0:
                passed = False
        elif file_mode == "code":
            res = audit_code(f, text)
            if res["errors"] > 0:
                passed = False
        else:
            prof = profile or detect_profile(f)
            res = audit_prose(f, text, prof, lang=lang)
            if res["score"] > max_score:
                passed = False
            if against is not None:
                findings = compare_revisions(
                    against.read_text(encoding="utf-8", errors="replace"), text, lang
                )
                res["comparison"] = {"original": str(against), "findings": findings}
                if any(f["severity"] == "error" for f in findings):
                    passed = False
        results.append(res)

    return results, passed


def print_github_annotations(results: list[dict], max_score: int) -> None:
    """Print GitHub Actions workflow annotations."""
    for res in results:
        if res["mode"] == "prose":
            if res["score"] > max_score:
                print(
                    f"::error file={res['file']},line=1::"
                    f"Prose slop score {res['score']}/100 exceeds threshold {max_score} ({res['verdict']})."
                )
            for f in res["findings"][:5]:
                print(f"::warning file={res['file']},line={f['line']}::[{f['pattern']}] {f['excerpt']}")
            for f in res.get("comparison", {}).get("findings", []):
                level = "error" if f["severity"] == "error" else "warning"
                message = f["message"].replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
                print(f"::{level} file={res['file']},line=1::[{f['rule']}] {message}")
        else:
            for f in res["findings"]:
                level = "error" if f["severity"] == "error" else "warning"
                print(f"::{level} file={res['file']},line={f['line']}::[{f['rule']}] {f['message']}")


def build_sarif(results: list[dict], max_score: int, passed: bool) -> dict:
    """Build a SARIF 2.1.0 document for all audit findings."""
    rules: dict[str, dict] = {}
    sarif_results: list[dict] = []

    def rule_index(rule_id: str, description: str, level: str, tag: str) -> int:
        if rule_id not in rules:
            rules[rule_id] = {
                "id": rule_id,
                "name": rule_id.replace("/", "-"),
                "shortDescription": {"text": description},
                "defaultConfiguration": {"level": level},
                "properties": {"tags": [tag, "ai-slop"]},
            }
        return list(rules).index(rule_id)

    def add_result(
        rule_id: str,
        description: str,
        level: str,
        result_message: str,
        location: dict,
        tag: str,
        properties: dict | None = None,
    ) -> None:
        idx = rule_index(rule_id, description, level, tag)
        result = {
            "ruleId": rule_id,
            "ruleIndex": idx,
            "level": level,
            "message": {"text": result_message},
            "locations": [{"physicalLocation": location}],
        }
        if properties:
            result["properties"] = properties
        sarif_results.append(result)

    for res in results:
        uri = Path(res["file"]).as_posix()
        if res["mode"] == "prose":
            for finding in res["findings"]:
                location = {
                    "artifactLocation": {"uri": uri},
                    "region": {"startLine": max(1, int(finding["line"]))},
                }
                weight = float(finding.get("weight", 0))
                add_result(
                    f"unslop/prose/{finding['pattern']}",
                    f"Prose slop pattern: {finding['pattern']}",
                    "warning" if weight >= 1.5 else "note",
                    f"[{finding['pattern']}] {finding['excerpt']}",
                    location,
                    "prose",
                    {"patternId": finding.get("pattern_id"), "weight": finding.get("weight")},
                )
            for finding in res.get("comparison", {}).get("findings", []):
                add_result(
                    f"unslop/revision/{finding['rule']}",
                    f"Revision check: {finding['rule']}",
                    "error" if finding["severity"] == "error" else "warning",
                    finding["message"],
                    {"artifactLocation": {"uri": uri}, "region": {"startLine": 1}},
                    "revision",
                    {"excerpt": finding["excerpt"], "count": finding["count"],
                     "original": res["comparison"]["original"]},
                )
            if res["score"] > max_score:
                location = {"artifactLocation": {"uri": uri}, "region": {"startLine": 1}}
                add_result(
                    "unslop/prose/score-threshold",
                    "Prose slop score exceeds the configured threshold.",
                    "error",
                    f"Prose slop score {res['score']}/100 exceeds threshold {max_score} ({res['verdict']}).",
                    location,
                    "prose",
                    {"score": res["score"], "threshold": max_score, "verdict": res["verdict"]},
                )
        else:
            for finding in res["findings"]:
                location = {
                    "artifactLocation": {"uri": uri},
                    "region": {"startLine": max(1, int(finding["line"]))},
                }
                level = "error" if finding["severity"] == "error" else "warning"
                add_result(
                    f"unslop/{res['mode']}/{finding['rule']}",
                    finding["message"],
                    level,
                    f"[{finding['rule']}] {finding['message']}",
                    location,
                    res["mode"],
                    {"severity": finding["severity"], "excerpt": finding["excerpt"]},
                )

    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "unslop_audit",
                        "informationUri": "https://github.com/seira-14/unslop",
                        "rules": list(rules.values()),
                    }
                },
                "automationDetails": {"id": "unslop/audit"},
                "invocations": [{"executionSuccessful": True}],
                "results": sarif_results,
                "properties": {
                    "passed": passed,
                    "proseMaxScore": max_score,
                    "uiCodeMaxErrors": 0,
                },
            }
        ],
    }


def print_human_report(results: list[dict], max_score: int) -> None:
    """Render concise terminal report."""
    for res in results:
        if res["mode"] == "prose":
            lang_note = "" if res.get("lang", "en") == "en" else f", lang={res['lang']}"
            print(
                f"[PROSE:{res['profile']}] {res['file']} -> "
                f"score={res['score']}/100 ({res['verdict']}, cv={res['burstiness_cv']}, words={res['words']}{lang_note})"
            )
            for f in res["findings"][:8]:
                print(f"  L{f['line']} [{f['pattern']}] {f['excerpt']}")
            if "comparison" in res:
                comparison = res["comparison"]
                print(f"  [REVISION] against {comparison['original']}")
                if not comparison["findings"]:
                    print("    No missing anchors or negation-count changes.")
                for f in comparison["findings"]:
                    print(f"    ({f['severity']}) [{f['rule']}] {f['message']}")
        else:
            tag = res["mode"].upper()
            print(f"[{tag}] {res['file']} -> errors={res['errors']}, warnings={res['warnings']}")
            for f in res["findings"][:8]:
                print(f"  L{f['line']} ({f['severity']}) [{f['rule']}] {f['message']}")
    if not results:
        print("No matching prose, UI, or code files found.")
    else:
        print(f"\nThreshold: prose <= {max_score}/100, UI/code errors == 0.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit prose, UI, and code files for AI slop.")
    parser.add_argument("targets", nargs="+", help="Files or directories to audit")
    parser.add_argument("--mode", choices=["auto", "prose", "ui", "code"], default="auto")
    parser.add_argument("--profile", choices=["blog", "docs", "academic", "commit"], default=None)
    parser.add_argument(
        "--lang",
        choices=["en", "id", "es", "zh"],
        default="en",
        help="Prose pattern language: en (default), id (Indonesian), es (Spanish), or zh (Chinese)",
    )
    parser.add_argument("--max-score", type=int, default=25, help="Max allowed prose slop score (default: 25)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument("--sarif", action="store_true", help="Output SARIF 2.1.0 for code scanning")
    parser.add_argument("--github", action="store_true", help="Output GitHub Actions annotations")
    parser.add_argument("--against", type=Path, help="Compare one revised prose file against an original")
    parser.add_argument("--strict", action="store_true", help="Exit 2 on a failed audit or missing revision anchors")
    args = parser.parse_args(argv)

    if args.against is not None:
        if args.mode not in {"auto", "prose"} or len(args.targets) != 1:
            parser.error("--against requires exactly one revised prose file")
        revised = Path(args.targets[0])
        for path in (args.against, revised):
            if not path.is_file() or detect_mode(path) != "prose":
                parser.error(f"--against requires existing prose files: {path}")

    try:
        results, passed = run_audit(
            args.targets,
            mode=args.mode,
            profile=args.profile,
            max_score=args.max_score,
            lang=args.lang,
            against=args.against,
        )
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"passed": passed, "results": results}, indent=2))
    elif args.sarif:
        print(json.dumps(build_sarif(results, args.max_score, passed), indent=2))
    elif args.github:
        print_github_annotations(results, args.max_score)
    else:
        print_human_report(results, args.max_score)

    if args.strict and not passed:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
