# The lower shoulder's second harmonic carries the leading measured capacitary flux discrepancy

The two independently evaluated boundary matrix pairs from run 47449811738 were read directly. For each rim and each angular order 1–4 we paired the constant-difference trace with a trace on that rim, then optimized over all four orders, and finally tested disjoint sets of angular frequencies. These pairs have zero Dirichlet energy cross term for every rotational annulus, irrespective of the conformal modulus or the permitted terminal phase.

| Tested trace groups | First stored matrix pair | Second stored matrix pair |
|---|---:|---:|
| Capacity and lower-rim harmonic 2 | .02474613 | .02474696 |
| Capacity and lower-rim harmonic 4 | .00460442 | .00487779 |
| Capacity and all four lower-rim harmonics | .02543904 | .02547591 |
| Capacity and all nonconstant traces on both rims | .02550854 | .02556553 |
| Best tested disjoint grouping, orders 0 and 3 against 1, 2 and 4 | .02550864 | .02556607 |

The entries are rounded down from exact rational lower bounds computed on the saved matrices. The lower-rim harmonics 1 and 3, and all four frequencies on the upper rim considered separately or together against the capacity trace, gave nonpositive lower bounds in this test. This localizes the observed boundary response to the lower shoulder–annulus connection. The harmonic-measure flux on that rim depends on the geometry of the whole intervening annulus and can change when the physical surface changes away from the rim.

For each pair the real-valued search selects the direction with the most separated two energy intervals. The witness vectors are rounded to multiples of $2^{-37}$ and evaluated against the exact dyadics in each stored matrix. Integer dot products and upward rational square roots give the final lower bounds, rounded down to a multiple of $2^{-48}$. These computations verify the recorded finite matrix inequalities. Applying the result to the smooth surface requires continuous upper and lower Dirichlet-energy enclosures. The earlier independent-rotation test with all traces mixed gave a larger numerical lower bound of about .036; the present comparison identifies specific boundary traces and their physical flux.

## Reproduction

- Run 47453311962, job 145460353892, attempt 1; trigger `ac7eb92c18b04b31f6e8bf20e2d9a2144340f97f`. Scientific interval 3458902081 ns.
- [Separated-frequency source](../scripts/r938_separate_the_true_polar_rim_fluxes_and_independent_frequency_blocks_of_two_saved_boundary_forms.py) at blob `ef201a6dbaf4163541fd4d419ca821336fabbe0c`, [configuration](../computations/20261205-polar-two-rim-capacity-flux-and-independent-harmonic-block-certificates-on-the-saved-forms.json) at blob `593f7944866d1772f0c1007993aedd77872f503a`, workflow blob `aa8b66c9199fc0d8243093b36c1587657eb70dab`.
- [Marked boundary orthogonality and the mixed-energy inequality](../results/R938-independent-fourier-rotations-at-both-marked-rims-test-the-whole-family-of-rotational-annular-metrics.md#rim-harmonic-measure-and-orthogonal-frequency-blocks).
- Archive 15903746821, 5744 bytes, SHA-256 `875caa5d53cdf9d401670fa5511371c9cfcaf96d54d38ea0832c08bb405c7570`. The 24677-byte summary has SHA-256 `e7cfe4285691942461216667cbabf21c16343aa947cc79bdb190d8fb925b4f7f`; it includes the exact dyadic vectors and integer lower bounds for every reduction on each layout.
