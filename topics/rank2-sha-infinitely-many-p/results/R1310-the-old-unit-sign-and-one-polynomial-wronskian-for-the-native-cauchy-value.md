# R1310. The old unit sign and one polynomial Wronskian for the native Cauchy value

The [source proof](../notes/2026-12-07-the-old-unit-sign-and-one-polynomial-wronskian-for-the-native-cauchy-value.md) gives the complete argument below.

Keep $K=\mathbf Q(\sqrt{-3})$, $A=E_{-72}$, and the original right toric row $f=c_A$ of the [oriented even spheres](../notes/2026-12-07-the-oriented-algebraic-logarithm-on-every-even-quaternion-sphere.md). Work at a sufficiently large inert $p\equiv5,23\bmod24$, with $k=\mathbf F_{p^2}$ containing the reduced old coefficients. The fixed quaternion order is $R=\mathcal O_K+\mathcal O_K j$, $\Gamma=R^\times=\mu_6\sqcup\mu_6j$, $j^2=-1$. Let $G=(R/CR)^\times$ at a fixed old modulus $C$ for $f$. The function $f$ is left $\Gamma$-invariant, the rational center acts trivially, and its full $T_p$-sum is zero by $a_p(A)=0$. We make no assumption about the value of an unaveraged definite vector at the identity.

Write $\chi(h)=1$ on $\mu_6$ and $\chi(h)=-1$ on $\mu_6j$. This is the character of the quotient of order two. Let
$$
 e_+=\frac1{12}\sum_{h\in\Gamma}[h],\qquad
 e_-=\frac1{12}\sum_{h\in\Gamma}\chi(h)[h],\qquad
 f^-(u)=\frac1{12}\sum_h\chi(h)f(uh^{-1}).
$$
The idempotents are in $k[G]$; brackets mean reduction at the fixed tame modulus and then the group basis. They are orthogonal even if the finite reduction factors through a quotient of $\Gamma$. For the rational vector of right $j$-parity $\epsilon$ used in the sphere formula, $f^-= (c_A-\epsilon\bar c_A)/2$: the original toric character is trivial on the global units $\mu_6$, and $j$ conjugates the torus and its cubic character. Alternatively the sign formula below uses the idempotent definition directly. It is important to apply it to the actual old row on the right.

## The diagonal constant and the trivial Fourier mode

Put $n=p+1$ and $\mathcal C=\{\xi\in k:\xi^n=-1\}$. Select one representative $z_\xi=a_\xi+b_\xi j$ of norm $p$ in each left $\Gamma$-class, labeled by $a_\xi/b_\xi=\xi\bmod p$. Keep $a_\xi,b_\xi$ as the actual algebraic integers in all old evaluations. The [two-neighbor formula](../notes/2026-12-07-the-oriented-two-neighbor-cauchy-formula-for-the-original-cubic-first-digit.md) was originally indexed by a first edge $y$ and a second edge $z$, with $J(s)=(s+1)/(s-1)$ away from $1$ and $J(1)=0$. Undo both left-unit choices in that formula by averaging over all twelve representatives of each class. For $y$ replace the variable by $x=y^\#$. This is a bijection on the full set of integral elements of norm $p$, preserves $N(a_y)$, and sends $-\bar a_y/b_y$ to $a_x/b_x$ exactly. Consequently the kernel becomes $J(w_z/w_x)$ with old value $f(zx^\#)$.

For $h\in\mu_6$, $w_{hx}=w_x$ and $N(a_{hx})=N(a_x)$. Left $j$ sends $w_x$ to $-1/\bar w_x$, congruent to $w_x$ since $Nw_x=-1\bmod p$. It changes $N(a_x)$ to $N(b_x)=p-N(a_x)$. Also $(hx)^\#=x^\#h^{-1}$. Hence collecting the twelve entries over the direction of $x$ applies the right sign projector as an equality at the required precision. Collecting the twelve left representatives for $z$ does nothing else by the left invariance of $f$. The result is
$$
 -2(L_\gamma/p)Q'_A(1)=
 \sum_{\xi,\nu\in\mathcal C}
  \frac{f^-(z_\nu z_\xi^\#)}{N(a_\xi)} J(\nu/\xi)\qquad\bmod p.           \tag{1}
$$
Every term in (1) is independent of the chosen left representatives, including the compensation by $N(a_\xi)$.

For each $\xi$, interpolate the unique polynomial $F_\xi(X)$ of degree at most $p$ with $F_\xi(\nu)=f^-(z_\nu z_\xi^\#)$ on $\mathcal C$. The diagonal $F_\xi(\xi)$ is zero: $z_\xi z_\xi^\#=p$ and the central element $p$ makes its left $j$-invariance incompatible with its right $j$-sign unless $f^-(p)=0$. The constant coefficient of $F_\xi$ is the mean over the $n$ directions. This too is zero since the full neighbor sum on $f^-$ at $z_\xi^\#$ is zero. The right finite averaging commutes with $T_p$ at this prime, or one can sum the old eigenrelation term by term in its definition.

The circular convolution on the polynomials $X^i$ gives eigenvalue $0$ for $i=0$ and $n-2i$ for $1\le i\le p$. This follows by summing $s^i J(s)$ on the norm-one roots, applying inversion for the constant and taking consecutive differences for the other terms. Therefore the inner sum in (1) equals $n(F_\xi(\xi)-F_\xi(0))-2\xi F_\xi'(\xi)$. The two actual zeros proved above give
$$
        -2(L_\gamma/p)Q'_A(1)=
               -2\sum_{\xi\in\mathcal C}\frac{\xi F_\xi'(\xi)}{N(a_\xi)}
                  \quad\bmod p .                                          \tag{2}
$$

## The two finite arrays and one coefficient

Define the Lagrange polynomials
$$
 L_\xi(X)=\frac{X^n+1}{(X-\xi)n\xi^{n-1}},
 \quad Z(X)=\sum_\xi e_+[z_\xi]L_\xi(X),\qquad
 B(X)=\sum_\xi [z_\xi^\#] e_-\,L_\xi(X)/N(a_\xi).
$$
They belong to $k[G][X]$; the degree of each of the two arrays is at most $p$. The numerator old data are integral elements of norm $p$, and every denominator $N(a_\xi)$ is a $p$-unit. The arrays are independent of the representatives: on the left $e_+[h]=e_+$, while $[h^{-1}]e_-=\chi(h)e_-$ cancels the sign change in the second denominator. Denote by $\lambda_f$ the linear functional $[u]\mapsto f(u)$ on the group ring and by $\vartheta=X\,d/dX$ the polynomial derivative with the displayed factor.

There is an exact polynomial divisibility
$$
                           ZB=(X^n+1)C(X),\qquad \deg C\le p-1.            \tag{3}
$$
At every root $\xi$ the ordered product is $e_+[p]e_-/N(a_\xi)=0$ in the group algebra; the roots are distinct and division is by a central monic polynomial. The constant term $\lambda_f(C(0))=\lambda_f(Z(0)B(0))$ vanishes. Indeed $Z(0)$ is the mean of the full unweighted neighbor operators with the left unit average. At each summand of $B(0)$ the evaluation of this mean is the zero Hecke sum on $f$ at the indicated old argument (with the right unit average retained). By the degree bound in (3) it follows that $\lambda_f([X^n]ZB)=\lambda_f(C(0))=0$. Thus
$$
       \lambda_f([X^n]\{(\vartheta Z)B+Z(\vartheta B)\})=0.                \tag{4}
$$
All products here keep the given order in the group algebra.

Evaluating $(\vartheta Z)B$ at $\xi$ gives $\xi F_\xi'(\xi)/N(a_\xi)$ after applying $\lambda_f$. Its constant term is zero and its degree is at most $2p<2n$. Summation over all $\xi\in\mathcal C$ therefore retains just $-n$ times its coefficient at $X^n$. Using (2) and (4) proves the single coefficient identity
$$
 -2(L_\gamma/p)Q'_A(1)
   =n\,\lambda_f\!\left([X^n]\big\{(\vartheta Z)B-Z(\vartheta B)\big\}\right)
                         \quad\bmod p .                                   \tag{5}
$$
In particular it suffices to assemble the two arrays from $p+1$ norm-$p$ vertices and the fixed old multiplication table. The differentiated expression survives the vanishing of the undifferentiated product on the whole circle. The claim is an identity for the original scalar. It does not assert that the specific ordered derivative in (5) has nonzero projection under $\lambda_f$ for infinitely many primes.
