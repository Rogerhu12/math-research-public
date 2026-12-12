# Two rational Mordell points with opposite descent signs from an odd theta profile

Use the three individual ratios $R_i$ of [the anharmonic test](R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md), attached to an actual non-CM exceptional pair and its imaginary quadratic Cartan field $K$. Write $k$ for a squarefree integer with $K=\mathbf Q(\sqrt{k})$, and $\delta$ for the rational squareclass of the two-division sign of the original elliptic curve. Put
$$
 z_i=\frac{R_i^3}{R_1R_2R_3},\quad s=\sum_i z_i,\quad
 S=s+\bar s,\quad V=s\bar s,\quad
 \Delta=16\prod_{i<j}(z_i-z_j)^2 .
$$
**Theorem (proved).** For nonintegral $j(E)$ the following holds for every profile when $p$ is large. For integral $j(E)$ it holds outside a bounded number of profiles, with one choice per $r$. The companion
$$
       E_z:\quad y^2=x^3-sx^2+\bar s x-1
$$
is defined over $K$, has $E_z[2]\simeq E[2]$ over $K$, and has nonzero rational discriminant $\Delta$ of squareclass $k\delta$. On the rational Mordell curve
$$
       B:\quad y^2=x^3-1728\Delta
$$
the point $P=(c_4(E_z),c_6(E_z))$ and its conjugate are independent over $\mathbf Z$. In fact
$$
         P+\bar P\in 3 B(\mathbf Q),\qquad
         P-\bar P\in B(K)^-
$$
are both nontorsion. This gives positive rank over $\mathbf Q$ for both $B$ and its quadratic twist by $k$. Across all these profiles each of the two families varies by cubic twists only. The proof below gives its exact discriminant parameter, without assuming its class modulo cubes fixed.

## 1. Scalar identities

The Galois action of the anharmonic test permutes the $z_i$ over $K$ and permutes their inverses outside $K$. Since $\prod z_i=1$, we have $\bar s=\sum z_i^{-1}=\sum_{i<j}z_i z_j$. In particular the displayed cubic has roots $z_i$ and when they are distinct their labels furnish the asserted isomorphism of two-torsion modules. Its alternating product transforms by the original binary sign times the Cartan sign, because inversion multiplies that product by $-1$. This proves the discriminant assertion, with
$$
 \Delta=16(V^2-4S^3+12VS+18V-27).
$$
The standard invariants are
$$
 X=c_4=16(s^2-3\bar s),\qquad Y=c_6=64s^3-288V+864,
                   \qquad X^3-Y^2=1728\Delta .
$$
The quantities here and the explicit points below have height $O(H)$ by [the individual height calculation](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md) and elementary height inequalities, with $H=h(j(E))$.

Set
$$
 A=R_1/R_2+R_2/R_3+R_3/R_1,\qquad
 C=R_2/R_1+R_3/R_2+R_1/R_3,\qquad D=A+C .
$$
Even permutations preserve both sums, odd ones interchange them, and inversion interchanges them. Thus $D\in\mathbf Q$ and
$$
             AC=S+3,\qquad A^3+C^3=V+6S+9,\qquad
                    (A^3-C^3)^2=\Delta/16.                      \tag{1}
$$
Indeed the cross terms in $AC$ are the $z_i$ and their inverses. In the sum of cubes the pure cubes total $V-3$, the terms with two equal factors total $6S$, and the two triple products contribute $12$. The final identity follows by subtracting $4(S+3)^3$ from $(V+6S+9)^2$.

## 2. Explicit third of the trace

The following formulas are used only where $X\ne\bar X$, $S+3\ne0$, and $D^2-S-3\ne0$, verified below. Write $B_b:y^2=x^3+b$. Define
$$
 \begin{split}
 Q&=(16(S+3),-32(V+6S+9))\in B_{64\Delta}(\mathbf Q),\\
 Q_0&=(48(D^2-S-3),-288D(D^2-S-3))\in B(\mathbf Q).
 \end{split}                                                     \tag{2}
$$
For the first membership use (1). For the second, with $U=S+3=AC$ and $L=D^2-U=A^2+AC+C^2$, note
$$
             48^3 L^3-288^2 D^2 L^2
                  =27648(D^2-4U)L^2=1728\Delta .
$$

Use the maps
$$
 \phi_b:B_b\longrightarrow B_{-27b},\qquad
       (x,y)\longmapsto
       \left(\frac{x^3+4b}{x^2},\frac{(x^3-8b)y}{x^3}\right).
$$
Direct substitution verifies the equations. They extend over the smooth curves, take infinity to infinity, and pull back $dx/(2y)$ to itself, so they are isogenies in characteristic zero. Their kernels consist of infinity and the two points with $x=0$. Consequently the map from $B$ obtained by applying $\phi_{-1728\Delta}$, scaling coordinates by $(1/9,1/27)$ and then applying $\phi_{64\Delta}$ is multiplication by three: it is an endomorphism with differential three, which determines it in characteristic zero.

Under the first map and scaling, $Q_0$ goes to $Q$. For example before applying $\phi_{-64\Delta/27}$ one can equivalently scale $Q_0$ to $(16L/3,-32DL/3)$. Substitution using $\Delta=16(D^2-4U)L^2$ gives the image $(16U,-32D(D^2-3U))=Q$. Finally $\phi_{64\Delta}(Q)=P+\bar P$. Indeed the secant through $P,\bar P$ has slope
$$
                    m_+=4(S^2-V)/(S+3).
$$
The two coordinate equalities reduce to
$$
 \begin{split}
      m_+^2-X-\bar X&=16U+\Delta/U^2,\\
      m_+\big(X-16U-\Delta/U^2\big)-Y
             &=-32(V+6S+9)\big(1-\Delta/(8U^3)\big),
 \end{split}
$$
by substituting $\Delta=16((V+6S+9)^2-4U^3)$ and $s^2=Ss-V$. Hence $[3]Q_0=P+\bar P$.

## 3. True poles

At any true pole use the data $b=b_r$, $g=g_r$, $C_3,C_o,T,d$ of the anharmonic test §2, so $v_q(T)=d$. Write $h=C_3T^b$ and use $\sim$ for quotient reducing to one. Then
$$
 z_1-1\sim-h,\qquad z_2-1\sim-h,\qquad z_3-1\sim2h,\qquad
                         z_1-z_2\sim3C_o T^{b+g/2}.
$$
The first three follow from the individual expansions of the anharmonic test. The fourth follows from its odd-index difference after cubing the two ratios. Thus $v_q(\Delta)=(6b+g)d$ and the $z_i$ are distinct. Put $u=s-3$, $v=\bar s-3$. Since $\prod z_i=1$,
$$
        u-v=\prod_i(z_i-1)\sim2h^3,\qquad u\sim v\sim3h^2.
$$
For the latter assertion use $u=-\sum_{i<j}(z_i-1)(z_j-1)-\prod_i(z_i-1)$. This gives
$$
       X\sim\bar X\sim144h^2,\qquad
       Y\sim1728h^3,\qquad \bar Y\sim-1728h^3,\qquad
       X-\bar X=16(u-v)(S+3)\sim288h^3 .
$$
Also $S+3\sim9$, $D\sim6$, $D^2-S-3\sim27$. The companion invariant $J_z=X^3/\Delta$ satisfies
$$
            v_q(J_z)=-g d,\qquad
            v_q(J_z-\bar J_z)=(b-g)d ,
$$
since the sum $X^2+X\bar X+\bar X^2$ has order $4bd$.

The slope to form $P-\bar P$ is $m_-=(Y+\bar Y)/(X-\bar X)$. Expanding gives the exact identity
$$
             Y+\bar Y=576(u^2-uv+v^2)+64(u^3+v^3),
$$
hence $m_-\sim18h$. The coordinates of $P-\bar P$ have leading terms $(36h^2,216h^3)$, since they are $m_-^2-X-\bar X$ and $m_-(X-x(P-\bar P))-Y$. For $P+\bar P$ the leading terms are $(144,-1728)$ by (2) and the isogeny formula, or $m_+\sim12$. The same computation gives $(1296,-46656)$ for $Q_0$.

Over a finite extension scale by $(\Delta^{-1/3},\Delta^{-1/2})$ to $y^2=x^3-1728$, which has good reduction at $q>3$. The formal parameters $-x/y$ of the two points $P+\bar P,P-\bar P$ have respective orders
$$
                       (b+g/6)d,\qquad (g/6)d.
$$
Both points are nonzero and nontorsion. Indeed each order exceeds $1/(q-1)$, and the formal logarithm is injective in this range. Independence follows by the opposite actions of conjugation on these two points.

## 4. Archimedean specialization

For $H_\infty\ge c_0p$ take the notation $T,Z=Z_r,F_i$ of [the archimedean anharmonic calculation, §1](R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height.md) and $\rho=T^b$. This includes integral sources by [the uniform lower bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) $H\gg p$. On the circle $|\rho|\le\exp(-c\sqrt p)$ for fixed $c>0$. Put
$$
 \ell_i=2F_i-F_j-F_k,\qquad
 U=\tfrac12\sum_i\ell_i^2,\qquad W=\ell_1\ell_2\ell_3,\qquad
                         \mathcal D=4U^3-27W^2.
$$
These symbols are local to this section. By (1) of the archimedean anharmonic calculation,
$$
 z_i=1+\rho\ell_i+O(|\rho|^2),\quad
 u,v=\rho^2 U+O(|\rho|^3),\quad
 u-v=\rho^3 W+O(|\rho|^4),\quad
 \Delta=16\rho^6\big(\mathcal D+O(|\rho|)\big).
$$
Here $\sum\ell_i=0$ and $\mathcal D=\prod_{i<j}(\ell_i-\ell_j)^2$. We restrict to the profiles retained in the archimedean anharmonic calculation, where the individual ratios are distinct. Since $R_i=1+o(1)$ uniformly, cubing preserves this distinctness, so $\Delta\ne0$. Also $S+3\to9$, $D\to6$ and $D^2-S-3\to27$ uniformly.

Each $\ell_i$ is nonzero as an analytic function of $Z$ on every vertical fibre. Indeed the coefficient of the odd frequency $f-2\mu$ is twice the corresponding coefficient of $F_3$ or its negative, as $F_1,F_2$ have only even frequencies. Thus $W$ is not identically zero. By the compact-annulus zero-count argument of the archimedean anharmonic calculation we may require $|W|\ge p^{-C}$ off a further bounded set of profiles. In particular $X\ne\bar X$. The point $P+\bar P$ tends to $(144,-1728)$ before scaling, whereas the scaling to $y^2=x^3-1728$ has $|\Delta|\to0$. It is therefore nontorsion for large $p$: the scaled point has degree at most twelve and there are only finitely many torsion points of bounded degree on this fixed curve, by the bounded height of torsion on a fixed elliptic curve and Northcott's theorem.

For the minus sign let $X_-=x(P-\bar P)$. The formulas of §3 give, with some absolute exponent $C'$ depending on $c_0$,
$$
            X_-=\rho^2\left(16\,\frac{U^4-6UW^2}{W^2}
                                    +O(p^{C'}|\rho|)\right).
$$
If the scaled point is torsion then $X_-^3/\Delta$ is in a fixed finite set of complex numbers, again by bounded degree. For each such number $e$ the equation implies
$$
            256(U^4-6UW^2)^3-e W^6\mathcal D=O(p^{C''}|\rho|).       \tag{3}
$$
The analytic expression on the left is not identically zero on any vertical fibre. At $T=0$ one has $(\ell_1,\ell_2,\ell_3)=(-F_3,-F_3,2F_3)$, $U=3F_3^2$, $W=2F_3^3$, so $\mathcal D=0$ and $U^4-6UW^2=9F_3^8$. For $T\ne0$ the ratio
$$
 \frac{\ell_1-\ell_2}{\ell_1-\ell_3}
                   =\frac{F_1-F_2}{F_1-F_3}
$$
is nonconstant in $Z$ by the archimedean anharmonic calculation §1. Thus $U^3/W^2$ is nonconstant: on the projective line of zero-sum triples it is a nonconstant rational function, with a pole at $(1,-1,0)$ and a finite value at $(-1,-1,2)$, and the displayed ratio is a projective coordinate. Dividing the left side of (3) by $W^8$ now gives the nonzero polynomial
$$
                    256 t(t-6)^3-e(4t-27),\qquad t=U^3/W^2,
$$
on this nonconstant function. Applying the same compact-annulus argument to each of the finitely many expressions in (3), its left side has a polynomial lower bound off $O_{c_0}(1)$ profiles. The right side is exponentially small, which excludes all these torsion possibilities. Opposite conjugation signs again give independence.

## 5. The remaining twist parameter

Equation (1) gives a rational parameter $\lambda\ne0$ with $\Delta=k\delta_0\lambda^2$ for any fixed representative $\delta_0$ of $\delta$. This identifies the rational curves $B$ across profiles as cubic twists of one fixed base and the same holds for their twists by $k$. Making their $j=0$ models identical by scalings and quadratic twisting over $\mathbf Q$ would require the ratios $\Delta/\Delta'$ to be cubes in $\mathbf Q^\times$ and for the present square ratios this is equivalent to sixth powers. The calculation gives no such conclusion. Over extensions adjoining the cube roots of these rational $\lambda$ the models become isomorphic, but their common field may grow with the family.
