# PC-90986 — Finite stopping for a dry-friction string from a missing difference

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Selected timestamped actions](trace/actions.jsonl)

On the reflected circle of length $2L$ write $w=u'_0+u_1$. Mark the closed set $C$ of labels where neither a finite upper nor a finite lower bound for the distributional derivative holds on a neighborhood.

* For all bounded data the slope and velocity converge in essential supremum to an equilibrium slope and zero.
* If $C-C$ misses any point of the circle, the string stops in finite time. This includes countable $C$ and arbitrary bounded behavior confined to a closed arc shorter than $L$ with regular behavior elsewhere.
* One open arc of length $d$ avoiding $C$ gives a finite list of possible limits in the event of nonstopping. With $N=\lfloor 2L/d\rfloor$, either $E_0\le L^3/(24N^2)$ or $\int_0^{2L}|w|<L^2/(2N)$ guarantees finite stopping.

The unrestricted stopping question remains open in this work.

## Verification

The proof is analytic. To reproduce [the exact finite tests](check.txt), use Python 3.9 or later with assertions enabled. No external packages are needed.

~~~sh
python3 -B submission/check.py
~~~

The tests check a scalar pursuit identity, enumerate small piecewise constant curvature profiles, and check the signs of folded wave integrals on a rational grid. Several deliberately weakened hypotheses give counterexamples in these tests. They do not decide the continuum problem.

To typeset the note with Pandoc and pdfLaTeX, run

~~~sh
pandoc submission/proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.pdf
~~~

Tools included OpenAI Codex (gpt-6.3-astra high), Python, Pandoc, pdfLaTeX, Poppler, curl, GitHub tools and web search.
