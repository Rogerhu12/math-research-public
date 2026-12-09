# Sharp physical entrance data for the two true infinite-tail modes

At the fixed material radius $c=.985$, the genuine flat modes on the [complete physical installation](R940-both-true-morse-lines-have-certified-attenuation-and-complete-physical-two-jets-through-all-512-installed-layers.md) satisfy

| Mode | Enclosure for $c f_r(c)/f(c)$ | Width of the computed interval |
|---|---|---|
| 2 | $(4.2721899339325645728921172178,\ 4.2721899339325645728921172241)$ | $<6.23\,10^{-27}$ |
| 3 | $(10.8731045401739611519994900883,\ 10.8731045401739611519994901354)$ | $<4.70\,10^{-26}$ |

None of the layers after number 24 was evaluated again. At the inner endpoint $s$ of layer nine, before the low constant plateau, the true physical data $g(s)/f(s)$ satisfy
$$
-6.576875\,10^{-9}<g_2/f_2<-6.576772\,10^{-9},\qquad
-6.255330\,10^{-9}<g_3/f_3<-6.255271\,10^{-9}.
$$
Here $s=1.066+.27\sum_{n=1}^8 n^{-2}$, and $g=w(f_r-j^2f/r)$. These enclosures apply to the literal outer suffix even if the first eight layers are replaced, provided the same physical radius, slope germ and suffix are retained. Its true height ratios for the original installation satisfy
$$
9.27534\,10^{-11}<f_2(s)/f_2(c)<9.27537\,10^{-11},\qquad
4.72513\,10^{-17}<f_3(s)/f_3(c)<4.72515\,10^{-17}.
$$
A changed prefix has to supply its own new ratios.

## How the rest of the installation enters

With $b$ at the entrance to layer 25, propagate the single Dirichlet column $(v,g_v)=(0,1)$ backwards across layers 9–24. Separately propagate the same column from $s$ to $c$. The two Wronskian identities in the [complete transfer proof](R940-both-true-morse-lines-have-certified-attenuation-and-complete-physical-two-jets-through-all-512-installed-layers.md) give the stated nonzero height interval and line at $s$ from the already proved $|f(b)/f(c)|\le1.243$ or $1.697$. For clarity, if $B$ sends $s$ to $c$ and $C$ sends $b$ to $s$, write $T=B_{11}+B_{12}C_{22}/C_{12}$. Then
$$
\frac{f(s)}{f(c)}=\frac{1+(B_{12}/C_{12})\, f(b)/f(c)}{T},\qquad
\left|\frac{g(s)}{f(s)}-\frac{C_{22}}{C_{12}}\right|
\le\frac{|f(b)/f(c)|}{|C_{12}|\,|f(s)/f(c)|}.
$$
Indices here start at one. Positivity of the lower bound on $|f(s)/f(c)|$ and both denominators was checked in the two actual native jobs. Those jobs also gave cut widths $1.876\,10^{-8}$ and $8.881\,10^{-8}$, which exceeded their requested $10^{-10}$ tolerance. Their already printed ninth-layer enclosures are the initial conditions for the final eight-layer refinement.

## The short directed Taylor transfers

The traceless first-order system uses $(f,g/Q)$ with a fixed positive $Q$ in each physical cell. A constant plateau uses its exact transfer. On each variable subinterval of signed length $d$ in its local coordinate, expand $dA$ in that coordinate normalized to unit length. If its coefficients are $A_i$ and the fundamental matrix starts at the identity, set $P_0=I$, $P_{k+1}=(\sum_{i=0}^k A_i P_{k-i})/(k+1)$. For the Taylor polynomial these coefficients are evaluated at the true starting point. For the last coefficient they are evaluated with the center ranging over the entire subinterval. At every intermediate point the order-$k$ derivative of the original solution divided by $k!$ equals $P_k$ computed about that point times the fundamental matrix there. The componentwise positive exponential bound $E$ in the full-installation proof therefore bounds the Taylor remainder by $|P_k|E$. No estimate of a high derivative at a sampled point is used.

The true entry slope solves its prescribed scalar derivative equation. Integrating the derivative Taylor series with a full-interval last coefficient first supplies every needed starting value of $w$. The actual step is the logistic of $-1/t+1/(1-t)$, evaluated in its smaller-exponential representation on each half. In the end intervals of length at most $1/128$ its distance to the flat endpoint is below $e^{-126}$. For a log blend the reference slope may therefore be replaced there by the endpoint constant with relative error less than $10^{-50}$, using the actual head log contrasts (less than 32). At a derivative-cutoff endpoint use the original algebraic falling slope or its final constant; integrating the omitted derivative gives a relative slope error below the same bound. The componentwise Duhamel estimate $EJE$ includes that error in every affected transfer. Exact rational material lengths are used.

The final two independent runs used 256-bit Arb, order 24, 512 uniform base subdivisions and supplemental dyadic subdivisions on the varying legs of the **first eight** layers and the entrance. After each cell the unit-determinant projective derivative propagates the full incoming ratio interval. Both cut enclosures passed the requested tolerance. The earlier prefixes used order 18. The old finite numerical cut estimates miss the thin intervals by about $1.54\,10^{-11}$ and $7.87\,10^{-10}$; a cap matching those numerical inputs still needs a check against the true values above.

[Directed source](../scripts/r940_refine_the_two_true_cut_lines_from_the_first_eight_physical_layers_and_a_wronskian.py) and [parameters](../computations/20261209-sharp-true-cut-and-reusable-ninth-layer-input-from-short-physical-intervals.json). Ninth-layer enclosures appeared in run 48370541852, jobs 148541267011 and 148541266679, before the narrower cut-width assertion failed. The successful eight-layer refinement is run 48371190348, trigger 436ac202cf1fcf91d7ec75ee20cdc3a6c7211787. Mode 2 is job 148543578928, artifact 16317062020, 510 bytes, SHA-256 519d3a1bd6e20d3a62b556b2d516bd9a50e99eee6dffa7b2b7ee82483d8dc1a6. Mode 3 is job 148543579303, artifact 16317192612, 511 bytes, SHA-256 c9e4dbba6aca125b2ff8535dcb7e11191d21c27bd681875de82956d3b6e5e38b.
