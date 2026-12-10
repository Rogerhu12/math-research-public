# Full height from bounded multiplicity at any single actual Eisenstein angle

**Proved.** Keep the notation and orientation of [the all-angle theorem](R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md). Thus $E/\mathbf Q$ is non-CM, $J=j(E)$, $H=h(J)$, the actual exceptional prime $p$ has rotation field $M=\mathbf Q(\zeta_3)$, $n=p+1$, $A:Y^2=X^3+1$, $\theta$ is the primitive oriented projective anchor and $\Xi=\theta(\psi_A\bmod p)$. Take $z=J$, or also either of the two original Cardano sides $U,V$ when the binary sign field is $M$. For **any one** $0\ne d\bmod n$ put
$$
             \chi=\kappa_{z b^{1-d}}\Xi^{-d},\qquad
             r_\chi=\dim_{\overline{\mathbf Q}}
           (A(\overline{\mathbf Q})\otimes_{O_M}\overline{\mathbf Q})^{G_M=\chi}.
$$
For each fixed positive integer $R$, uniformly in the input, including $d$ and the support of $J$, we have for $p$ sufficiently large in terms of $R$
$$
              r_\chi\le R\quad\Longrightarrow\quad
                       h(J)\ll_R p^2\log(2p).                         \tag{1}
$$
This bounds the **whole reduced denominator at once**, even when $\log^+|J|_\infty=0$. For the five rational targets of [the regulator theorem](R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation.md), $r_\chi$ is the rational rank of the corresponding curve: over $M$ its rational eigenspace and the negative eigenspace for conjugation are interchanged up to isogeny by $\sqrt{-3}$, and tensoring over $O_M$ selects half the total dimension.

As a second consequence, take **either** $x=z$ or $x=z/b$, with $R_x=\prod_{q\ge5,\,q\ne p,\,3\nmid v_qx}q$. For every $\eta>0$, without a sign condition,
$$
            p\ll_\eta(1+R_x)^{1+\eta}
                  \qquad\text{or}\qquad H\ll p^2\log(2p).             \tag{2}
$$
Indeed the $d=1,-1$ targets are exactly the two in [the three-source theorem, §§1 and 5](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md). Its primitive central-value or central-derivative result gives $r_\chi\le1$ outside the first alternative. In contrast to its real-cusp estimate, (1) includes all the finite cusps and arbitrary bounded multiplicity.

## 1. Independent sources and small relations

Constants and polynomial exponents in the proof may depend on $R$ only. Use $N=6p$ with the odd-width $3p$ forms pulled back by forgetting level two when $z=J$. Choose a fixed true marking $P$ as in the all-angle theorem. On the standard Tate curve with parameter $t^N$, write the basis as $(\zeta_N,t)$, using multiplicative notation. Take as base charts this frame changed on the right by $g_6\in\mathrm{GL}_2(\mathbf Z/6)$ at level six, with identity at $p$. Use only the determinants at six specified by the Weil pairing of the fixed true marking relative to the Tate frame; the pairing has values in $M$, and we use compatible embeddings of $M$ at all places. Equivalently choose the actual basis at six with this standard pairing and allow the special-linear changes there. We do the construction separately at each of these boundedly many base charts. In each case the linear independence below is required on just its own complex component.

Let $s=2(1+R(R+1)/2)$. Choose $s$ positive integers $a_i=1\bmod3$, $a_i=d\bmod2$ in an arithmetic progression of step six and size $O_R(1)$, omitting any $2a_i=d\bmod n$. This is possible with two disjoint blocks for sufficiently large $p$. For each take the physical projection of a deck translate of the holomorphic seed for $\psi_A\Xi^{a_i}$, with actual low character giving $\kappa_z$ and torus character $\theta^{a_i-d}$. The arithmetic Hom character is $\Xi^{-a_i}$ and the evaluation character on our marked point modulo cuspidal torsion is $\chi$ by (2) of the all-angle theorem. The $p$-weight occurs since $a_i-d\ne\pm a_i\bmod n$. By the component argument in §1 of the three-source theorem, translates can be chosen to give nonzero differentials $\omega_i$ on our base component. That argument uses only $a_i=1\bmod3$ for the low types; the parity condition kills the residual quadratic discrepancy. The special-linear $p$-types are irreducible and distinct since $a_i$ are distinct positive bounded integers and no two agree up to sign and a shift by $n/2$. Thus these differentials are independent. Use no additive projector at $p$.

Put $F=M(\mu_n)$, $D=[F:M]$, $F'=F(\mu_N)$, and $B=2p(1+H)$. Call an algebraic number controlled if every conjugate has absolute value $\le B^C$ and a positive rational integer $\le B^C$ clears its denominators. For fixed-length sums and products this property persists. We do not use inversion with this property.

Write $m_i$ for the exterior Hom of differential $\omega_i$, and $G_j$ for one nonzero normalized Manin period of the unprojected source of exponent $j$, for $j=\pm a_i$. By §§1–2 of the three-source theorem, the periods $G_j$ and the normalized periods on all cycles of the $m_i$ have common denominators $\le p^C$; the $G_j$ also have all conjugates bounded by $p^C$. On exterior conjugation fixing $F$ the factors of $G_j,m_i$ are $\Xi^j,\Xi^{a_i}$ respectively. Hence $f_i=G_{-a_i}m_i$ belongs to the space of genuine homomorphisms tensored over $O_M$ with $F$. The same proof applies to these bounded exponents, all nonquadratic for large $p$; the finite slash operators and physical character projections have the same denominators and bounds. For $0\le l<D$, the maps
$$
                 b_0\operatorname{Tr}_{F/M}(\zeta_n^l f_i)
$$
are genuine geometric homomorphisms for a common integer $b_0\le p^C$. Their values at $P-c$ for a cusp $c$ on its component have canonical heights at most $B^C$ in the common field $L=M(E[N],A[N])$, by that section's integrated degree and Laurent elimination estimate. All point relations below are modulo torsion; we may use the cusp average instead of $c$ by Manin–Drinfeld.

The $F$-linear map from $F^s$ with columns $f_i(P-c)$ in $(A(L)\otimes_{O_M} M)\otimes_M F$ has rank at most $R$: after scalar extension to $\overline{\mathbf Q}$ its image belongs to the single $\chi$-space. To detect these values integrally use **all** $D$ coordinates
$$
      u\longmapsto \left(b_0\operatorname{Tr}_{F/M}(\zeta_n^l u)
                                      \right)_{0\le l<D}.
$$
This map is injective by the nondegenerate trace pairing. Thus the images of the $sD$ columns $\zeta_n^j f_i(P-c)$ under this map generate over $O_M$ a subgroup in the product of $D$ copies of $A(L)$ modulo torsion of rational rank at most $2DR$. All are integral points in the sense of this group lattice, since the trace estimates above apply verbatim with powers up to $2D$. With the square root of summed canonical heights as length they have length $\le B^C$. The nonzero lengths are at least $p^{-C}$ by the inert-prime estimate for $A(L)$ in §2 of the three-source theorem applied to a nonzero coordinate. This simultaneous trace step matters: a single trace cannot separate repeated exterior characters.

Take sums of these columns with coefficients in an integral $O_M$-basis box $[0,T]^2$. Packing bounds the number of values modulo torsion by $(T B^C)^{2DR}$. Since there are $(T+1)^{2Ds}$ inputs, taking $T=\lceil B^{C'}\rceil$ for large enough $C'$ gives a fiber larger than $(2T+1)^{2D(s-R-1)}$. Differences from one element give controlled integral vectors $b\in F^s$ with $\sum b_i f_i(P-c)=0$ after tensoring. They span dimension at least $s-R$ over $F$, since a subspace of smaller dimension admits an injective projection on at most $2D(s-R-1)$ of the rational integral basis coordinates. Select $s-R$ independent relations, and let $W\subset F^s$ of dimension $R$ be their common kernel. A basis matrix for $W$ has controlled integral entries by taking the maximal minors in Cramer's rule without dividing.

Pair $i$ with $s+1-i$ so the sums $a_i+a_{s+1-i}=a_1+a_s$ are equal. There are more than $R(R+1)/2$ distinct paired monomials. Consequently there is a nonzero polynomial
$$
       P_2(Y)=\sum_{i=1}^{s/2} c_i Y_i Y_{s+1-i}
$$
vanishing on $W$, with controlled integral coefficients in $F$. Substitute the basis matrix of $W$ and take a nonzero minor relation of the resulting bounded-size matrix. This also works with a zero column.

## 2. One series for every place in a low chart

Let $I_i(t)$ be the primitive of $\omega_i$ from the base cusp, with constant zero, and form
$$
        Q(t)=G_{a_1}G_{a_s}\,
                   P_2\big((G_{-a_i} I_i(t))_{i=1}^s\big).
$$
All the coefficient products $G_{a_1}G_{a_s}G_{-a_i}G_{-a_{s+1-i}}$ belong to $F$ by the equal sums. Thus $Q(t)\in F'[[t]]$. The polynomial in the $I_i$ is nonzero, with controlled coefficients. The primitives are algebraically independent over the constants: analytic continuation adds their period vectors, which span $\mathbf C^s$ by independence of the holomorphic differentials on a compact curve. The additive group of periods is therefore Zariski dense. This proves $Q(t)\ne0$.

Consider each prime $q\mid\operatorname{den}J$ and one embedding of the algebraic numbers at $q$. By the actual Tate comparison $q\ge2p-1$, $p\mid -v_qJ$ and in a Tate chart $v_q(t_q)=-v_qJ/N\ge1/6$, with $v_q(q)=1$. Also consider the archimedean place when $X=\log^+|J|>C p\log B$, where $|t_\infty|=\exp(-(X+O(1))/N)$. At any such place write the true frame on the Tate curve in standard coordinates by an element $g\in\mathrm{GL}_2(\mathbf Z/N)$. At $p$ factor
$$
                 g_p=\begin{pmatrix}1&u\\0&1\end{pmatrix}
                       \begin{pmatrix}k&0\\0&1\end{pmatrix}c_p ,
                     \qquad c_p\in (O_M/p)^\times
$$
in the oriented torus coordinates.
Indeed the bottom row determines a unique $c_p$ by simple transitivity of the nonsplit Cartan on nonzero covectors, and the remaining matrix is upper triangular with bottom row $(0,1)$. The unipotent factor at $p$ alone is absorbed by changing the chosen root $t_v$ by an $N$-th root of unity trivial at level six. Use the base chart with this $g_6$. We claim
$$
         Q^\sigma(t_v)=0\qquad
          (\sigma:F'\hookrightarrow\overline{\mathbf Q},\
          \sigma|_M=1,\ \sigma(\zeta_p)=\zeta_p^k),                   \tag{3}
$$
evaluated in the chosen local embedding. These embeddings account for $1/(2(p-1))$ of the absolute degree since $(p,n)=1$, $M$ contains $\mu_6$, and $F$ has conductor prime to $p$.

First work at the true frame. At a finite place all the relations defining $W$ give zero after applying the abelian logarithm, also after every exterior coefficient conjugation of the relations over $M$. As in the all-angle theorem, expand in genuine homomorphisms and integrate the corresponding differentials on the residue disk; the full level is prime to $q$, and the images measured from the chart cusp specialize to zero. The difference between this cusp and the previously used one is torsion. Thus the tuple of short primitive values with the factors $G_{-a_i}$ satisfies the stated linear relations exactly. Exterior conjugation acts on algebraic coefficients of genuine homomorphisms, not on the input point or its local logarithm.

At infinity use the connected-kernel argument of §3 of the three-source theorem for each relation. The exterior conjugates of $\sum b_i f_i$ vanish on $P-c$ modulo torsion. The quotient by the identity component of their common kernel is isogenous to a power of $A$ over $L$ by the arithmetic Hom characters. Its image of $P-c$ is torsion.
 The two inert primes of polynomial size in the cited proof give a polynomial torsion annihilator independent of the isogeny degree, so a common integral cycle represents this multiple of the path simultaneously on the conjugate relation differentials. The normalized cycle periods have common denominators at most $B^C$ and at every embedding have size at most $B^C|t_\infty|$, by the conjugate integral identities on this **same** path. The algebraic norm forces zero for the indicated threshold. Thus the short primitives satisfy the same exact relations in this case too.

To verify (3) explicitly, extend $\sigma$ to fix $M$ on the algebraic closure. On exterior conjugation the seed $m_i$ goes to its coefficient-conjugate seed with scalar $\Xi_{\theta^\sigma}(\sigma)^{a_i}$ by the common period formula. The projection coefficients and any numerical deck changes are conjugated in the coefficient sense, the matrices themselves fixed. Meanwhile $G_{-a_i}^\sigma$ is its ordinary algebraic conjugate. At the true chart the projected row for the conjugate seed has extra scalar $(\theta^\sigma)^{a_i-d}(c_p)$ relative to the chart with first generator changed by $k$ and unchanged $g_6$. On that last chart the conjugate seed expansion equals the ordinary $\sigma$-conjugate expansion at the base chart: the seed is the rational marking pullback of the theta form with its coefficient field, and ordinary conjugation of the Tate frame changes $\zeta_p$ by $k$ and fixes $\mu_6$. The unipotent change is already included in $t_v$. The two displayed extra scalars in every paired product are independent of the pair by equality of the sums $a_i+a_{s+1-i}$. The conjugated relations thus imply (3) by applying $P_2^\sigma$ and dropping the common nonzero scalar. This is why **quadratic** relations of one weight are used even when the rank is one.

## 3. A bounded window after the leading term, including resonances

Write $Q=\sum A_j t^j$, $h=\operatorname{ord}_t Q$. We prove $h\le p^C$ and, for any fixed integer $L_0\ge1$, the existence of a **single nonzero algebraic integer** $Z\in F'$ with absolute conjugates at most $B^{C(L_0)}$ such that
$$
                       Z A_h,\ldots,Z A_{h+L_0}
                  \quad\text{are algebraic integers}.                 \tag{4}
$$
We may include in $Z$ a rational factor clearing the coefficients of the quadratic polynomial and the common denominators of all pairs of coefficients of $t I_i'(t)$. Then for every index $j\ge1$ and every normalized valuation over a rational prime $q$,
$$
                    v_q(Z A_j)\ \ge\ -2\log_q(j+1).                   \tag{5}
$$
Indeed each of the two primitive coefficients contributes just its own index in the denominator.

Take an adapted basis $u_1,\ldots,u_s$ of the primitives, with distinct positive pivot orders $e_1<\cdots<e_s$. As in §4 of the three-source theorem these orders are $\le 2g+1$ on the component of genus $g=O(N^3)$, by differentiating. Cross multiplication at the bounded number of pivots gives a change matrix $T$, its determinant and adjugate with controlled entries. The Euler derivatives of positive order of these primitives, for each bounded derivative order, have common controlled denominators; the coefficients through any polynomial cutoff are controlled since the theta slash expansions have polynomial growth and the Euler derivative cancels the primitive index.

Write $\widetilde Q=(\det T)^2 Q$ as a quadratic in the $u_i$ with controlled coefficients. If $h>e_s$, the ordinary Wronskian of $1,u_1,\ldots,u_s,\widetilde Q$ is a nonzero holomorphic section of the $w$-th power of the canonical bundle, $w=(s+1)(s+2)/2$. Primitive continuation adds constants and changes the quadratic by a linear combination of the other columns, giving unipotent monodromy of determinant one. The transition exponent for ordinary derivatives is $w$. The distinct leading orders give cusp order $\sum e_i+h-w$, by the Vandermonde formula. Hence $h\le w(2g-1)$ in this case. If $h\le e_s$ the required polynomial bound is immediate.

For $j=h,\ldots,h+L_0$ take **only** the $u_i$ with $e_i<j$, say the first $m$ of them, and truncate the quadratic by setting the remaining variables to zero. The resulting $Q_j$ agrees with $\widetilde Q$ through order $j$ because the polynomial is homogeneous of degree two and all primitives have positive order. In particular we discard any primitive with pivot exactly $j$; there is at least one lower pivot since $A_h\ne0$.

Take the Wronskian with $D_t=t\,d/dt$ on $1,u_1,\ldots,u_m,Q_j$. Each coefficient through index $j+\sum_{i\le m} e_i$ is controlled. Indeed expand along the constant column, then subtract from the last column the other columns multiplied by the corresponding first partials of the quadratic. By Leibniz all remaining primitive factors have strictly positive Euler derivative orders. The determinant has bounded size and polynomially many summands per coefficient, with a common controlled denominator. On the other hand, expanding the original determinant by its last column, the coefficient at index $j+\sum_{i\le m}e_i$ equals
$$
     V_j(\det T)^2 A_j+\sum_{l=h}^{j-1} d_{jl}(\det T)^2 A_l ,
$$
where $V_j$ is the product of the leading coefficients of those $u_i$ times the Vandermonde determinant on $0,e_1,\ldots,e_m,j$. In particular it is **nonzero**. The $d_{jl}$ are controlled by positive derivatives of the earlier columns. This triangular system proves (4): multiply through by the product of its diagonal coefficients, including the determinant factors, and clear the controlled denominators in the resulting adjugate identities and multiplier. This takes only $L_0+1$ steps. In particular no lcm up to $h$ is used. Enlarging $Z$ by a controlled integer also gives (5) and preserves (4).

## 4. Summing all poles in one norm

Choose $L_0$ large enough in terms of $R$ only so that for $q\ge2p-1$ and $l>L_0$,
$$
                      2\log_q(h+l+1)\le(l-1)/6 .
$$
Indeed $h\le p^{C(R)}$ and $h+l+1\le(h+1)(l+1)$. The required bound on $h$ preceded the choice of $L_0$. For each pole assigned to this base chart, divide the identity (3) by $t_q^h$ and multiply by $Z^\sigma$. Equations (4) and (5) give, for every embedding in (3),
$$
               v_q((ZA_h)^\sigma)\ge v_q(t_q)=(-v_qJ)/N .
$$
This includes the smallest possible positive pole order. At all other embeddings the nonzero algebraic integer $ZA_h$ has nonnegative valuation. At infinity all its conjugates have size $\le B^C$. If the large archimedean cusp is assigned to this base chart, (3) gives the sharper bound $B^C|t_\infty|$ for the indicated fraction of embeddings, by polynomial growth of all primitive coefficients in the index and $h\le p^C$.

Apply the product formula to $ZA_h$ with the normalized average over the embeddings of $F'$ at each place. Sum over the bounded list of base charts. Since every actual pole is assigned once and the archimedean term below threshold is $O(p\log B)$, this gives
$$
       \frac{\log\operatorname{den}J+\log^+|J|_\infty}
                    {2(p-1)N}\ \ll_R\ \log B .
$$
Thus $H\ll_R p^2\log(2p(1+H))$, and monotonicity gives (1). The argument does not bound $r_\chi$ for all inputs and does not contradict an integral point of height comparable to $p^2$.

## 5. Depth consequence without integrality

Under the hypothesis of (1) the original $p$ has attained nonsplit-normalizer depth exactly one. For any additional attained prime power $Q$ of another prime greater than $37$ with the same actual rotation field,
$$
 Q\ll_R p^{1/2}(\log(2p))^{3/4}.
$$
If $p^2$ divides every pole order, this improves to $Q\ll_R(\log(2p))^{3/4}$, and for integral $J$ to $Q\ll_R\sqrt{\log(2p)}$.

Indeed, in [the enhanced threefold inequality (1)](R2119-a-threefold-period-for-the-enhanced-character-of-the-original-cartan-graph.md) take at most these two primes; $M$ has class number one and the discrepancy cost is bounded. An attained $p^2$ alone forces $1+H\gg p^{8/3}$ even at minimal pole depths, contradicting (1). At input level $pQ$ the enhanced product is at least $pQ$, at least $p^2 Q$ in the second case, and exactly $p^2 Q^2$ for integral $J$. Thus the respective lower bounds for $1+H$ are $(pQ)^{4/3}$, $p^2 Q^{4/3}$ and $(pQ)^2$ up to absolute constants. This proves the estimates. In particular (2) gives the same depth conclusions outside its conductor alternative.
