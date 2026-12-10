# Dihedral full-shell arclength development and polar-dual waist designs

**Status: finite calculations completed.** The two successful jobs for each full-shell clock are the complete originally submitted seven-phase budgets. The separate pair of reciprocal-radius designs stopped at their independent six-mode audit before a physical word was accepted. No changed phase reached one ppm in all three Cartesian Gram rows. The rigorous area-preserving construction uses compactly supported repairs in the free annuli and is independent of these numerical fits.

## Frozen inputs

The radial calculations use the same physical R1600 sphere, the northern hemisphere, its equatorial reflection, and the R1639 global uniformization reconstruction. The original d4.py is restored by the recipe in each workflow from commit a5780616b4a4af4807f8f5c527ce3571f3aab957, workflow blob 0c016896f7903b14433810a37df75fbc97a67882. Its restored Git blob is 2efffc380c52163412bdde57330cb42f4157ed3e. Both jobs request the prior developed-deep-cap-2-48618968849 artifact from run 48618968849 and retain the original shell, installation, stdout, and independent Cartesian audits. The two words use (8,4,16,7) and (11,6,22,9) as their density and development orders, collars .075 and .12, material phases $j\pi/24$ for $0\le j\le6$, and 24 and 32 Gauss–Newton steps maximum. Each output audit evaluates Cartesian derivatives on the two grids (40,72) and (74,112).

The [adjacent reflection source](../scripts/r1665/diagonal_green.py) is the exact 21348-byte literal, Git blob af9f77c748dae3b363d670c2536f1c2ab42e85ce. The workflow larger-6b811939-one-actual-adjacent-material-reflection.yml at 4b79d82c5a9bdfeb71775930e51d77db32a2d3f1 runs both schedules. At the known initial phase the fine independent Gram operator errors were $1.651\,10^{-10}$ and $1.534\,10^{-10}$ or smaller. For each of the twelve changed fits both candidate starts exited with the positive-radius guard after the conic repair. No changed physical field passed to the Cartesian audit. The two jobs naturally completed and retained their actual arrays. [Original run 48642623127](https://github.com/Rogerhu12/math-research-public/actions/runs/48642623127)

| Word and job | diagonal_green.json SHA-256 | diagonal_green.npz SHA-256 |
|---|---|---|
| first, 149496029769 | fcf3284055b1789de2953586bbe02232e8a76c38bcb137c5b60fcf7243423718 | a28f67d166f4c905e2c2890a572d8ca5303f4f1ef0021831c7711f1ad72b3ad6 |
| second, 149496029287 | 450df604075f11986b11555e7b90eb360f96896f707859eee6025057830b7659 | 844a77641a17744e9381406d5f7d59fb126fdcda5d22be0aaf09010b41d6bc3e |

The [positive radial lift source](../scripts/r1665/positive_arclength.py) is the exact 20533-byte literal, Git blob 0d9bd9bb5237f125d5249871f90da005de6bc9a3. The workflow larger-6b811939-positive-lift-of-the-moving-arclength-waist.yml at 0d69fbaff78791feb3a432e13c4844d9e08d6095 uses the exact arclength-cuff displacement, a positive radial lift tapered through $2r^2/(1+r^2)$, both free real angular quadratures, and the focal residual. Both original schedules completed all seven phases and developed an actual closed spatial field at both audit grids for each phase. [Original run 48644315113](https://github.com/Rogerhu12/math-research-public/actions/runs/48644315113)

| Word and job | Fine-grid relative Gram operator error at $j=0,1,\ldots,6$ (rounded) | star_arclength.json SHA-256 | star_arclength.npz SHA-256 |
|---|---|---|---|
| first, 149502085600 | $1.5361\,10^{-10}$, 1.590, 1.569, .386, .412, .410, .389 | d698d48ba56a86bf0ce5d1690b6f7326520a3a32e0de92ea8450fd14b443f1d1 | 9b80c730dac482ba679f6bb2d80d02783535753fe72e5a8b53310ad292b3007c |
| second, 149502085182 | $1.4921\,10^{-10}$, 2.976, 1.473, 5.163, .307, .351, .358 | 282f542878fa32984959ba17c33c910d64dcdf51127a6e9f8bf0d4f93370427c | bb13851209b3926be0d42ceaa23b64f7ec82113eba0ace0ee3b66e9a20aae246 |

## Reciprocal-radius two-mode design

The [design source](../scripts/r1665/dual_design.py) is the exact 5726-byte literal, Git blob 594dd2ea4f3032ffd5751f186b6957ff2af0c5ea. Workflow larger-6b811939-broad-reciprocal-radius-double-waist-design.yml at 5797ba834fa553577fb9859eeccba044b7b300d7 contains both complete original schedules. Each uses $c=-1.5,-1,-.6,-.25,.1,.5,.9,1.4$, 25 values of $d$ between -3.8 and 3.8, and either $f=0$ or $f=-1.2,-.5,.6,1.3$. The first detected scalar bracket that reached geometry failed the independent six-mode re-integration tolerance $3\,10^{-7}$ in each job. No completed physical pair and no final output hash exist for these failing runs. The optimistic coarse root or the three downstream nominal amplitude choices cannot be recorded as geometric successes. [Original run 48642629584, jobs 149496050675 and 149496051198](https://github.com/Rogerhu12/math-research-public/actions/runs/48642629584)
