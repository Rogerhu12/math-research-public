# R2011 — Exchanging the CM source and target and comparing the two cyclic point indices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md)。以下保留全部证明正文。

# Exchanging the CM source and target and comparing the two cyclic point indices

Put
$$
 K=\mathbf Q(\lambda),\qquad \lambda=\sqrt{-3},\qquad
 u=\sqrt[3]{3}>0,\qquad R=\mathcal O_K/p ,
$$
and write
$$
   A:\ y^2=x^3+225,\qquad B:\ y^2=x^3+2025,\qquad
                             C:\ y^2=x^3+25.
$$
Here $C$ is the curve denoted by $X$ in [R1996](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md). We keep the primes, logarithm generators, old conductor $90$, and finite exclusions of R1996, [R2002](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md), [R2003](../notes/2026-12-11-repeated-inert-derivatives-the-exact-old-prime-correction-and-strict-rank-bounds.md) and [R2005](../notes/2026-12-11-the-unique-local-coefficients-of-the-rank-one-companion-and-the-leading-repeated-inert-derivative.md). We allow fixed additional exceptions determined by the maps below.

We construct a second system, using the original $A$-parametrization as source and $C,B$ as targets. The initial $B$ value is a nonzero fixed CM multiple of $Q=(-9,36)$. After a fixed normalization, the successive local vectors $q_j$ of R2005 are exactly the singular values of the $C$ derivatives, transported by one explicit isomorphism.

In particular one can compare two ordinary point indices in the same cyclic degree-$p$ field, with no arbitrary comparison of bases of the two Mordell–Weil groups. At an auxiliary $r$, write $\nu_A,\nu_C$ for the two integral indices defined in Section 5, with the value $+\infty$ allowed. The answer is
$$
 \begin{array}{ll}
 \min(\nu_A,p-1)=\min(\nu_C,p-1),
        & c_p\ne0\text{ and the row }a_r|_{\langle P_1,P_2\rangle}\ne0,\\
 \min(\nu_A,p-1)\ge\min(\nu_C+1,p-1),
        &\text{otherwise}.
 \end{array}                                                       \tag{1}
$$
Here $P_1,P_2,a_r,c_p$ are precisely those of R2002. Thus finding even one auxiliary with equal indices below the cap implies $\Sha(A/\mathbf Q)[p]=0$. We do not prove this equality for infinitely many $p$.

## 1. The rank-zero member

The conductor of $C$ is $2700$ and its sign is positive by the calculation of R1996. To spell out the sign, its local root numbers at two and five equal those of $A$, and at three the valuation of $25$ is zero and its residue modulo nine is seven, giving the same sign $-1$ as for $A$.

The central value is positive. In fact with $h=2\pi/\sqrt{2700}$ the Fricke splitting of the Mellin integral gives
$$
                   L(C,1)=2\sum_{n\ge1}a_n e^{-hn}/n ,
                          \qquad 0.12<h<0.122.
$$
The first term before doubling exceeds $0.878$. The additive local factors and CM leave only $7,13,19$ in $2\le n<31$. Their individual absolute values before doubling are less than $0.34,0.13,0.06$, respectively, by $|a_n|\le2\sqrt n$ at primes. The tail is less than $0.11$ by
$$
             \sum_{n\ge31}\frac{|a_n|}{n}e^{-hn}
                 \le \frac{2e^{-3.72}}{1-e^{-0.72}},
$$
since only $n\equiv1\bmod6$ occur and $|a_n|\le d(n)\sqrt n\le2n$. These coarse bounds follow directly by expanding the positive exponentials. The rank-zero theorem of Gross–Zagier and Kolyvagin, as stated in [W. Zhang, Theorem 1.4](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf), gives rank zero and finite Tate–Shafarevich group over $\mathbf Q$. Multiplication by $\lambda$ exchanges the two conjugation eigenspaces over $K$. Consequently
$$
          C(K)\otimes\mathbf Q=0,\qquad
                 \operatorname{Sel}_p(C/K)=0                     \tag{2}
$$
for all sufficiently large $p$.

## 2. The second source with a nontorsion initial point

Use the fixed cusp-killed map $Y:X_0(24300)\to A$. Over $K(u)\subset H_{90}$ use the isomorphisms
$$
                       t_i(x,y)=(u^{2i}x,3^i y),\qquad i=1,-1 ,
$$
from $A$ to $B,C$, respectively. The two cubic characters of the old orbit are the same conjugate characters as in R1996. The corresponding Rankin product for $A$ is exactly $L(B,s)L(C,s)$, by the two eigenspaces of complex multiplication and these conjugate cubic twists. Its central derivative is nonzero by Section 1 and R2002.

We detail the actual old test needed for that derivative. The local torus characters on the finite split quaternion algebra have nonzero functional at every finite place. Indeed the product of local signs of $B,C$ is positive away from three, the quadratic extension is unramified or split there, and the archimedean split functional is absent. The global negative sign gives existence also at three by the Saito–Tunnell criterion, as in Section 1 of R1996. At two and five one can take a length-two path through the unramified maximal vertex by the permutation and newness argument of Section 2 there. At three the newvector path now has length five. The only possible path depths for a nonzero cubic period are
$$
                              (2,1,0,0,1,2).
$$
In fact endpoints of depth at most two at distance five must be on opposite sides of the central ramified edge, each at depth two. With maximum depth $d>2$, the deeper endpoint is unique, since equal depths on one side have even distance and on opposite sides have distance $2d+1$. The depth-$(d-1)$ units preserve the shorter path and act transitively on the three extensions at that endpoint. They are in the kernel of the character, so endpoint newness kills this period. Some path has nonzero period because the translates of the local newvector span. Fix one such path. This proves that the actual marked order is $\mathcal O_{90}$. The same choice works for the conjugate character by the real structure of the local new line, or by conjugating the resulting period.

At the other finite places take the maximal lattice with its ordinary spherical newvector. The unramified normalized local integrals are nonzero. At inert places the unit torus fixes the vector. At split places the usual unramified torus integral with normalized measure is the unramified factor of the Rankin product divided by the nonvanishing normalizing factors. One can also see its nonvanishing directly. For a normalized spherical matrix coefficient $\phi_k$ on the vertices at distance $k$ in the $(l+1)$-regular tree, write $a=a_l(A)$. Then $\phi_0=1,\ \phi_1=a/(l+1)$ and $l\phi_{k+1}=a\phi_k-\phi_{k-1}$. For a unitary unramified split character of ratio parameter $z$ the integral up to a nonzero measure is
$$
        \sum_{k\in\mathbf Z}\phi_{|k|} z^k
        = \frac{1-\frac{a z}{l(l+1)}}{1-\frac{a z}{l}+\frac{z^2}{l}}
          +\frac{1-\frac{a z^{-1}}{l(l+1)}}{1-\frac{a z^{-1}}{l}+\frac{z^{-2}}{l}}-1 .
$$
The recurrence gives absolute convergence by $|a|\le2\sqrt l$. The numerator over the common denominator is
$(1-l^{-2})(1-a^2/(l+1)^2)>0$, and the denominator is nonzero.

Apply Yuan–Zhang–Zhang, *The Gross–Zagier formula on Shimura curves*, Theorem 1.2, in the form of [W. Zhang, Sections 3.6–3.8, Theorem 3.2 and (3.8)](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf). Use the chosen finite translates and the dual test under the polarization. The compact local torus integrals are nonzero because they are the pairings of the nonzero character projections with their duals. The Hodge normalization is unaffected in the rational point space by our cusp normalization. The finite stabilizer in CM reciprocity is exactly the unit group of the indicated marked order. Thus the ordinary cubic character period of $Y$ over the whole old class group is nontorsion in the sense of its nonzero image after tensoring with the character field.

We must still separate the two CM point projections. For a marked point $y_1$ in this packet put
$$
                    \Pi_i=\sum_{\rho\in\operatorname{Gal}(H_{90}/K)}
                                   \rho\bigl(t_iY(y_1)\bigr)
                    \quad(i=1,-1).
$$
These are points on $B(K)$ and $C(K)$. If both were torsion, transporting back by $t_i^{-1}$ and adding would kill the sum of the two conjugate cubic character operators on $Y(y_1)$ modulo torsion. Indeed the two conjugate roots of unity acting by CM have rational sum. Over the ordinary character field this sum operator is the order of the class group times the sum of the two disjoint character projectors. Both ordinary character periods would then vanish, contrary to the height formula. By (2) only the $B$ value can be nontorsion. Hence it is $v Q$ for a fixed $v\in K^\times$ in $B(K)\otimes\mathbf Q$, by R2002.

Multiply the $B$ map by $v^{-1}$ and the $C$ map by $\bar v^{-1}$. These are fixed rational CM endomorphisms, used away from their denominators and norms. They preserve the two local comparisons because Frobenius at each inert auxiliary conjugates CM. The normalized $B$ initial point is now $Q$ in every required point quotient, after also excluding the primes of the fixed torsion.


## 3. The new pure classes and their local transport

Use the normalized maps of Section 2 with exactly the old torus sum of (10) of R1996. Denote the resulting points by $W'_{B,n},W'_{C,n}$, and the original ones by $W_{A,n},W_{B,n}$. The sixfold comparison to a full old class trace is unchanged. Indeed the marked order and all its unit stabilizers have just been checked. Normalize the Kummer classes by $1/6$, exactly as in R2005. On the new $C$ family use
$$
           x_r^{[k]}=\text{descent of }
                   \tfrac16 D_r^{(k)} W'_{C,r},\qquad x_r=x_r^{[1]}.
$$
The first class always exists. At higher indices we use this notation when all the preceding classes have vanished, so that (2) of R2003 proves invariance.

We give the details that transfer the descent to this source. The auxiliary Hecke eigenvalues of $A$ are zero, since the primes are inert in $K$. Thus every auxiliary norm on these points vanishes. Each new line gives the same ring class extension as before. For $C[p]$ the absence of ring class torsion follows as in R1996. At the norm-seven prime, the eigenvalues on $C$ are the two distinct conjugates $\pi,\bar\pi$ from Section 6 there. Their ideals are distinct, and the two eigenvalues stay distinct after excluding fixed primes. Complex conjugation interchanges their lines. This gives absolute irreducibility over $\mathbf Q$, and nonisomorphism to $B[p]$ even after reduction outside fixed exceptions by the distinct pairs there. Full ring class torsion is excluded by the Weil pairing and the generalized dihedral abelianization. The local finite conditions away from the support follow by the same unramified point norm at good places, with the fixed large-prime local vanishing for $B,C$ at the bad places. The simultaneous rational Chebotarev proof of R1996 applies to a rational class on $C$ and one on $B$, since these residual modules are absolutely irreducible and distinct. We keep the choice of place with $\bar u\in\mathbf F_r$ throughout.

On reduction at an inert auxiliary $r$, let
$$
      J_r=\tau_{\bar u^{-2}} F_r:B[p]\longrightarrow C[p],
       \qquad K_r'=\tau_{\bar u^{2}} F_r:C[p]\longrightarrow B[p],
       \qquad \tau_d(x,y)=(d^2x,d^3y).
$$
Here both directions use the appropriate reduced curve for $F_r$. For an old automorphism $\rho$ the ratio $(\rho u)^i/((\rho u)^{-i})^r$ on the reduced points equals $\bar u^{2i}$, since $r\equiv-1\bmod3$. This gives the displayed maps by the same term-by-term reduction as in (13) of R1996. The fixed normalizing scalars in Section 2 cancel because the transport is $R$-antilinear. The maps are inverses on $p$-torsion since their composite is $[-r]$. They reverse the Weil pairing, since $\tau_d$ preserves it and $r\equiv-1\bmod p$.

Use $b_s=\operatorname{loc}_{s,f}Q$ as before. In particular
$$
                              \partial_s x_s=J_s b_s.             \tag{3}
$$
The class $x_s$ is finite outside $s$. By (2) it is uniquely specified with those conditions by (3). The same uniqueness holds for any higher class at its own sole auxiliary once it descends.

## 4. The local coefficients of the companion are precisely the exchanged singular values

Keep $m=p^{v_p(r+1)}$. We prove that if $q_0,\ldots,q_{j-1}=0$, $0\le j\le m-2$, then the class of index $j+1$ exists and
$$
                       \boxed{\ \partial_r x_r^{[j+1]}=J_r q_j\ }. \tag{4}
$$
At $j=0$ this is (3). Suppose $j\ge1$ and use induction. By (2) and (4) all the lower classes at $r$ vanish, so the required descent holds. Write $z=x_r^{[j+1]}$ and $w=\partial_r z$.

Use the finite lift of $Q$ to level $j$ of R2005, and the genuine Kummer polynomial (8) there with $W'_{B,rs}$ as point. The normalization by $1/6$ and all the binomial identities are unchanged. At $s$ the singular top coefficient is $K_s'\operatorname{loc}_{s,f}z$. The residual singular value at $r$ is $K_r'\operatorname{loc}_{r,f} x_s$. Pairing with the starred lift of $[v]Q$ therefore gives exactly as in (11) of R2005
$$
        \langle K_s' z_s,v b_s\rangle_{B,s}
          +(-1)^j\langle K_r' x_s(r),v q_j\rangle_{B,r}=0,
                                      \qquad v\in R,              \tag{5}
$$
where $z_s,x_s(r)$ denote the finite values at the other prime. This step uses no rank or rational-basis assumption on $C$.

In the local coordinates of R2002 the scalar multiplying the Weil pairing depends only on the local arithmetic Frobenius and inertia generator, so is the same for both curves. The inverse and anti-isometry properties of the two transports, and alternation of the coordinate pairing, give
$$
                    \langle K_l' a,v b\rangle_{B,l}
                          =\langle\bar v J_l b,a\rangle_{C,l}.
$$
Compare (5) to global reciprocity for the two ordinary $C[p]$-classes $[\bar v]x_s,z$. Their contributions at $s$ agree by (3). At $r$ reciprocity uses
$\langle w,\bar v x_s(r)\rangle_{C,r}=\langle v w,x_s(r)\rangle_{C,r}$.
Thus
$$
         \big\langle (-1)^j\bar v J_r q_j-vw,\ x_s(r)
                                        \big\rangle_{C,r}=0.     \tag{6}
$$

There is a fresh $s$ with $x_s(r)$ a nonzero negative Frobenius vector. To see this, take a nonzero positive vector $z_0\in C[p]$ at $r$. By (2) and Poitou–Tate there is a unique class on $C$ finite away from $r$ with singular value $z_0$. In fact the ordinary dual Selmer space is zero, so every singular value can be prescribed at the sole relaxed prime. This class is anti-invariant, since on the singular coordinate conjugation is $-F_r$. Call it $y$. Multiplication by $\lambda$ gives a nonzero rational coordinate. Choose $s$ detecting this coordinate and $Q$ simultaneously by the Chebotarev argument of Section 3. Then $y_s$ is nonzero negative and $J_s b_s$ is nonzero positive. Their coordinate pairing is nonzero. Reciprocity on $y,x_s$ forces $x_s(r)\ne0$. The class $x_s$ is itself anti-invariant by (3) and uniqueness, so $x_s(r)$ is negative.

Use that $s$ in (6). With $v=1$ we obtain
$w^+=(-1)^j(J_r q_j)^+$. With $v=\lambda$ the relation becomes
$w^-=-(-1)^j(J_r q_j)^-$, since multiplication by $\lambda$ exchanges the two lines. By (6) of R2005, $q_j$ has eigenvalue $(-1)^j$, and $J_r$ preserves this eigenvalue. Together these identities give (4). This calculation uses both rational components of the pairing.

## 5. Two integral point indices in the same degree-$p$ field

Let $L_r/K$ be the degree-$p$ subextension of $H_{90r}/K$ cut out by $\chi\bmod p$ of R2005. Let $\sigma$ be the image of $\sigma_r$. With $D=A$ or $C$, use the corresponding one-line point $W_D=W_{A,r}$ or $W'_{C,r}$. Define
$$
       U_D=\sum_{b=0}^{(r+1)/p-1}\sigma_r^{p b}W_D .
$$
It is fixed by the old torus and by the $p$-th power subgroup of the auxiliary cyclic group. These generate the kernel of the indicated degree-$p$ quotient, since the old torus projects onto the old group with overlap prime to $p$. Thus $U_D$ is a point in $D(L_r)\otimes\mathbf Z_p$, where the fixed rational normalizations are allowed. It has norm zero to $K$ by the exact auxiliary norm.

Set
$$
    \mathscr L_D=
        \ker\left(N:D(L_r)\otimes\mathbf Z_p
                            \longrightarrow D(K)\otimes\mathbf Z_p\right).
$$
This is a finite free module over $\mathbf Z_p[\zeta_p]$ via $\sigma\mapsto\zeta_p$. Indeed the norm polynomial kills it, and it has no $\mathbf Z_p$-torsion by absence of $p$-torsion in the ring class field. A torsion element over this discrete valuation ring would also have $p$-power torsion. Put
$$
        \nu_D=\sup\{k\ge0:\ U_D\in(\sigma-1)^k\mathscr L_D\}.
$$
The index is $+\infty$ for the zero point. Changing any starting line or generator preserves it, since the change is by a group element or replaces the uniformizer by an associate.

For $1\le k\le p-1$, the point $D_r^{(k)} W_D$ is congruent modulo $p$ to
$$
       \sum_{a=0}^{p-1}\binom ak\sigma^a U_D
           =(-1)^k\sigma^k(\sigma-1)^{p-1-k}U_D\quad\bmod p.      \tag{7}
$$
The first equality of point classes follows by reducing the integer exponent modulo $p$ in the binomial coefficient. The second follows by taking the coefficient of $t^k$ in the characteristic-$p$ polynomial identity
$$
            \sum_{a=0}^{p-1}(\sigma(1+t))^a
                     =\bigl((\sigma-1)+\sigma t\bigr)^{p-1}.
$$
A point of $D(L_r)$ divisible by $p$ over $H_{90r}$ is already divisible over $L_r$, by uniqueness of the division point. The norm kernel is $p$-saturated because the range of its defining map has no $p$-torsion. These statements pass to the displayed completions, or equivalently one can reduce the finitely generated groups modulo $p$. Since $p$ has uniformizer valuation $p-1$, (7) is zero exactly for
$$
                                      k\le \nu_D .               \tag{8}
$$

If $\nu_C<p-1$, (8), (4) and (2) imply that $q_0,\dots,q_{\nu_C-1}$ vanish and $q_{\nu_C}\ne0$. R2005 (2) now shows the same lower vanishings on $A$, and identifies the next derivative as nonzero exactly when $c_p\ne0$ and the rational row of $A$ on $P_1,P_2$ is nonzero. If $\nu_C\ge p-1$, apply the same argument through $q_{p-2}$ to get $\nu_A\ge p-1$. This proves (1).

In particular choose a prime $r$ detecting $Q$ and $P_1$ simultaneously. Then $\nu_C=0$ by (3). This gives a known unit in the rank-zero member's cyclic lattice. To conclude the desired vanishing for $A$ one still needs equality of the two indices below the cap somewhere, or an independent proof that $c_p\ne0$. The fixed nonzero initial period on $B$ does not provide that last step.
