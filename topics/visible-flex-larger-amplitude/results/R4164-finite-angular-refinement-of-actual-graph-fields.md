# R4164. Finite angular refinement of the actual graph fields

Keep the pressure carrier, labels, initial metric, knots and frozen segments. On any of R4124's pieces use R3924 with one change. In the **new** fields only, truncate each angular series to $|m|\le n$ in $e^{2imq}$. Let $w$ be the shortest positive physical radial span of R3844, $l=\max(1,.0039/w)$. Use
$$
 n_j=2^{20+j}\lceil l\rceil,\qquad j=0,1,\ldots
$$
in order of activating new pieces, retaining earlier choices. The physical price changes by less than $4\cdot10^{-9}$ ppb, with one common sufficiently small averaging radius. This concerns literal input frequencies. No Fourier cutoff on the composed output is assumed.

Use the radial cubic as before. For the angular quintic, write $b_k$ for the 192 periodically reflected controls after radial evaluation, numbered from the center at angle zero and using the appropriate signs of R3844. At every clock use
$$
 \widehat f_m=\left(\frac{\sin(\pi m/192)}{\pi m/192}\right)^6
 \frac1{192}\sum_{k=0}^{191} b_k e^{-2\pi imk/192}
$$
with the continuous value at zero. This follows from six centered box convolutions. Reflection, radial support and the first and last zero rows are unchanged. In particular the joining maps are exactly the same after smoothing and inverse composition.

**Tails.** For $m\ne0$, fold $m$ modulo 192 to $|m_0|\le96$. The absolute coefficient equals $|m_0/m|^6$ times that of $m_0$, also after radial differentiation. Bound the folded coefficient of $\partial_x^a f$ by $C_a$, using
$$
 C_0=4\cdot10^{-9},\quad C_1=3\cdot10^{-7},\quad C_2=.000041 l .
$$
These follow from R3924. For the velocity second derivative apply the polynomial derivative inequality on each physical span to $\partial_x V$, of degree two and norm below $10^{-8}$, giving $8\cdot10^{-8}/w$. Thus each omitted derivative of order $(a,b)$ in radius and angle, $a+b\le2$, is bounded by
$$
 2^{b+1}C_a\,96^6 n^{b-5}/(5-b).
$$
Using $96^6<8\cdot10^{11}$, the combined errors on either field in value, differential and second differential are below $4\cdot10^{-27},6\cdot10^{-21},2\cdot10^{-14}$ in norm.

Write $P=Y+\mathrm{avg}(hN)$ before inverse composition. The change in $P$ has the same value bound and derivative bounds $7\cdot10^{-21},2.1\cdot10^{-14}$ by R3840, since $|dN|\le10$ and $|D^2N|<50000$ almost everywhere by differentiating $N\cdot dY=0$ and $|N|^2=1$. The average preserves these bounds, including across grid lines by weak differentiation. This spends less than $10^{-12}$ signed curvature reserve by the normal projection estimate at stretch above $.209$ and second differential below nine. The R3924 global charges still fit. The material inverse is a diffeomorphism by R3892.

At each fixed source point the true ratio uses numerator $g_P$ and denominator $T^*G$ for $T=I+V$ by bijectivity. The first changes by less than $4.3\cdot10^{-20}$, the second by less than $1.09\cdot10^{-19}$ using $|G|\le9,\ |DG|\le48$ and $|DT|<1.000001$. The denominator is above $.044$ in unit directions and the original ratio is below $1.000001$ by R3924. Subtraction gives the stated cost for the whole supremum. The comparison also applies with common attenuation. At the unchanged clocks no charge is needed.

**Nonzero use.** On each new piece R4124 gives a nonzero mixed radial and temporal jump of $V^x$ at angular index 96. The same holds at every $96+192k$ by the displayed formula. Choose one retained index above every earlier graph cutoff. The new radial and clock breaks therefore persist, by the two chain rules in R4124, choosing nearby points away from old breaks since a nonzero trigonometric polynomial cannot vanish on an interval.

To see that even deleting this one conjugate pair from the velocity changes the actual map, choose its index above half the new cutoff. The modified inverse still exists by the same tail estimate starting at that half. The precomposition map $P$ is an embedding for the chosen positive radius and is unchanged. Equality of the two outputs would imply equality of the material inverses by injectivity, contradicting the nonzero coefficient. No additional level is counted for replacing an infinite expansion by this finite formula.
