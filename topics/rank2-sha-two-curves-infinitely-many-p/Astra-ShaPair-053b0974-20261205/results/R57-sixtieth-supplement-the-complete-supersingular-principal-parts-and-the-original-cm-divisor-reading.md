# The supersingular residue formula for the original marked Kummer coordinate

Let $E:y^2=x^3-x$, and use the signed three-prime Jacobian quotient and the conductor-one CM point of R57.59. Fix $p>3$ on its horizontal ray. Thus $p$ is inert in $\mathbf Q(i)$, is split in $k=\mathbf Q(\sqrt{-30003})$, and represents $[P_3]$ in the class group of $k$. Retain the stated fixed dyadic congruence and the old toric vector. We work at precision $m=p$. Let $X$ be the geometric special fibre of the smooth proper Shimura curve at the fine level of that result. All divisors and differentials below are on the full list of its geometric components. A prime-to-$p$ descent or fixed old trace is applied with its actual coefficients. In particular, $S$ below is the set of supersingular points of this curve at the study prime.

Write $Q:J[p]\twoheadrightarrow E[p]$ for the polarized finite-flat quotient. Normalize the coordinate on the one-dimensional Lie quotient in R57.59 using the invariant differential of $E$, up to the common allowed $\mathbf F_p^\times$. Denote the resulting regular differential on $X$ by $\omega$. Let $D$ be the reduction of the actual degree-corrected principal CM mark, with the old trace understood. The degree on each component is zero. Before the old trace the correction is $[x]-4^{-d}T_3^d[x]$, with the fixed component exponent $d$. All its support is ordinary. For a rational function $G$ regular at this support put $G(D)=\sum_y D_yG(y)$.

There is a rational function $G$ on each component, regular on its ordinary locus, whose value on $D$ gives the first digit of the finite Kummer coordinate in R57.59. It satisfies $dG=\omega$. We compute its complete principal parts and hence this value using an independent differential $\eta_D$ determined by the original marked divisor up to a regular differential. No lift of $Q$ to a characteristic-zero elliptic quotient is needed.

## Constructing the primitive

The invariant differential of $E$ restricted to $E[p]$ pulls back under $Q$ to a member of $\omega_{J[p]}=\omega_J/p$. This is the line used above. Indeed in $J\to B=J/\ker Q\to J$ with composite $[p]$, the first map on $J[p]$ is exactly $Q$ with image $\ker(B\to J)=E[p]$. On the special fibre its differential on the Lie of $J[p]$, which is ${\rm Lie}\,J$, identifies ${\rm Lie}\,J/d(B\to J){\rm Lie}\,B$ with the Lie of this kernel. It is surjective onto that line: the invariant-differential sequence for $\ker Q\to J[p]\to E[p]$ alone need not give this, but the two integral isogeny matrices have product $pI$ and the second has exactly one elementary divisor $p$, the others units, by R57.59. The first therefore has one unit elementary divisor on this line. This verifies the same coordinate up to a unit. The square for Verschiebung of finite flat groups commutes with $Q$. Verschiebung pulls the invariant differential of the supersingular $E$ back to zero. On the differentials of an abelian variety this pullback, with the Frobenius twist of the coefficients, is the Cartier operator. Restricting to $J[p]$ and pulling back by Abel–Jacobi therefore gives
$$
                         {\mathcal C}\omega=0.                       \tag{1}
$$

Use the Morita Hodge line $L$ of the quaternionic curve and its polarized Kodaira–Spencer isomorphism ${\rm KS}:L^2\simeq\Omega_X^1$ on each fine component. The polarization identifies the two Morita lines here, with the determinant marking fixed on that component. Equivalently one may use both the line and its polarized dual. The Hasse invariant $H\in H^0(X,L^{p-1})$ has a simple zero at every $s\in S$ and no further zeros. This follows from the universal deformation of the one-dimensional height-two $p$-divisible group, as in Kassaei, Proposition 6.3. On the ordinary locus pass to the Igusa cover carrying a generator $e$ with $e^{p-1}=H$. Put
$$
     \tau={\rm KS}(e^2),\qquad \partial h=dh/\tau,\qquad
     G=\partial^{p-2}(\omega/\tau).                                  \tag{2}
$$
The ordinary Serre–Tate expansion for paired frames identifies $\tau=d\log t$ and $\partial=t\,d/dt$; this is the Kodaira–Spencer formula of Liu–Zhang–Zhang, Proposition 2.2.6 and Theorem B.2.3. Under $e\mapsto c e$ the right side of (2) scales by $c^{-2(p-1)}=1$ for $c\in\mathbf F_p^\times$. Thus $G$ descends as a rational function and is regular at all ordinary points.

For the derivative identity work in the completed ordinary disk $t=1+T$. The functions $1,t,\ldots,t^{p-1}$ are a basis over the power-series ring in $T^p$. Write $\omega/\tau=\sum_{j=0}^{p-1}b_j(T^p)t^j$. For $j\ne0$, $t^j\,d\log t$ is exact. The Cartier operator sends the $j=0$ term to $b_0(T^p)^{1/p}d\log t$, since ${\mathcal C}(d\log t)=d\log t$. Thus $b_0=0$ by (1), and $\partial^{p-1}(\omega/\tau)=\omega/\tau$. This proves $dG=\omega$ on the curve. The R57.59 formula (4) at $a=1$ identifies the principal-point coordinate with the value of (2); the displayed $1/(p+1)$ there is $1$ in the residue field. Equivalently one may sum (2) over the actual $D$. Indeed before removing the degree correction, the same quasi-canonical trace computation applied linearly to every term gives exactly $G(D)$; it equals the uncorrected evaluation after the $a_3(E)=0$ correction computation of R57.59. For projected marks one takes the full fixed old trace on both sides.

## Exact local principal parts

At $s\in S$ choose a base parameter $z$, $z(s)=0$, and a frame $l$ of $L$. In the completed local ring write
$$
 H=h(z)l^{p-1},\qquad {\rm KS}(l^2)=b(z)\,dz,\qquad
 \omega=w(z)b(z)\,dz.
$$
Set $a_s=h'(0)$, $b_s=b(0)$, $w_s=w(0)$. The first two are nonzero. On the normalized Igusa cover $e=u l$, where $u^{p-1}=h(z)$. It has ramification index $p-1$, and $u$ is a parameter. Therefore
$$
 \tau=(p-1)\frac{b(z)}{h'(z)}u^p\,du,\qquad
 \partial=\frac{h'(z)}{(p-1)b(z)}u^{-p}\frac d{du},\qquad
 \omega/\tau=w(z)u^{-2}.
$$
At each application of $\partial$ the pole order increases by at most $p+1$. After $p-2$ applications its order upstairs is at most $2+(p-2)(p+1)=p(p-1)$, hence downstairs at most $p$. The coefficient of the upstairs term of this maximal order is
$$
 w_s(-a_s/b_s)^{p-2}
       \prod_{j=0}^{p-3}(-2-j(p+1))=w_s(-a_s/b_s)^{p-2},
$$
using Wilson's theorem in $\mathbf F_p$. Since $u^{-p(p-1)}=h(z)^{-p}$ and $dG=\omega$ is regular, all polar terms of orders $1,\ldots,p-1$ vanish. The entire principal part on $X$ is consequently
$$
          {\rm PP}_s(G)=-w_s a_s^{-2}b_s^{\,2-p} z^{-p}.              \tag{3}
$$
This also proves that $s$ is a pole exactly when $\omega(s)\ne0$. These principal parts determine $G$ up to a constant on each projective component. A componentwise constant makes zero contribution to $D$.

## The differential with residues at the prescribed mark

First clear the fixed prime-to-$p$ denominators of $D$ by $N$. Over $\overline{\mathbf F}_p$, multiplication by $p$ on the geometric points of ${\rm Pic}^0$ is onto, including for an inseparable $p$-isogeny. Choose an integral divisor $\widetilde D$ of multidegree zero representing a $p$-division of $[ND]$. There is a rational function $v$, component by component, with
$$
        {\rm div}(v)=ND-p\widetilde D,\qquad
        \eta_D=N^{-1}\frac{dv}{v}.
$$
This logarithmic differential has residue $D_y\bmod p$ at every $y$. It has at most simple poles, so its only possible poles are at the ordinary support of $D$. In particular it is regular at every supersingular point even if $\widetilde D$ meets that point. Its Cartier operator is itself. Two choices give differentials differing by a global regular differential. If unramified coefficient scalars outside $\mathbf F_p$ are used for old projections, apply this construction to each underlying rational divisor first and then combine the resulting answers with those scalars.

Put $e_s(D)=(\eta_D/dz)(s)$ in the parameter already chosen. For a differential regular at $s$ and fixed by Cartier, the coefficient of $z^{p-1}dz$ equals $e_s(D)^p$. Apply the residue theorem on $X$ to $G\eta_D$. At the ordinary points its residue sum is $G(D)$, and at $s$ its residue is the coefficient of (3) times $e_s(D)^p$. This gives the finite marked formula
$$
 \boxed{\displaystyle
     G(D)=\sum_{s\in S}w_s\,a_s^{-2}b_s^{\,2-p}\,e_s(D)^p.}          \tag{4}
$$
Both the sign and the exponent $p$ follow from residues on the base curve. The formula for a scalar combination of divisors uses the same linear combination of their right sides. For any two choices in constructing $\eta_D$, the difference of the two supersingular residue sums is zero by the residue theorem applied to $G$ times their holomorphic difference. The local expressions in (4) are invariant as residues under change of $z$ and $l$. This argument does not require a rational $p$-division over the finite field of definition of the mark. The total is in its prescribed residue field by descent, and it lies in the $[P_3]$-anti-invariant line under the isolation of R57.59.

There is a uniform geometric check on the summands. On a fine connected component of genus $g_X>1$ the number of supersingular points is $(p-1)(g_X-1)$, by the simple-zero divisor of $H$ and the Kodaira–Spencer formula. If $\omega$ and $\eta_D$ are both nonzero on that component, the first has at most $2g_X-2$ zeros and the second at most $2g_X-2+n_D$ zeros, where $n_D$ is the number of its simple poles there. Thus at most $4g_X-4+n_D$ supersingular summands on that component vanish. The stated count requires a nonzero differential on the component, for example a nonzero prescribed residue ensures this for $\eta_D$. Even when most summands are nonzero, they can cancel in the residue field. A nonzero value of (4) proves positive order of the original global $Z$ by R57.59, hence the finiteness consequence of R57.25 and R57.33. Nonvanishing of the full sum on an infinite set of study primes remains open.

Sources. P. L. Kassaei, *P-adic modular forms over Shimura curves over totally real fields*, Compositio Math. 140 (2004), Proposition 6.3, https://doi.org/10.1017/S0010437X03000150 . Y. Liu, S. Zhang and W. Zhang, *A p-adic Waldspurger formula*, Duke Math. J. 167 (2018), Proposition 2.2.6 and Appendix B, Theorem B.2.3, https://web.math.princeton.edu/~shouwu/publications/pWalds.pdf . The finite-flat quotient and finite-jet identification used here are the actual R57.33 and R57.59 constructions.
