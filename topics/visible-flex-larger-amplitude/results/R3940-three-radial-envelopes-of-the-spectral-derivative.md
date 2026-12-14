# R3940. Three radial envelopes of the spectral derivative

Apply [49269231086](https://github.com/Rogerhu12/math-research-public/actions/runs/49269231086) to the two spectral lists on the full shoulder. In each native radial cell and for each of $x,q,xx,xq,qq$, the three reported caps bound the Cartesian derivative on the initial surface, the moving surface, and their **difference**, respectively. This concerns the spectral contribution only. In the difference, subtraction precedes the angular norm estimate.

At the 385 clocks of R4043 use R3459's long-double contraction. For each derivative entry sum absolute harmonic coefficients evaluated at the 17 equally spaced radii of the cell, taking the Euclidean norm across the three Cartesian entries. Extend this bound by the derivative mass times the cell width divided by 32. For that mass take the absolute sum before radial evaluation. Use also the spectral difference between each clock and zero, clearing the same product of time denominators. Thus R4043's factor $1.117$ applies to the moving and difference estimates, since each mass is a supremum of linear functionals.

The observed spectral masses are below $.02,.009$ in R4043 order. Per list and over both, the absolute cost of the radial Chebyshev recurrence with up to two differentiations is bounded for a difference by
$$
 6(2\cdot119^2/3.2)^d 2^{-53}
 (12\cdot.02+10^5\cdot.009),\qquad d=0,1,2.
$$
Here count an angular multiplication as a differentiation, since $57<2\cdot119^2/3.2$. The same rounding allowance includes the 120-term dot product against the basis values exported from balls with absolute error below $2^{-52}$, and the sums over harmonics. In the workflow, CS already contains both first partial derivatives. Each of the five nodal arrays is obtained by zero or one additional differentiation, so $d\le1$ at the nodes. Only the coefficient mass for radial extension takes one more derivative and can reach $d=2$. Thus $10^{-6}$ suffices at the nodes and $.0002$ for the derivative mass. The widths and final positive calculations use a further factor $1.00000001$, covering the floors as in R4043. Convex joining chords inherit these same bounds.

SHA-256

    2210c5bb599c3f2130665b5a043886b1b15b483eca34ef6e9cd2c6048b9670e0
