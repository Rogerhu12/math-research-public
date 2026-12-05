# A continuous shooting tube on both complete first-moment faces

For both \(s=-1,+1\), let \(p_s(x)\) be the degree-nine polynomial whose decimal monomial coefficients are listed in the [source](time-shooting.mjs), in increasing order. Every genuine R422 shooting amplitude on the complete side satisfies
\[
 \left|A(t,s)-p_s(2t-1)\right| < 10^{-6}\qquad(0\le t\le1).
\]
The face is divided into 64 closed intervals of radius \(1/128\). The [aggregate receipt](time-shooting-receipt.json) gives the uniform strict clearances in terminal energy after the full parametric Taylor cost. These exceed \(3.81694\,10^{-7}\) and \(3.85425\,10^{-7}\) for the early and late pulse. This is a geometric enclosure for future full-face response tests.

Write \(\omega=5.3+.8t,\ c=.0196+.0377t+.005s,\ r=.8/\omega\). At any fixed reference \(t\), increment it by \(u\) and fix the physical latitude \(y\). In the initial sinusoidal term the new phase is the old phase at \(y+r y u\). For the delayed term it is the old phase at
\[
 y+\bigl(r(y-c)-.0377\bigr)u-.0377r u^2 .
\]
A physical \(d\)-th derivative of the delayed term acquires the multiplier \((1+ru)^d\); for the initial term this is \((1+ru)^{d-1}\) because of the factor \(2/\omega\). Remove the stationary floor before shifting the initial wave, then restore it at order zero. Inserting the true mollified R427 physical jets through order \(3-d\) gives enclosures of all desired mixed Taylor coefficients \( [u^k]\partial_y^d K\) at every \(t\) in a closed parameter interval. This computation requires only derivatives at the reference point up to order three. The Taylor derivatives are valid across every smoothed switch.

Enclose the two candidate amplitudes by evaluating the polynomial jet from Horner's method on \(x+2u\), with any fixed constant offset \(e\in[-10^{-6},10^{-6}]\) added to the value. For \(a_y=v,\ v_y=-Ka\), propagate Taylor coefficients in \(u\) of orders zero through two at the center and zero through three on the whole interval to \(y=.72\). Multiply jets by convolution, using precisely the radial Taylor updates of the archived low-frequency shooting checker. The first-exit bounds for \(v,\partial_t^jv/j!\) have absolute radii \(2,5,20,100\), respectively, and those for \(\partial_t^j(-Ka)/j!\) have radii \(9,35,150,750\). Both strict inequalities are checked on every radial step with the resulting enlarged \(a,v\) rectangles. The terminal jet is the convolution for \(E=v^2+.025a^2\).

With \(\delta=1/128\), the bound for the change from the parameter midpoint is \(\delta\sup|E_1(\mathrm{mid})|+\delta^2\sup|E_2(\mathrm{mid})|+\delta^3\sup|E_3(\mathrm{cell})|\). Here \(E_j\) is the normalized Taylor coefficient; the offsets include each fixed endpoint choice. Check the actual midpoint terminal energies separately using the R427 fourth-order radial remainder bounds. The source takes 1300 radial steps for the derivatives and 2500 steps for these midpoint energies. On every cell the lower tube boundary then has \(E<1\) and the upper boundary \(E>1\). At \(t=1/2\) R427's actual side shooting bracket lies inside the tube. The R422 branch is continuous and satisfies \(E=1\); therefore it cannot cross either boundary anywhere on the connected closed side. No differentiability of an unselected shooting root or of an offset chosen separately for each physical parameter is used.

~~~sh
node time-shooting.mjs -1
node time-shooting.mjs 1
~~~
