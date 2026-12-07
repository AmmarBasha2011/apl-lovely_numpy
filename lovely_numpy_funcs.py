"""مولّد تلقائياً — مكتبة lovely_numpy لـ APL.

مكتبة lovely_numpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lovely_numpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOVELY_NUMPY_FUNCS = {
    "لوفيلي_نومبي_ريبر_بلت_بلوت": "lovely_numpy.repr_plt.plot",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_بدف": "lovely_numpy.repr_plt.plot_pdf",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_بروكسي": "lovely_numpy.repr_plt.PlotProxy",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_بروكسي_فيج": "lovely_numpy.repr_plt.PlotProxy.fig",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_سيجماس": "lovely_numpy.repr_plt.plot_sigmas",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_مينماكس": "lovely_numpy.repr_plt.plot_minmax",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_نص": "lovely_numpy.repr_plt.plot_str",
    "لوفيلي_نومبي_ريبر_بلت_بلوت_هيستوجرام": "lovely_numpy.repr_plt.plot_histogram",
    "لوفيلي_نومبي_ريبر_بلت_جد_كسليمس": "lovely_numpy.repr_plt.find_xlims",
    "لوفيلي_نومبي_ريبر_بلت_فيج_بلوت": "lovely_numpy.repr_plt.fig_plot",
    "لوفيلي_نومبي_ريبر_بلت_نورمال_بدف": "lovely_numpy.repr_plt.normal_pdf",
    "لوفيلي_نومبي_ريبر_تشانس_تشان_بروكسي": "lovely_numpy.repr_chans.ChanProxy",
    "لوفيلي_نومبي_ريبر_تشانس_تشان_بروكسي_فيج": "lovely_numpy.repr_chans.ChanProxy.fig",
    "لوفيلي_نومبي_ريبر_تشانس_تشانس": "lovely_numpy.repr_chans.chans",
    "لوفيلي_نومبي_ريبر_تشانس_فيج_تشانس": "lovely_numpy.repr_chans.fig_chans",
    "لوفيلي_نومبي_ريبر_رجب_RGB_بروكسي": "lovely_numpy.repr_rgb.RGBProxy",
    "لوفيلي_نومبي_ريبر_رجب_RGB_بروكسي_فيج": "lovely_numpy.repr_rgb.RGBProxy.fig",
    "لوفيلي_نومبي_ريبر_رجب_رجب": "lovely_numpy.repr_rgb.rgb",
    "لوفيلي_نومبي_ريبر_رجب_فيج_رجب": "lovely_numpy.repr_rgb.fig_rgb",
    "لوفيلي_نومبي_ريبر_نص_شورت_دتيب": "lovely_numpy.repr_str.short_dtype",
    "لوفيلي_نومبي_ريبر_نص_لوفيلي": "lovely_numpy.repr_str.lovely",
}

LOVELY_NUMPY_CONSTS = {
}

IMPORT_MODULES = ['lovely_numpy', 'lovely_numpy.lo', 'lovely_numpy.repr_chans', 'lovely_numpy.repr_plt', 'lovely_numpy.repr_rgb', 'lovely_numpy.repr_str', 'lovely_numpy.utils.colormap', 'lovely_numpy.utils.config', 'lovely_numpy.utils.pad', 'lovely_numpy.utils.tile2d', 'lovely_numpy.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:lovely_numpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOVELY_NUMPY_HELP = [
    "# lovely_numpy - مكتبة lovely_numpy للغة APL",
]

_LOVELY_NUMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lovely_numpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOVELY_NUMPY_CONSTS:
        return LOVELY_NUMPY_CONSTS[word]
    if word in LOVELY_NUMPY_FUNCS:
        return LOVELY_NUMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOVELY_NUMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOVELY_NUMPY_TOKEN.sub(_lovely_numpy_replace, text)
