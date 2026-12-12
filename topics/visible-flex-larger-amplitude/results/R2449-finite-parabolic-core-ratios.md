# R2449. Finite core ratios and the signed curvature price at a characteristic parabolic point

Suppose the current surface $F$ and a rigidly aligned copy $P$ of the reference have the same position, differential and first metric jet at a material point $p$. Use coordinates with common first form $I$ there. Write $B,C$ for their oriented second forms and $D=C-B$. For an outer radius $R$, a fixed core fraction $0<\eta<1$, and a fixed $C^2$ cutoff $\chi=1$ on $[0,\eta]$, $\chi=0$ on $[1,\infty)$, set $Y_R=F+\chi(|x|/R)(P-F)$. One can compute the complete limiting curvature on the annulus, including every angle. This gives a finite-width obstruction even when the positions and first derivatives agree exactly at the center.

In coordinates that are normal for the common first metric jet, the difference of the second derivatives is the purely normal tensor $nD$. For $x=R\rho v$, $|v|=1$, the limiting first form of $Y_R$ is $I$. Its second form tends uniformly for $\eta\le\rho\le1$ to
$$
 B+\chi D+\rho\chi'[v^\flat\otimes D(v,\cdot)+D(v,\cdot)\otimes v^\flat]
 +\tfrac12D(v,v)\,[\rho^2\chi''v^\flat v^\flat+\rho\chi'(I-v^\flat v^\flat)].
$$
Indeed $\Delta=P-F=\tfrac12nD(x,x)+o(R^2),\ d\Delta=nD(x,\cdot)+o(R)$, and $d^2\Delta=n D+o(1)$. These uniform remainders survive all derivatives of the fixed-ratio cutoff at the orders appearing in the displayed formula. $C^2$ regularity is sufficient. With $C^3$ data the metric error with respect to $P^*e$ throughout the transition is $O(R^2)$, because all first-order terms in the derivative expansion are normal. When $B=C$, any fixed core fraction preserves the limiting principal curvature without a logarithmically thin exact disk.

**A common null line.** At a parabolic point with the same null line, let $B=b\,\ell^2,\ C=(b+d)\ell^2$ for a unit covector $\ell$. Put $\beta=\rho\chi',\ \gamma=\rho^2\chi''$, and take $w\perp v$, $c=\ell(v),s=\ell(w)$. In that basis the exact limiting matrix is
$$
 \begin{pmatrix}
 [b+d(\chi+2\beta+\gamma/2)]c^2 &[b+d(\chi+\beta)]cs\\
 [b+d(\chi+\beta)]cs &(b+d\chi)s^2+(d\beta/2)c^2
 \end{pmatrix}.
$$
Write the four bracketed coefficients as $a_1,a_2,a_3,a_4$, with $a_4=d\beta/2$. For a proposed curvature gate $k$, both signs of $kI\pm B_Y$ must be positive semidefinite. The diagonal conditions are affine in $z=c^2$. The two determinants are
$$
 (k\pm a_1 z)\,[k\pm(a_3+(a_4-a_3)z)]-a_2^2z(1-z).
$$
At a fixed radius their minima on $[0,1]$ occur at an endpoint or the vertex of a convex quadratic in the interval. These scalar tests are necessary and sufficient for the gate in all directions in the shrinking-radius limit. Strict slack implies the same gate on the actual surface for all sufficiently small $R$.

**A necessary width from just one diameter.** If $d\ne0$, put $[A,H]=\{z:|b+dz|\le k\}$, with $k\ge\max(|b|,|b+d|)$, so $A\le0,\ H\ge1$. In the direction $\ell(v)=1$ the radial entry is $b+d\,u''(\rho)/2$, where $u(\rho)=\rho^2\chi(\rho)$. Define $\lambda=\eta/(1-\eta)$. A necessary condition for the limiting curvature gate is
$$
 \boxed{(1+H-A)\lambda^2+2H\lambda+AH\le0.}
$$
To see this, set $x=(\rho-\eta)/(1-\eta)$, $Z(x)=u''(\rho)/2$. Clamping at both ends gives $u(\eta)=\eta^2,\ u'(\eta)=2\eta,\ u(1)=u'(1)=0$. Direct integration yields $\int_0^1Z=-\lambda$ and $\int_0^1xZ=\lambda^2/2$. A function in $[A,H]$ with mean $m$ has first moment at most $m/2+(m-A)(H-m)/(2(H-A))$. This follows by filling the right-hand interval with $H$ and the rest with $A$. Substitution gives the boxed inequality. The companion mean constraint $A\le-\lambda\le H$ also holds. This moment bound is sharp for bounded measurable accelerations on that diameter, with the upper extremum given by the two-step profile. The other directions impose the determinant conditions above. For a prescribed unchanged center curvature $d=0$, the blended limiting form is just $B$. These statements concern a fixed-ratio splice and do not exclude corrections with additional spatial degrees of freedom.
