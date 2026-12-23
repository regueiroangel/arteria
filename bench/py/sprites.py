"""Exports the two titles as PIL draws them (once per process in every version), for the prototype."""
import sys
from common import ce
for w, name in (("UNA TECLA.", "tecla"), ("UN TECLADO.", "teclado")):
    ce.text_img(w, ce.fit_scale(w, 15), ce.COLORS["WHITE"]).save(f"{sys.argv[1]}/{name}.png")
