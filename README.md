# The lines every rational test misses

**JSP-000024 · [MathDB #315900](https://mathdb.com/p/cc18e56b7cd1) · Exposition · [v1.0.0](https://github.com/YuqiM/ISP-MissingLines/releases/tag/v1.0.0)**

Every nonzero rational input passes a two-column span test. Two real lines still defeat it. A recurrence with alternating signs reveals exactly how fast the reconstruction cost grows.

[Read the illustrated essay](Essay.pdf) · [Watch or download the 1:59 film](https://raw.githubusercontent.com/YuqiM/ISP-MissingLines/v1.0.0/Film.mp4) · [Offline lab](Lab.html) · [Lean exercises](Lesson.lean)

## Run the experiment

Download the [edition as a ZIP](https://github.com/YuqiM/ISP-MissingLines/archive/refs/tags/v1.0.0.zip), extract it, and open Lab.html in a modern browser. No network connection or installation is needed. Move from 3/2 to 7/5. The required gain switches from −4 to 25. Ask which part of a dense test would have to be uniform.

The [English transcript](narration.txt) and [WebVTT captions](Film.en.vtt) accompany the narrated film. It also has visible subtitles. Publication time in UTC is recorded on the GitHub release.

## Scope and credit

Claude (Anthropic), [A counterexample to the invariant subspace problem on ℓ²](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces). The essay follows the projected vectors through the proposed final contradiction.

The full result is presented as an external claim. These materials seek Exposition credit only and make no claim to the original solution, a full formalization, independent validation, peer review, committee selection or an award. Further references are on page five.

**Checked here.** Natural-number descent, the real eigenline and two-step identities, reconstruction, necessity of the gain, and the recurrence arithmetic. The lab checks 25 steps using exact integers.

## Reproduce the checks

With elan, Git, curl, Python 3, Node.js 20+ and GNU coreutils installed, run these commands from the repository root.

```bash
sha256sum -c SHA256SUMS
lake exe cache get $(awk '/^import Mathlib[.]/{print $2}' Lesson.lean | sort -u)
bash verify.sh
```

The Lean toolchain and Mathlib revision are pinned. The verifier builds Lesson, reruns Lean with warnings as errors, compares [the axiom report](axioms.txt) for all 7 named theorems against the expected record and allows only propext, Classical.choice and Quot.sound. It then runs the calculation tests and an initial render with a mock canvas. For just the lab, run `node test.cjs`.

For optional media rebuilds use a separate copy. Run pdfLaTeX twice on [Essay.tex](Essay.tex) with Latin Modern, TikZ, fancyhdr and the indicated packages. The [renderer](make_film.py) uses Pillow, FFmpeg, DM Sans, Fraunces and DejaVu Sans. Set FONT_ROOT to the parent of the font directories shown in the script. The default render overwrites Film.mp4 with a silent captioned cut. To include narration give it a text file with the paths of two consecutive 56-second WAVs. Voice stems are excluded. Checksums identify the published files.

## Authorship and reuse

Yuqi Meng initiated the project, chose the Exposition track and directed publication. ChatGPT generated the mathematical exposition, examples, Lean exercises, software, tests, diagrams and film with synthetic narration. The verification described here is internal.

Code is distributed under [Apache 2.0](LICENSE). Original explanatory text, figures and film are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Third-party work retains its own terms.
