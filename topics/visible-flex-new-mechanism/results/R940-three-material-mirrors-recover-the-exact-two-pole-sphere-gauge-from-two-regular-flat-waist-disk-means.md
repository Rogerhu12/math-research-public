# Two regular flat-disk means fix the true polar gauge on the static carrier

Assume a complete smooth embedded metric sphere has the actual three reflection symmetries of the static carrier. The first fixes the entire waist pointwise. In material arclength $s\bmod P$ the other two restrict to the reflections fixing respectively $\{p_1,p_3\}$ and $\{p_0,p_2\}$, where $s(p_j)=jP/4$. Their two common fixed points on the sphere are the actual upper and lower axis poles. The material cylinder containing the waist has the exact Euclidean metric $ds^2+dy^2$. Choose its complex orientation so $z=s-s(p_3)+iy$ is positive, and let $W$ be the degree-one meromorphic coordinate with residue one at $p_3$. Addition of a constant to $W$ is immaterial. Put
$$
 b=W(p_0)-W(p_1),\qquad w=\frac{W-W(p_1)}{b}.
$$
Injectivity gives $b\ne0$. The waist mirror acts on $w$ by conjugation, since it is anti-Möbius and fixes $0,1,\infty$. The mirror fixing $p_1,p_3$ is $w\mapsto a\bar w$ with $|a|=1$. It sends the waist to itself and sends $1$ to a different real point. Thus $a=-1$ and $w(p_2)=-1$. The third mirror interchanges zero and infinity and fixes $1$, so it is $w\mapsto1/\bar w$. Their common fixed points are $\pm i$. The fractional linear map
$$
 U=\frac{w-i}{1-iw}
$$
is a round rotation in stereographic coordinates. It sends the true upper/lower axis poles to the pair $\{0,\infty\}$ and the four marked waist points to the equator. Exchanging the pole labels or rotating around the resulting axis leaves the sum of equally weighted nonaxis real harmonic moments of a fixed degree unchanged. This gives the continuum two-pole objective without point evaluation of an approximate scalar at either physical pole. It uses all three stated symmetries.

Take equal radius $a>0$ flat material disks at $p_0,p_1$, avoiding the pole and lying inside the protected cylinder, with $a<P/4$. The two means of $W$ in these disks are $W(p_0)$ and $W(p_1)$ by harmonicity. If $W_h-W=e$ is globally $H^1$ and $\|de\|_2\le\eta$, the error in the difference of the two means obeys an entirely intrinsic cylinder estimate
$$
 |b_h-b|\le \sqrt{\frac{2d}{\pi a}}\,\eta,\qquad d=P/4 .
$$
Translate one disk to the other along the waist. The fundamental theorem of calculus expresses the mean difference as the integral of $e_s$ against the occupation density $k$ of those translated uniform disks. Its mass is $d$ and $0\le k\le2/(\pi a)$ because each translating center lies within a length-$2a$ interval of any occupied point. Cauchy–Schwarz proves the bound, first for smooth functions and then for $H^1$. This estimate applies separately to the real and imaginary components with their summed squared norm.

For full-area estimates, let $C_P$ bound the mean-zero Poincaré inequality on the true carrier of area $A$. After subtraction of the error's average on the $p_1$ disk,
$$
 \|e-\fint_{B_1} e\|_{L^2(M)}
 \le(1+\sqrt{A/(\pi a^2)})C_P\eta .
$$
Subtract the whole-sphere mean first and apply Cauchy–Schwarz on $B_1$. In the denominator take $b_*=|b_h|-\sqrt{2d/(\pi a)}\eta>0$. Along the straight complex interpolation from $b_h$ to $b$ the magnitude remains at least $b_*$. The bound $2|w|/(1+|w|^2)\le1$ for stereographic rescaling and the numerator Lipschitz constant $2/b_*$ give the following integral chord error of the two normalized sphere maps,
$$
\frac{2\sqrt A}{b_*}(1+\sqrt{A/(\pi a^2)})C_P\eta
+\frac{A}{b_*}\sqrt{\frac{2d}{\pi a}}\,\eta .
$$
Quadrature, material lifting and physical area errors must be added when the means or moments come from finite data. Multiplying by the chord Lipschitz constant of a spherical harmonic bounds its individual integration error. The final fixed round rotation preserves the chord estimate. [Exact global regular-part energy and defect](R940-the-exact-total-energy-of-the-meromorphic-regular-part-controls-the-whole-sphere-registration-error.md)
