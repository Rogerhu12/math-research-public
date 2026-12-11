# Coarse ordered blocks and two explicit descent classes when nine divides p plus one

Let $J=1728-3u^2$ be an integral actual B2 point with $9\mid p+1$. Put
$$
          m'=(p+1)/3,\quad M=\mathbf Q(\omega),\quad
          Y=u/24,\quad d=1-Y^2,\quad t=v_3d .
$$
Use the **three** orbits $B_j$ of the order-$m'$ subgroup of the actual projective Cartan. They are unions of the fine blocks of [the actual ternary construction](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md). Label them with complex conjugation $j\mapsto-j$ and $g B_j=B_{j-\chi_V(g)}$ over $M$, where $V=-[p]$ in additive rational cube classes. Use $A:y^2=x^3+1$, $P=(0,1)$, $\pi=1-\omega$ and the ordered lifts $T_H$ of [the ordered binary proof](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md), §1. Write
$$
      L_j=\sum_{H\in B_j}T_H,\quad S_j=\pi L_j,\qquad
      W_i=S_0+[\omega^i]S_1+[\omega^{-i}]S_2\quad(i=\pm1).
$$

**Theorem.** The unadjusted points
$$
               Q_+=-[\omega](L_0-[\omega]L_2),\qquad
               Q_-=L_0-[\omega^2]L_2                             \tag{1}
$$
are rational on $E_i:y^2=x^3+\xi_i^2$ with $\xi_i=d^2p^{-i}$ under the usual identification with $A$ by real cube roots. They satisfy $3Q_i=W_i$ and $S_0=Q_++Q_-$. They are formal at three and each finite $Z_i=y(Q_i)/\xi_i$ satisfies $v_3 Z_i\le-2$.

Take $\bar R=(-\sqrt[3]d,Y)\bmod p$ with rational residue and define $kP=-m'\bar R$ on $A(\mathbf F_p)$. Then the **full rational descent classes** are
$$
        \boxed{\displaystyle
         c_i=\left[\frac{Z_i-1}{Z_i+1}\right]= i k [p]}
                  \qquad(c_i=0\text{ at }O).                    \tag{2}
$$
Both coarse points reduce to $O$ on $A$ at every $q\nmid6p$ with $3\nmid v_qd$. In particular if $k\ne0$, $p$ is a local cube at every such prime. If $p\mid d$ then $k=0$.

The fine blocks have infinite order by [the all-height theorem](R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md). This assertion does not by itself imply nonvanishing of a sum over a coarse block.

## 1. Orientation and descent without a torsion ambiguity

The projective field over $M$ is cyclic of order $p+1$. Its cubic quotient kills any inertia of order dividing three since $3\mid m'$. At two the projective extension is unramified. At $q\nmid6p$ the good-twist and order-three alternatives of [the support argument](R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md), §4, apply before taking the cubic quotient. At three wild inertia has projective order dividing three by the automorphisms of the good special fiber in characteristic three, and tame inertia has no cubic quotient there. Thus the cubic quotient is unramified away from $p$ over $M$. Its Kummer line has a rational generator since conjugation acts by inversion both on the quotient and on the roots of unity (use norm in degree two on the fixed Kummer classes). The rational generator has valuation divisible by three at every prime other than $p$ by unramifiedness, also at three since the ramification index in $M$ is two. Nontriviality and rational factorization now allow the choice $V=-[p]$. The block origin fixed by conjugation is unique because its action on the three labels is a reflection. In particular $V_3=0$ since $p=-1\bmod9$.

We have $\sum L_j=O$. Indeed the sum over all kernels maps by $\pi$ to the zero total Hecke sum of the sextic construction, so is constant in $\ker\pi$ on the connected geometric marked source. One can work on a connected component of symplectic full level six. At a cusp the ordered binary labels specialize to the same binary cusp on every target: the unique canonical order-two subgroup of the Tate curve is transported to the canonical one by every odd-degree quotient. This singles out the cusp on $X(2)$. The Möbius $h_0$ there has the same value for every target. Its three cusp values distinguish the three lifts of $O$ by (4) of the ordered binary proof. Thus the sum specializes to $p+1$ times the same point of order dividing three, giving the assertion.

The transformation formulas are now
$$
       gL_j=[\omega^{-\chi_d(g)}]L_{j-\chi_V(g)}\quad(g\in G_M),
                   \qquad c L_j=-[\omega]L_{-j}
$$
for complex conjugation $c$. In the first formula $m'P=0$ kills the deck translation. For the second, $\bar\pi=-\omega^2\pi$ and $cR_H=R_{cH}$ with the real source choices, so $cT_H$ differs from $-[\omega]T_{cH}$ by a common translation in $\langle P\rangle$. It is common because conjugation acts on the binary order by the same permutation at both ends and sends the coefficients of $h$ to those of $1/h$. The corresponding quotient of the Möbius cube roots is constant, being a cube root of unity. Again the sum kills that translation.

Substituting $\sum L_j=O$ into (1) gives $cQ_i=Q_i$ and
$gQ_i=[\omega^{-\chi_d(g)+i\chi_V(g)}]Q_i$ over $M$. These are exactly the laws for $\xi_i$, since $\chi_{\xi_i}=2\chi_d+i\chi_V$. The three-multiple and sum identities follow as in the ordered binary proof. There has been no adjustment by torsion.

## 2. A wild orbit sum at three

Use $v(3)=1$. If $3\nmid t$, the local binary cubic $U=[(Y-1)/(Y+1)]$ is independent of $[d]$ over $M_3$, as in the ordered binary proof. Choose wild inertia $g$ with $\chi_U=1$ and $\chi_d=0$. This is possible on wild inertia itself: any nonzero rational cube class over $\mathbf Q_3$ remains ramified over $M_3$, since otherwise its splitting field over $\mathbf Q_3$ would be abelian. The binary permutation is a three-cycle and the projective action on $p$-lines has order three by the faithful wild action on both prime-to-three markings. It has no fixed line since $p\equiv2\bmod3$. These triples stay within each coarse block, since the cubic quotient kills this action.

By (4)–(5) of the ordered binary proof $gT_H=T_{gH}+P$. The three points for the orbit therefore sum to
$$
                             T+gT+g^2T,\qquad T=T_H .
$$
We show this is formal on $A$ in the original model. Use the ordered source $z=\lambda+1$, $B(z)=z^2-3z+3$ and transported $Z_H(z)=\lambda_H+1$ from [the marked target construction](R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation.md). The exact Möbius identity gives $y(T)=\pm(2Z_H(z)-3)$. With $a=v(y(T))$ and $b=vB(z)$ we have
$$
        (a,b)=(1/6,1/3)\quad(3\nmid u),\qquad
        (a,b)=(1/2,1+t/3)\quad(v_3u=1).
$$
Indeed the source valuations follow from the marked formula for $d$, and the transported series have unramified integral coefficients, constant in $3W(\overline{\mathbf F}_3)$ and unit linear term. The binary cyclic transformation gives $v(gz-z)=b$ by the anharmonic formula. Because $g$ fixes the unramified coefficients, $v(gy-y)\ge b$.

Take $w^4=3$, fixed by wild inertia, and the good model $x=-1+w^2 X$, $y=w^3Y'$, with
$$
                     Y'^2=X^3-w^2 X^2+X .
$$
We have $v(x+1)=2a/3$: reduction forces $x=-1$ in the residue field and the cubic term in the expansion of $x^3+1$ strictly dominates when $v(x+1)<1/2$, while the other range would give valuation at least $3/2>2a$. Thus $T$ lies in the good formal group with parameter $f=-w(x+1)/y$ of depth $1/4-a/3\ge1/12$. Also
$$
          v(gx-x)\ge\min(1/2,(a+b)/3)\ge a .
$$
This follows from $v((gx)^3-x^3)\ge a+b$ and the same cubic expansion around a unit. Substitution gives $v(gf-f)\ge1/4$, since $b\ge4a/3$. The group difference $D=gT-T$ therefore has good formal depth at least $1/4$. The difference $gD-D$ has depth strictly greater than $1/4$, as wild inertia acts trivially on each valuation graded piece. The sum is
$$
                             3T+3D+(gD-D).
$$
All terms have depth $>1/4$: multiplication by three has linear coefficient three, terms of degrees two through eight divisible by $w$ by supersingularity, and higher terms give depth at least $9/12$. A good formal point of depth $>1/4$ is formal in the original model by $x=-1+w^2X$. This proves the assertion for all these triples, hence for all $L_j$ when $3\nmid t$.

## 3. The deeper CM comparison

For $t\ge2$ put $s=t/3$ and use the CM source and marked comparison points $R_H^0$ of [the improved formal estimate](R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth.md), §1. On the good Legendre special fiber the projective order-three translation $\gamma:(x,y)\mapsto(x+1,y)$ belongs to the actual Cartan. For $3\nmid t$ this follows from the wild element above, and for $3\mid t$ from the Frobenius argument of §3 of the ordered binary proof. Since $9\mid p+1$ its order-three group preserves **each** coarse block. The order-three CM automorphism lifting it acts without fixed $p$-line. On a CM orbit of three kernels the transported $R_H^0$ differ by successive applications of a single nontrivial $[\omega^{\pm1}]$: the CM automorphism cycles the three necklace labels, and preserves binary orientation. To see the first assertion, its action on three-torsion is nonscalar unipotent of order three (the degree of $1-\omega$ is three), hence a three-cycle on the necklaces. Therefore $S_j^0=O$ for all $j$. On the ordered lifts it adds a common deck shift by a multiple of $P$, so the three ordered lifts sum to zero as well by $1+\omega+\omega^2=0$ and $3P=0$.

When $3\mid t$, $s\ge1$ and (9) of the ordered binary proof applies term by term. It uses only the local distance from the CM point and the binary lift prescription. It gives $L_j$ formal also in this remaining case. Thus (1) is formal for every $t$.

We need a little more precision on the $S_j$. In the notation of the improved formal estimate, $B(z_0)=0$, $v(z-z_0)=s+1/2$, $v(B(z)/3)=s$, $h^3=1-B(z)$ and $v(h-1)=s$. We claim
$$
                        v(z_A(S_j))\ge s+1/2,\qquad z_A=-x/y .    \tag{3}
$$
Indeed the quantities $(x_H-x_H^0)/(B(z)/3)$ are congruent **to one another modulo valuation at least $1/2$**. The exact difference quotient for $B(Z_H)$ divided by $B(z)$ is the product
$$
 \frac{Z_H(z)-Z_H(z_0)}{z-z_0}
       \frac{Z_H(z)+Z_H(z_0)-3}{z+z_0-3} .
$$
The first factor equals the linear coefficient of the unramified series $Z_H$ modulo depth $1/2$. So does the second: the constant and quadratic errors have depth at least one and the denominator has depth $1/2$. Their product is thus $-1$ modulo depth $1/2$ by the marked tangent identity. Also $B(Z_H(z_0))/3$ is $2$ modulo the same depth, and $W_H(z),W_H(z_0)$ in the marked unit formula are one modulo depth $1/2$ and differ by depth at least $s+1/2$. Substitute into
$$
             x_H=-\zeta\,8\sqrt[3]2\,h^2 B(Z_H(z))/(3W_H(z)^2)
$$
and its centered counterpart with $h=1$. The factor $-\zeta\,8\sqrt[3]2$ and $(h^2-1)/(B(z)/3)$ are common to the block; neither needs to be replaced by its residue. This proves the claim on the differences.

All the $y_H^0$ are units in the unramified completion over $M_3$, of value group $\tfrac12\mathbf Z$. Their inverse sum over the block is zero on reduction because $S_j^0=O$ and the additive coordinate on the smooth reduced cubic is $(x+1)/y$ with $\bar x_H^0=1$. Thus that sum has valuation at least $1/2$. Translation to the origin has linear term $(x_H-x_H^0)/(2y_H^0)$ and integral higher terms, and the formal group sum is additive up to terms of depth at least $2s\ge s+1/2$. This proves (3).

The formal logarithm on $A$ is isometric and $\pi$ has multiplier of valuation $1/2$. Thus (3) gives $v z_A(L_j)\ge s$ and the same bound for $Q_i$. For $t=-2$ or $1$ we already have formality, and $v_3\xi_i=2t=2\bmod3$, so $v_3 Z_i\equiv-2\bmod3$ by the rational equation $Z_i^2-1=\xi_i(x(Q_i)/\xi_i)^3$. This gives $v_3 Z_i\le-2$ whenever finite in all cases. Hence each $c_i$ is a local cube at three.

## 4. The global classes

At $q\nmid6p$ with $3\nmid v_q d$, tame inertia normalized by $\chi_d=1$ permutes the lines in triples within each block. On reduction the law on the ordered lifts is
$$
                       \bar T_{gH}=[\omega]\bar T_H-\chi_U(g)P .
$$
Again each triple sums to $O$, so $\bar L_j=\bar Q_i=O$. Thus $c_i$ is even a local cube (the ratio reduces to one if the point is nonzero). At all other off-$6p$ primes the twist valuation is a multiple of three, so the descent valuation vanishes modulo three by the rational equation.

At $p$ all $\bar T_H$ agree and $\pi\bar T_H=-\bar R$ by the relative Frobenius argument of §4 of the ordered binary proof. Consequently both $\bar Q_i=-kP$ by (1), whence
$$
                    v_p c_i=-k(2v_pd-i)=i k\bmod3 .
$$
Here $p\mid d$ implies $\bar R=\pm P$ and $3\mid m'$, so $k=0$ in that case. The only remaining possible valuation is at two. Since $p=-1\bmod9$ is a local cube at three, $2$ is not, and $c_i$ is, this last exponent is zero modulo three. This proves (2) and the local assertion for $p$ at every defect.
