# Scope of the published Hilbert Eisenstein restriction formula after R18

**Status: source audit and continuation note, not a nonvanishing theorem.**

Hsieh and Yamana, *Restriction of Eisenstein series and Stark–Heegner points*, Journal de Théorie des Nombres de Bordeaux **33** (2021), 887–944, [published text](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1182.pdf), §4, Theorems 4.2 and 4.8, supplies a restriction integral expressed through a real quadratic toric period, a GL(2) L-value, and local zeta integrals. The split and infinite calculations are in Proposition 4.4, the nonsplit calculation (including a ramified quadratic place) in 4.5, and the distinguished ordinary place in 4.6. The latter uses an unramified inducing character and a specified translate of its ordinary Whittaker vector.

For our R18 application the distinguished prime in that local calculation can be the auxiliary $Q$, not the study prime $p$. The local CM test at $Q$ has one unramified and one tame ramified inducing character. A comparison is still required between the published section and translated vector and the actual R18 Fourier-normalized component, odd-index projection and primitive CM test. No change of test vector, no uncomputed scalar depending on $Q$, and no implicit moving denominator is permitted in the original first-residue equality.

The paper's Theorem 7.4 concerns a derivative in the weight direction, at a weight-two specialization with a special local representation at its inert distinguished prime. It does not assert nonvanishing of our finite tame order-$p$ first residue as $Q$ and $p$ vary. Its Stark–Heegner logarithm cannot be substituted for that residue without a new comparison and a nonvanishing proof.

The precise target after [R18](../results/R18-three-cyclic-axes-and-a-single-hilbert-eisenstein-period.md) is the existence of admissible pairs with
$$
v_{\zeta_p-1}\left(
 \frac{\langle e_\nu,\operatorname{AI}_K(\lambda\theta^2)\rangle}
 {\langle\operatorname{AI}_K(\lambda\theta^2),
             \operatorname{AI}_K(\lambda\theta^2)\rangle}
\right)=1
$$
for an unbounded set of sufficiently large split study primes. A nonzero complex value alone allows an arbitrarily larger valuation.

Also read in full: [the 053b session R7](../../Astra-ShaPair-053b0974-20261205/results/R7-offdiagonal-residue-and-zero-actual-mixed-coefficients.md). Its theorem gives a genuine nonzero residue of our directional lift at a *different* auxiliary while both actual mixed Mazur–Tate quadratic coefficients vanish. Thus the moving prime denominators from our R12 cannot be transferred to a second auxiliary without their missing moving local terms. Our R14 stays at the original $Q$ and does not evade its remaining full-product cancellation.
