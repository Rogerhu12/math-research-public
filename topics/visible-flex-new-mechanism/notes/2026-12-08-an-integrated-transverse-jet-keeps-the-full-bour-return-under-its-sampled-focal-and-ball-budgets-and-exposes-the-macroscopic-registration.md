# Integrating the transverse jet of the whole return

Write \(D=H-S\) for the difference between the hard and soft Cartesian fields in their registered contact coordinates. At \(q=0\) both \(D\) and \(D_q\) vanish. Set \(C(u)=D_{qq}(u,0)\) and choose an even smooth cutoff \(\chi\) equal to one on \(|q|\le a\) and zero for \(|q|\ge2a\). Let \(w''=\chi,\ w(0)=w'(0)=0\). An independent outer cutoff \(\eta\) equals one near the contact and vanishes for \(|q|\ge b\). The actual Cartesian return is

\[
S+\chi(D-q^2 C/2)+\eta w C .
\]

This equals the hard surface on the entire open inner collar. It agrees with the soft surface through every derivative outside the outer transition. In the inner transition the Taylor remainder and its first two transverse derivatives have sizes \(O(a^3),O(a^2),O(a)\). Thus the material transverse Hessian interpolates the two actual contact Hessians with an \(O(a)\) error. The tangential and mixed jets agree at contact. In the outer transition \(w\) is affine in \(|q|\), its slope is \(O(a)\), and its size is \(O(ab)\). Differentiating the outer cutoff costs \(O(a/b)\) at the second derivative. These bounds also hold after differentiation in the longitude to the orders used by the two-jet. With the fixed outer width chosen first, they give a strict initial geometric margin from the directed spine certificate. The evaluated widths were \(a=.00008,\ b=.4\).

## The complete six stages

Run **47998186590**, job **147246588822**, evaluated the entire positive-width hard and soft surface at all six registered stages. The two resolutions returned peak absolute curvature **3.217655** and **3.212276**. In both, all sampled point-ball and opposite-center tests at radius .295 were within \(5.56\,10^{-16}\) of admissibility. The finer hard-ribbon relative-metric log was below \(2.06\,10^{-12}\). The whole-surface log was **.7966354**, attained outside the transition. The real marked chord at the finer sample gave displacement at least **.20536**. These sampled fields and their two-jets are artifact **16138999425**, 40,154,402 bytes, SHA-256 `5f90e98c6aad3d3446e2321886d83e0040991940e26d9a2ddd5623a1ef69935f`. Source commit `44bdf29bbf270d4c389a485c7f54745b1e56ba22`, configuration `3b7405bfef17980ed130ebc426db7fd4e1901bfe`.

## A full Cartesian step under a terminal chord condition

A separate run started with the same reference and an end-material circulation of 1.35 radians on the soft part. Six physical fields were varied by 147 Cartesian coefficients. The compact mask fixes the entire hard collar. The linearized program includes both signs of actual principal curvature, an actual terminal chord, box bounds and the logarithm of the relative Gram matrix. The nonlinear acceptance test recomputes ordinary and opposite normal-ball candidates on all six work fields. An independent grid evaluates the accepted coefficients.

One one-eighth step was accepted. The peak reference-to-time log on the separate grid changed from **5.618404** to **5.589503**, its largest curvature was **3.341964**, and the two marked points gave **.921756**. Sampled rolling balls passed to rounding. The next linearized solve reached its iteration limit. Most of the original large displacement came from the soft material clock. The physical six-jet modification was small, and there is no evidence of a common metric. The two material labels are \((u,q)=(5\pi/6,\pi/3),(11\pi/12,-\pi)\). Their short reference route through the outer side makes them poor witnesses for further common-metric fitting. The initial physical cross sections and initial soft metric can be changed independently in subsequent constructions.

Run **47998451183**, job **147247468077**, artifact **16140730854**, 4,559,874 bytes, SHA-256 `95968572a71229aa6f50910ba6dd927618442b33b270581babcbf8fd55cb603e`, contains all six retained fields and the physical coefficients. Source `04de28840e4bcd82c4d6e3c3c5ec880177f53acb`, configuration `c7fe75ec256df03f98487a5f490499d3cdb25b5f`.
