# R3936. Local envelopes of the physical correction on all sixty-two arcs

Use [49269230816](https://github.com/Rogerhu12/math-research-public/actions/runs/49269230816) with R3860's exterior controls and the R4043 and R3852 central controls. On each native shoulder cell the five columns in the report are bounds in order $x,q,xx,xq,qq$ on the corresponding Cartesian derivatives of the correcting field before pressure. For the initial map take the maximum initial column across the six parts multiplied by $1.00000001$. For the moving map take the maximum across the relevant arcs multiplied by $1.0090001$. Add $10^{-8}$ throughout. This bounds also any intervening joining chord when both endpoint arcs are included.

Indeed R3860 gives the differentiated controls on the original quintic grids. In a radial cell retain every control whose closed spline support meets it, using the support $[k_{i+d},k_{i+6}]$ after $d$ radial derivatives, and widening the test by $10^{-11}$. Exported knots have absolute error below $10^{-14}$. At each retained control sum absolute angular coefficients with frequency multipliers before taking the Cartesian norm. Since the radial weights are nonnegative with sum one, the largest such norm suffices. Sum over layers in each time field and use the absolute clock combination.

The six parts take the four R3860 lists followed by 36 and 37. R4043's factor for 385 cosine clocks applies even to degree 32. The time sums are below 49. No small denominator acts on a coefficient after export since differentiation is done in balls. Hence the absolute floor is below $10^{-20}$ and the relative margins more than cover R3860's arithmetic.

SHA-256

    563a0aad4355be46ccf44bbff8d3410c03a0e8fedddcbd76e1539a1b19084268
    bb11380efec42dd4f497e8069d3dde04e540370dc68e5ffc7cde489d7cb16538
    dc9446d47862520d886d6d8da2cbad88cd5af1c99e25f0a42d53e9d7a8f26b9e
    d520796c8480c88206608e917134891cf8173ce844b237f9d1cc49ae76f2d539
    aa71202216f3e1c2873d7347a29c9d09c8426966a90e20e8a9e9409bd4f75fae
    cdad69eb8895695849a43ab436deb4c533d82eee43a1838ac9d5a508e9625cb1
