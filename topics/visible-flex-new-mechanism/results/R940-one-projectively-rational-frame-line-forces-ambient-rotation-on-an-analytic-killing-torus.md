# A single unoriented line of the moving frame suffices to force ambient rotation

**Proved.** Use the analytic immersion, periods and metric of the [complex geodesic period theorem](R940-a-complex-geodesic-period-excludes-rational-angular-mean-curvature-on-a-nonambient-killing-torus.md). Set
$$
 T_1=X_x/f,\quad T_2=X_u/f,\quad N=T_1\times T_2 .
$$
Take just **one** of the following line fields in space.

* The normal line.
* The tangent line spanned by $L=\alpha T_1+\beta T_2$ for any one constant pair $\alpha^2+\beta^2=1$. This includes the tangent to an orbit, the transverse tangent and fixed oblique directions.

If that line is projectively rational in $e^{iu}$ on every material circle, then every material shift is an ambient rotation. Thus even a direction specified by ratios of finite trigonometric polynomials cannot be used on these carriers to generate nonambient motion. Unit normalization may involve a square root, and neither the positions nor the remaining frame are assumed rational.

For a real unit representative $Y$ the condition says precisely that $P_Y=Y Y^\top$ is rational. Given any rational direction vector $d$, take $P_Y=d d^\top/(d^\top d)$. Conversely use any nontrivial column of $P_Y$ away from its zeros. As in the linked theorem, applying the dense-angle minor argument entrywise puts the projectors in the field of rational functions of $\zeta=e^{iu}$ with coefficients meromorphic in $x$. Transposes and scalar products in analytic continuations are bilinear.

## From one tangent line to the normal line

Write $A,B,C$ for the entries of the coordinate second form and $z=f'/f$. We use
$$
 B_x=A_u,\quad C_x=B_u+z(A+C),\quad AC-B^2=-f^2 z'.
$$
In particular $z$ is nonconstant. A compact immersion has positive curvature somewhere, by maximizing squared distance from a fixed exterior point. Put $V=-\beta T_1+\alpha T_2$. Then
$$
 L_x=(\alpha A+\beta B)N/f,\qquad
 L_u=z V+(\alpha B+\beta C)N/f .
$$
If $L_x$ is nonzero somewhere,
$$
 (P_L)_x P_L(P_L)_x=L_x L_x^\top
$$
gives $P_N$ by division by the trace, with the identity continuing meromorphically.

Suppose $L_x$ vanishes identically. If $\beta=0$ this is impossible by positive curvature. If $\alpha=0$, then $B=0$, $A_u=0$ and the determinant gives angular constancy also of $C$ by analyticity. In the remaining case $B=-\alpha A/\beta$ and
$$
 A_x=-(\beta/\alpha) A_u .
$$
The translated angular profile $A$ is everywhere nonzero since it is nonzero around a whole positive curvature circle. The function $|L_u|^2$ is independent of $x$ and equals
$$
 z^2+\frac{\beta^2 f^2 (z')^2}{A^2}.
$$
At an extremum of $z$ this is independent of angle. Consequently $A$ is independent of angle wherever $z'\ne0$. So are $B,C$, hence all three are angularly constant everywhere by analyticity. In these exceptional cases the conclusion follows immediately from the frame equations, or the finite-spectrum theorem linked below.

## The only possible extra ambiguity is a simultaneous sign

Suppose now $P_N$ is rational. With $i,j$ ranging over $x,u$ we have
$$
 N_i\cdot N_j=\tfrac12\operatorname{tr}((P_N)_i(P_N)_j).
$$
Thus $S^2$ is rational for
$$
 S=f^{-2}\begin{pmatrix}A&B\\B&C\end{pmatrix},
$$
since the matrix on the left is $f^2 S^2$. Cayley–Hamilton gives
$$
 H^2=(\operatorname{tr}S^2+2K)/4,\qquad S=(S^2+K I)/(2H),\qquad K=-z'/f^2 .
$$
The divisions are permitted generically since both $H$ and $K$ are nonzero somewhere. All entries of $S$ are rational times one common square root. The frame $F=(T_1,T_2,N)$ is meromorphic on a finite angular cover. Indeed a column of $P_N$ divided by the square root of the corresponding diagonal entry gives $N$ up to sign. The Weingarten equations then recover $T_1,T_2$ by inversion of $S$ where $K\ne0$. At a fixed generic $x$ and any finite nonzero angular location $u=p$, the local variable $t$ with $u=p+t^2$ suffices for meromorphicity. Each of the square roots is separately meromorphic in $t$.

## No fractional singularity of the second form

At a generic real $x$ any nontrivial sign change around a finite nonzero angular location makes all nonzero entries of the second form have half-integer powers with odd numerator. At least one must have a pole, since their determinant is nonzero. Let $n\ge1/2$ be the largest pole order in $u-p(x)$, with leading coefficients $A_n,B_n,C_n$. The positions $p$ are locally analytic outside discrete exceptions, by square-free factorization over the meromorphic coefficient field, applied to $H^2$ and the rational coefficients. From the two derivative equations at order $n+1$,
$$
 B_n=q C_n,\qquad A_n=q^2 C_n,\qquad q=-p',\qquad C_n\ne0 .
$$

First suppose $n=1/2$. In the variable $t$ the angular frame equation is regular. Explicitly it is
$$
 F_t=F M,\qquad
 M=2t\begin{pmatrix}
 0&-z&-B/f\\
 z&0&-C/f\\
 B/f&C/f&0
 \end{pmatrix}.
$$
Thus $F$ has an invertible limit at zero. Since $C_n\ne0$, $N_t(0)\ne0$. The derivative of $N N^\top$ at zero is nonzero as well, since applying it to $N(0)$ gives $N_t(0)$. But the rational $P_N$ must be even in $t$, impossible.

For $n\ge3/2$, $M$ has a pole of order $k=2n-1>1$. Its leading matrix must be nilpotent. To see this, if the leading matrix had nonzero powers of every order, the recursion
$$
 R_0=I,\qquad R_{j+1}=M R_j+(R_j)_t,\qquad R_j=F^{-1}\partial_t^j F
$$
would give pole order $kj$ for $R_j$ by induction. Meromorphicity of $F,F^{-1}$ instead gives a bound of $j$ plus a fixed constant. The trace of the square of the leading matrix is $-8 C_n^2(1+q^2)/f^2$. Thus $q=\pm i$.

Either sign must hold identically on a regular branch interval. Its analytic continuation has $p(x)=p(x_0)\mp i(x-x_0)$. An entry of the second form whose square has a pole on that branch continues to have a pole in its square at generic $x$ on the real line. Indeed the square is rational and the exponential of this continued position remains a root of its reduced denominator by the analytic identity. After excluding discrete exceptions no cancellation occurs there. The imaginary height must pass through zero, contrary to the common pole-free strip of the analytic entries on the compact torus. This excludes all the half-integer poles.

## Removing the square root

For each generic real $x$, the rational $H^2$ therefore has even order at every nonzero finite zero or pole. An odd order would cause the forbidden sign change by the formula for $S$. The remaining order at zero is even too. Indeed after removing a square of a rational function there is only a constant times a power of $\zeta$, and the original analytic $H$ is single valued on a neighborhood of the real circle. A square root of an odd power cannot have that property. Hence $H$ is rational at generic $x$.

This also gives rationality at exceptional $x$. The generic degrees of the numerator and denominator of $H^2$ are bounded, so a common degree bound works for the rational square roots. All dense-angle minors for that bound vanish by continuity at the exceptional values. The [complex geodesic period theorem](R940-a-complex-geodesic-period-excludes-rational-angular-mean-curvature-on-a-nonambient-killing-torus.md), which includes the [finite-spectrum case](R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md), proves the assertion. The test concerns analytic carriers with the stated global material circle. It imposes no angular degree requirement on deformations with a different intrinsic mechanism.
