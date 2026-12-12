# R2658 — Exact orders and highest elementary divisors of the three-primary groups in a rank-stable cubic tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-orders-and-highest-elementary-divisors-of-the-three-primary-groups-in-a-rank-stable-cubic-tower.md)。以下保留全部证明正文。

# Exact orders and highest elementary divisors of the three-primary groups in a rank-stable cubic tower

Let $E=C_n$ and $A_n$ be one fixed pair as in [R2654](R2654-two-exact-three-primary-groups-over-real-cubic-fields-of-unbounded-discriminant-and-unchanged-rank-two.md). Thus $\mathrm{rank}\,E(\mathbf Q)=2$ and both rational $3$-primary Tate–Shafarevich groups vanish. Write $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$. At the fixed tower level $t\ge1$ write $M=3^t$, $J$ for the number of primes in the pairwise coprime aggregates $Q_1,\ldots,Q_t$, $L=\mathbf Q(\sqrt[3]{Q_1},\ldots,\sqrt[3]{Q_t})$ using real radicals, and $D=LK$. The full groups below are finite. Their orders are
$$
\begin{aligned}
 v_3|\Sha(E/L)[3^\infty]|&=2\cdot3^{t-1}J-2t,\\
 v_3|\Sha(E/D)[3^\infty]|&=4\cdot3^{t-1}J-4t.                      \tag{1}
\end{aligned}
$$
The second order is the square of the first. In particular the isogeny partner over $L$ has the same $3$-primary order as $E/L$, by quadratic descent from $D/L$. Its exponent divides $3^t$, as follows from the source groups below.

The exponent of each group divides $3^{t+1}$. On the marking spaces of R2654 the number of cyclic factors of order **exactly** $3^{t+1}$ is identical over $L$ and $D$. Use $h=(h_1,\ldots,h_t)\in\mathbf F_3^t$, and write $a_h\in\mathbf F_3^\times$ for the Cassels–Tate pairing of the ordered two marks on the rational twist $C_{n\prod Q_i^{h_i}}$, identified with its numerator over $3$. For a nonempty subset $I$ of $\{1,\ldots,t\}$ set $h_I=\prod_{i\in I}h_i$. The number is
$$
       2\,\operatorname{rank}_{\mathbf F_3}
           \left( \sum_{h\ne0}a_h^{-1}h_I h_B \right)_{I,B\ne\varnothing}.       \tag{2}
$$
For $t\ge2$ it is always at least two, whatever the nonzero pairings. The minimum two is attained at every level by constant choices, and the maximum $2(2^t-1)$ is attained at every level by a second single consistent choice. For each fixed level there are also choices attaining $2^{k+1}$ for $0\le k<t$. Thus the highest exponent genuinely grows even though the Galois groups over $K$ have exponent three and no points are gained.

The formulas have a consequence for the study prime itself. Choose the fixed $E$ and the set of $p$ in [R2650](R2650-an-exact-rank-two-fermat-cubic-has-five-vanishing-sextic-translates-at-the-study-prime.md). After discarding finitely many $p$, on that positive-upper-density set
$$
 \begin{aligned}
 \Sha(E/\mathbf Q(\sqrt[3]p))[3^\infty]
   &=\Sha(E/\mathbf Q(\sqrt[6]p))[3^\infty]=0,\\
 \Sha(E/K(\sqrt[3]p))[3^\infty]
   &=\Sha(E/K(\sqrt[6]p))[3^\infty]=0.                 \tag{3}
 \end{aligned}
$$
In particular both pure cubic twists, whose rational $3$-primary groups are $(\mathbf Z/3)^2$, have all of these classes principalized by the same real cubic field when identified with $E$. All five nonidentity study-primary Selmer groups over $K$ continue to vanish. Formula (3) concerns the auxiliary prime $3$ in the field varying with $p$; the unshifted ordinary $p$-primary group of $E/\mathbf Q$ remains unresolved.

## The integral isogeny over two base fields

The curve $C_m$ has model $y^2=x^3-432m^2$ and $A_m:y^2=x^3+16m^2$ is its rational $-3$ twist and $3$-isogeny partner. Write $\phi:C_m\to A_m$ for the isogeny with kernel $\mu_3$. At level $t$ the source twists have parameters $m_h=n\prod Q_i^{h_i}$, taken up to cubes. The isomorphism from each $C_{m_h}$ to $E$ over $L$ defined by the real cube roots gives a rational isogeny
$$
     \Phi:\prod_{h\in\mathbf F_3^t} C_{m_h}\longrightarrow
                           \operatorname{Res}_{L/\mathbf Q} E .
$$
Indeed, over the normal closure its matrix, in the induced geometric identifications, is the character matrix $(\omega^{g\cdot h})_{g,h\in\mathbf F_3^t}$, up to replacing all characters by their inverses. The natural principal polarization on the restriction is the product at the geometric embeddings, so the dual is the conjugate transpose. The composites are multiplication by $M$. Base changing to $K$ gives the analogous isogeny for $D/K$.

Over $\mathbf Q$ each nonidentity source twist has whole $3$-primary group of order nine and its isogeny partner has zero $3$-primary group. These remain the source orders over $K$ by the plus/minus decomposition, since $[K:\mathbf Q]=2$. The identity source has trivial $3$-primary part over either base. All target primary groups are finite by isogeny. In any of the following computations write $z(\Phi)$ for the quotient of cokernel order by kernel order on the indicated points, and read its $3$-part only. The isogeny formula for the two primary orders is
$$
     \frac{|\Sha(\mathrm{source})[3^\infty]|}{|\Sha(\mathrm{target})[3^\infty]|}
       =\frac{z(\Phi^t(\mathrm{base}))}{z(\Phi(\mathrm{base}))}
                             \prod_v z(\Phi(\mathrm{base}_v)).                \tag{4}
$$
This follows from the two isogeny Selmer size formulas and perfectness of the Cassels–Tate primary pairings, as in (8) of R2654. There is no finiteness assumption at another prime.

Over $\mathbf Q$, the source free rank is two, the only contributing factor is $E$, and $E(L)=E(\mathbf Q)$. No source has rational $3$-torsion. Hence $z(\Phi(\mathbf Q))=1$ on the $3$-part. Its dual ratio is $M^2$, from the composite $[M]$.

We record separately the rational point ratios **over $K$**, where the source has additional torsion. For all the source parameters the rational noncube $m_h$ stays a noncube in $K$. The model has $C_{m_h}(K)[3^\infty]$ of order three. To check this, the kernel of $1-\omega$ over $K$ has order three. The rational partner has a kernel point with nonzero Kummer class $m_h$, which stays nonzero over $K$ and hence excludes its divisibility by $1-\omega$. Using the geometric identification $C_{m_h}\simeq A_{m_h}$ over $K$ proves the assertion on the full primary torsion: any point of larger $(1-\omega)$-power order would give divisibility of the nonzero kernel generator. The target $E(D)=E(K)$ has the same $3$-primary torsion of order three. Consequently the product source has $3$-primary torsion order $3^M$, the target order $3$, and the map from the identity factor is the identity on the point group. Thus $z(\Phi(K))=3^{1-M}$ on the $3$-part. The composite $[M]$ on the source has global ratio $M^4$, since its free rank is four, regardless of torsion. It follows that the global quotient of point ratios in (4) is
$$
                         M^4\,3^{2(M-1)}\quad\text{over }K.                    \tag{5}
$$
This torsion factor is essential for comparing the two base fields.

## Local Fourier factors and the order formula

At every original place of bad reduction, as well as above $3$ and at infinity, every $Q_i$ is a local cube in $\mathbf Q_v$. At a rational place $k=\mathbf Q_v$ put $k'=k\otimes K$. The target points at this place are
$$
    E(k)\times E(k')^{s},\qquad s=(M-1)/2.
$$
This follows by collecting the geometric evaluations into $\{0\}$ and the pairs $\{g,-g\}$. The source is $E(k)^M$ after local identifications. In the pair belonging to $g,-g$, take the half-sum and half-difference of the rows $(\omega^{g\cdot h})_h,(\omega^{-g\cdot h})_h$. Division by two changes no $3$-part of a kernel/cokernel ratio. The plus row has entries $1$ or $-1/2$. From the minus row factor one map $\omega-\omega^2$ to the minus curve, identified up to an isomorphism and a unit with $\phi:E\to A_n$; the remaining entries are $0,\pm1/2$. These steps can equivalently be performed by isogenies of $2$-power degree, including when $k'$ is split.

After extracting $s$ isogenies $\phi$, the remaining square matrix has entries in $\mathbf Z[1/2]$, independent of $v$, and its determinant is nonzero. Its $3$-part is $3^{b}$, where $2b+s=tM$. Indeed the Fourier determinant has valuation $tM$ at $1-\omega$ by the conjugate transpose identity, half-sums and differences have determinant units there, and $\omega-\omega^2$ has valuation one. Smith diagonalization, or row/column equivalence at $3$, gives the local contribution
$$
                          z_v([3])^b z_v(\phi)^s
$$
on the $3$-part. Over all the original places the $[3]$ factors have product one, and the $\phi$ factors have product $3^4$, from the four fixed inert divisors of $n$ as in R2650. These formulas continue to hold for a good finite place with all $Q_i$ local cubes, since there the ratios are one.

At a fresh rational prime $\ell$ dividing $Q_i$, $E$ has good reduction. The component number of its Weil restriction is one, since the original curve has good reduction after base change and the component number of the restriction is the product of the extension-local component numbers (reduction through a ramified residue algebra has connected kernel). Precisely $2\cdot3^{t-1}$ source twists have $h_i\ne0$. They have type IV or IV* with component order three, since $\ell>3$ splits in $K$ and the leading square class is $-3$. The other source curves have good reduction there. The differential of $\Phi$ at $\ell$ is a unit since it divides $[M]$, so the local factor is $3^{-2\cdot3^{t-1}}$. Outside the specified places the restrictions are unramified and all curves have good reduction, giving ratio one. Substitution in (4), whose numerator order is $3^{2(M-1)}$, yields the first formula of (1), since $4s=2(M-1)$.

Over $K$ the original local decomposition is already completely split. The Fourier matrix over $\mathbf Z[\omega]$ has determinant of valuation $tM$ at $\lambda=1-\omega$. Its local $3$-part is $z_v([\lambda])^{tM}$, by Smith diagonalization over the Eisenstein integers localized at $\lambda$. The product of these local factors over $K$ equals one. Indeed the global isogeny formula for the self-isogeny $[\lambda]$ has equal source and target, and its dual is a unit multiple so the global point ratios are equal. Away from $3$ and the original bad places the local $z_v([\lambda])=1$. Each fresh rational prime gives two places of $K$ and hence the total new contribution $3^{-4\cdot3^{t-1}J}$. Using (5) in (4) gives the second formula of (1). In particular omitting the order-three torsion in any nonidentity source over $K$ would give the wrong comparison.

## The matrix of multiplication by the degree

Return to the real field $L$. Let $S=\Sha(E/L)[3^\infty]$ and let $r_h:\mathbf F_3^2\to S$ be restriction followed by the real twist isomorphism, in the ordered two marks for each $h\ne0$. The source carries the alternating form $a_h J_0$, with $J_0$ the standard alternating $2$-by-$2$ matrix. Its adjoint $c_h$ is the corresponding component of $\Phi^t$. As in R2654,
$$
                  3^t\operatorname{id}_S=\sum_{h\ne0} r_hc_h.                 \tag{6}
$$
The zero character gives no term since its rational $3$-primary group is zero. Thus the image is killed by three, giving the claimed exponent bound.

We make the valuations of the successive marks explicit. At stage $i$ choose the nonredundant marker-prime coordinates to be a copy of a basis of $W_{i-1}$; this is possible by the construction in R2654. Its isomorphism $L_i$ labels this new copy of the space. The recursion $x\mapsto x+h_i L_i(x)$ identifies
$$
 W_t=W_0\otimes\bigotimes_{i=1}^t\mathbf F_3^2,\qquad
  u_h=u\otimes v(h),\qquad v_h=v\otimes v(h),\qquad
  v(h)=\bigotimes_i(1,h_i)=(h_I)_{I\subseteq\{1,\ldots,t\}} .
$$
In particular the dimension and the expression are unaffected by redundant primes. More generally this is an identification in chosen bases for any of the isomorphisms $L_i$. The constant coordinate corresponds to the two rational points $u,v$ and vanishes in $S$. The remaining $2(2^t-1)$ new coordinates are independent in the rationally represented subgroup of $\Sha(E/L)[\phi]$ by (2) of R2654. Denote its subspace on just these coordinates by $N$. Thus the two columns of $r_h$ in $N$ are the copies of $\bar v(h)=(h_I)_{I\ne\varnothing}$ in the $u$- and $v$-coordinates. This calculation uses that the cubic twist isomorphism acts as the identity on the kernel $\mu_3$ in the Kummer description.

Pairing the finite $S$ with its subgroup $N$ gives a surjection $b:S\to N^*$, using the perfect Cassels–Tate pairing and extension of subgroup characters to the whole group. On (6) the $h$-term factors as $r_h(a_hJ_0)^{-1}r_h^* b$, where $r_h^*$ is the ordinary transpose from $N^*$, up to a common sign convention. Summing gives the two-block alternating matrix with off-diagonal blocks $\pm H$, where
$$
                     H=\sum_{h\ne0}a_h^{-1}\bar v(h)\bar v(h)^t .
$$
Its image has dimension $2\operatorname{rank}H$. This proves (2) over $L$. Over $D$ take the $\operatorname{Gal}(D/L)$ eigenspaces. The plus group is the restriction of $S$ by degree two. Every source $3$-primary group in the base-changed Fourier identity is itself entirely plus, by the rational $-3$ isogeny-partner computation. Thus multiplication by $M$ kills the minus component. This proves (2) over $D$ as well.

When all $a_h=1$, include the origin with arbitrary weight since $\bar v(0)=0$. The sum giving an entry factors in the coordinates. Over $\mathbf F_3$, the sums of $1$ and $h_i$ over a coordinate vanish, and the sum of $h_i^2$ is nonzero. Hence just the $(\{1,\ldots,t\},\{1,\ldots,t\})$ entry survives. To reach the maximum prescribe $a_h^{-1}=\prod_i b(h_i)$, with $b(0)=1$, $b(1)=b(-1)=-1$. In the full basis including the constant coordinate the matrix is the tensor power of
$$
       \sum_{e\in\mathbf F_3} b(e)(1,e)^t(1,e)
                          =\operatorname{diag}(-1,1).
$$
Removing the constant gives an invertible diagonal matrix of size $2^t-1$. These signs persist at lower levels by $b(0)=1$, so either prescription gives one entire tower. For intermediate counts use this $b$ in $k$ coordinates and constant weight $1$ in the other $t-k\ge1$. Each constant-weight coordinate contributes $\operatorname{diag}(0,-1)$, so the rank after removing the constant is $2^k$.

Finally assume $t\ge2$. All reduced monomials on $\mathbf F_3^t$ with coordinate exponents at most two and total degree at least two occur as $h_I h_B$, $I,B$ both nonempty: assign the two copies of each doubled variable to the two sets and distribute the remaining variables, using one each if there are no doubled variables. Reduced monomials are a basis for all functions. A functional vanishing on all these monomials is a linear combination of evaluation at $0$ and the coefficient functionals for $h_i$; the latter are $(f(e_i)-f(-e_i))/2$. Such a functional is supported on $0,\pm e_i$. The functional given by weights $a_h^{-1}$ is nonzero off the union of these axes, since all nonzero $h$ have nonzero weight. It cannot annihilate all these monomials. Thus $H$ always has positive rank; the two computed extremes are sharp.

## One ramified study prime over the real and CM sextic fields

For $Q=p$ the two rational source twists over $\mathbf Q$ have $3$-primary orders nine and their rational isogeny partners have trivial $3$-primary groups. These are the pure twists of R2650, obtained without new marker primes. Over $\mathbf Q(\sqrt p)$ the same assertions hold, since the three additional quadratic twists have both rational isogeny Selmer groups zero. The rank of the identity source is two over either real base. All $p$ are $1\bmod36$ and local cubes at the original bad support.

Over $K(\sqrt[6]p)$ all the nonidentity twists have rank zero, so the original point rank is unchanged. For all sufficiently large $p$ the original point group of $E$ is unchanged there over $K$. Indeed the extension degree over $\mathbf Q$ is twelve, so torsion orders are uniformly bounded. All sufficiently large $p$ are unramified in the corresponding fixed torsion division field, whereas every nontrivial subextension of $K(\sqrt[6]p)/K$ ramifies at $p$. There is then no new torsion. The Galois differences of any upstairs point lie in the fixed torsion group by rank equality. Its sixfold multiple is downstairs and the Galois closure of its sixth-division field is unramified at $p$ by good reduction and $p>3$. Thus the point is downstairs. Its conjugation invariants over the real cubic and real sextic are consequently just $E(\mathbf Q)$. The same argument applies to the partner. For the $3$-primary point ratios alone, no other torsion would affect the computation.

Apply (4) over the real base $F=\mathbf Q$ or $\mathbf Q(\sqrt p)$, with the degree-three extension $F(\sqrt[3]p)/F$. The identity and nonidentity source groups have orders $1,9,9$, respectively. The point ratio quotient is $3^2$, because there is no rational $3$-torsion on any source even over $F$: the possible new quadratic-character component is in a twist with ramified nontrivial quadratic kernel and dual at $p$, hence has no global $3$-torsion. This also follows from the rational $3$-division polynomial of a Mordell curve, or the rational isogeny-kernel exact sequence after twisting. The old $\phi$ factors over $F$ still have product $3^4$. Indeed $\dim_{\mathbf F_3}\operatorname{Sel}_\phi(C_n/F)=3$, the opposite is zero, and the global kernel ratio is $1/3$: over the real quadratic field use the degree-two decomposition and vanishing of both mixed isogeny Selmer groups. The product of the local $[3]$ factors over a totally real $F$ is one, by the $3$-adic differential and the real connected groups. At the unique place over $p$ the two source component orders are again both three. When $F=\mathbf Q(\sqrt p)$, $v(p)=2$ simply interchanges the types IV and IV* after making the models minimal. The $-3$ unit is a square there. Everywhere else the earlier calculation applies, since any new quadratic ramification in $F/\mathbf Q$ occurs only at $p$. Equation (4) thus gives target order $3^{4-(2+4-2)}=1$ in both real fields.

Over the CM base $K$ or $K(\sqrt p)$ all three source curves have $3$-primary point torsion of order three. For the latter base this follows from the same noncube criterion: for all large $p$ the old valuation of $n$ at a fixed divisor remains prime to three, so each parameter stays a noncube even in this extension. The target point torsion has order three and rank four. The source $\Sha[3^\infty]$ orders are again $1,9,9$, by the rational and quadratic-twist computations and the rational isogeny partners. The global point ratio quotient is $3^4\cdot 3^4$ by (5) with $M=3$. The old local product of $[\lambda]$ ratios is one by its self-isogeny identity; $p$ splits in $K$, hence yields two primes in either CM base, each contributing $3^{-2}$. The two fresh contributions give $3^{-4}$. Thus (4) gives target $3$-primary order $3^{4-(8-4)}=1$, as claimed in (3).

For the explicit principalization, the pure twists have bases $u,v$ which are unchanged from the original $E$ in this single-prime step. Their restrictions after the real twist isomorphisms are rational Kummer classes of points on the original partner. They map to zero in $\Sha$. The corresponding isogeny partners also have zero $3$-primary group in the four fields in (3), by quadratic decomposition, or by the displayed computations.
