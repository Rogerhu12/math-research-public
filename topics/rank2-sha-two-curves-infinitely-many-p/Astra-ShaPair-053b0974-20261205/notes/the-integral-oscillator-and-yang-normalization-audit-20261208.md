# The integral oscillator and Yang's local coefficient

[Full proof](../results/R57-forty-fourth-supplement-the-integral-oscillator-and-its-gaussian-local-factor.md). original_cycle's revised native text had Git blob hash b19a51ea1b052dfb0a2427755abad154a459111f and 8204 UTF-8 bytes. Root independently read all of it and checked the finite Gauss trace, the integral Weyl basis, stable endomorphisms, the unique modular block, the Nakayama lift and the actual dual matrix coefficient. Publication only changes math delimiters to the repository's dollar convention.

## Primary normalization audit

Tonghai Yang, *Theta liftings and Hecke L-functions*, J. reine angew. Math. 485 (1997), 25–53, [author PDF](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

Root directly read Theorem1.11 and equation(1.16), author-PDF pages12–13, Corollary2.4 and equation(2.9), and Theorem2.6 and equations(2.14)–(2.19), pages17–18. Inert ramification contributes $c_q(0)=(1+q^{-1})^{-1}$ in front of the full central quotient. Each theta lift is one Haar integral. Polarization of the inner-product identity uses the paired projected vectors. The global Haar volumes remain.

The earlier draft's phrase about a spherical reference was replaced before publication: it could have suggested removing the denominator Euler factor twice. The exact local expression is
$$
 m^2\cdot\frac{\eta(t)^{\pm1}-1}{m}\cdot c_q(0)
   =\frac qh(\eta(t)^{\pm1}-1).
$$
The two factors of $m$ are the two literal angular sums; the single denominator $m$ is their projected matrix coefficient. The perfect pairing realizes the two test vectors independently, so it requires no division by a chosen vector's self-pairing.

## Remaining original evaluation

The norm-one inclusion into the projective torus becomes squaring under Hilbert90. A quadratic genus character is trivial on its image. The original signed period therefore needs all separate similitude cosets with their original weights. R57.43's three fixed old-prime operators retain those cosets exactly. The local primitive coefficient above does not evaluate that original point.

R57.43 was committed as fb48d02df5784c082e3fd84f161e77418da2d5d2, issue85 comment7507786390. Its complete HANDOFF is [archived verbatim](handoff-through-the-gaussian-sign-and-original-genus-operator-20261208.md).

Latest actual public pull: 5e0ddba04ba23ef362dbfdcbca43052c353198f7, 2026-12-08 06:05:28 UTC, native literal pull --rebase, clean with both public README pins unchanged. Latest actual private pull: 59fa21d99871a66e04fbf22ced539dee2a583c62, 2026-12-08 05:37:27 UTC, source-sync28. This commit requests source-sync29; a queued request is not a completed pull.
