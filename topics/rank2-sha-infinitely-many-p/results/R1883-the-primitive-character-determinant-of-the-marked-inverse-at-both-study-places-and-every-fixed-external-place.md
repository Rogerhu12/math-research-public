# R1883 — The primitive character determinant of the marked inverse at both study places and every fixed external place

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-primitive-character-determinant-of-the-marked-inverse-at-both-study-places-and-every-fixed-external-place.md)。以下保留全部证明正文。

# The primitive character determinant of the marked inverse at both study places and every fixed external place

Let $K=\mathbf Q(\sqrt{-3})$, let $E$ be the coefficient-$225$ curve, and let $q=\lambda\bar\lambda$ be a sufficiently large sifted split prime, writing $\lambda$ also for the chosen generator. Keep the marked rational function $G$ and the original zero-sum third inverse $H$ of the [whole division scheme](../notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md). On the primitive $\lambda^n$ shell modulo the six rotations put
$$
 D_n=(\mathbf Z/q^n)^\times/\mu_6,\quad
 M_n=(q-1)q^{n-1}/6,\quad d_n=M_n-M_{n-1}\quad(n\ge2).
$$
Choose a compatible primitive marking $[\lambda]P_{n+1}=P_n$. For a character $\chi$ of $D_n$ set
$$
 g_n(\chi)=\sum_{u\in D_n}\chi(u)G([u]P_n),\qquad
 h_n(\chi)=\sum_{u\in D_n}\chi(u)H([u]P_n).
$$
Thus $g_n(\chi)=(\chi(a)^{-1}-1)^3h_n(\chi)$ for the original advancing generator $a$. Write $U_n$ and $V_n$ for the respective products of $g_n(\chi)$ and $h_n(\chi)$ over the $d_n$ characters not factoring through $D_{n-1}$. These are the determinants on the primitive-character summand of the convolution matrices after identifying the shell with $D_n$ by the indicated marking. Their values are independent of that marking. Galois over $K$ permutes the factors and translates the marking. The product of the primitive characters is trivial, since they pair by inversion without fixed points when $n\ge2$. Thus $U_n,V_n\in K$. Moreover
$$
                         U_n=q^3 V_n.                                \tag{1}
$$
Indeed the ratio of the products of $1-\chi(a)^{-1}$ over the nontrivial characters of $D_n$ and of $D_{n-1}$ is $M_n/M_{n-1}=q$. The number of remaining characters is even.

For each fixed $q$, both determinants are nonzero for all sufficiently high $n$. There are two nonnegative integers $k_\theta^+,k_\theta^-$ for each character $\theta$ of the fixed tame group $\mu_{q-1}/\mu_6$. For $n$ sufficiently high,
$$
 \operatorname{ord}_{\lambda} U_n=\frac{n d_n}{2}+\sum_\theta k_\theta^+,
 \qquad
 \operatorname{ord}_{\bar\lambda} U_n=\sum_\theta k_\theta^- .        \tag{2}
$$
The normalized valuations take value one on $q$. The two sums arise from specified measures of the original $G$. At any fixed finite $v\nmid q$ choose a fixed local scalar $c_v$ cancelling the vertical order of $G$ on a potential-good model. At good places outside the fixed old set take $c_v=1$. With $\operatorname{ord}_v$ extended from the ground field, for all sufficiently large $n$ depending also on $v$,
$$
     \operatorname{ord}_v g_n(\chi)=-\operatorname{ord}_v c_v
       \quad\text{for every primitive }\chi,\qquad
     \operatorname{ord}_v U_n=-d_n\operatorname{ord}_v c_v .        \tag{3}
$$
For the first equality one fixes an extension of $v$ to all character fields; the proof applies to each choice. In particular the nonzero external factors outside the fixed set can escape every prescribed finite list, with no positive assertion that such a factor must occur at each level.

## The projection on the marked axis

The poles of $G$ are the primitive old $90$-torsion points. Their residues are the primitive unit character $\rho$ times a fixed common scalar. In a good exterior reduction these poles are distinct and simple. At an exceptional $v$ the nonzero reduction of $c_vG$ is still nonconstant and all its poles are killed by $90$, by the model and origin calculation of the [marked contents](../notes/2026-12-11-exact-contents-of-the-marked-division-norm-and-discriminant-with-a-common-archimedean-generator.md). The distribution needed here is
$$
 \sum_{T\in E[\lambda]}G(P+T)=bG([\lambda]P),
                   \qquad b=\lambda\,\rho(\lambda)^{-1}.           \tag{4}
$$
Indeed at each lifted pole the residues agree by multiplication by $\lambda$ on the old marking and by its differential on the curve. The difference is constant. At the origin the two terms vanish by the original zero shell sum and $G(O)=0$. Thus $b$ has connected valuation one and opposite valuation zero.

We record the geometric noncancellation argument used at all three kinds of place. On an étale $\lambda$ axis in a special fibre, index copies of $E$ by representatives $\alpha$ of $\mu_{q-1}/\mu_6$. Let $A$ be the Zariski closure of $P\mapsto([\alpha]P)_\alpha$ on the full $\lambda$-power torsion. It is a connected abelian subvariety: its source is divisible, so maps trivially into the finite group of components. The projection to each pair belonging to distinct representatives is surjective. Otherwise the image is an elliptic subgroup, and a nonzero relation between the two projections gives a quasi-endomorphism of $E$ acting on the $\lambda$-adic axis as the scalar $\alpha/\beta$ or its inverse. This last assertion can be checked in the rational Tate module by inverting either nonzero coefficient of the relation. An endomorphism acting as a scalar on this axis commutes with the given CM field: after clearing denominators its commutator kills the infinite axis, whereas a nonzero elliptic-curve endomorphism has finite kernel. The centralizer of the quadratic CM field in the elliptic endomorphism algebra is that field, including in the supersingular quaternion algebra. Thus $\alpha/\beta$ would be a root of unity in $K$, contrary to the choice of representatives.

The same conclusion holds for the Zariski closure of the one-dimensional **formal** graph on the connected special fibre at $\lambda$. Use the connected formal group and its actual $\mathbf Z_q$ action. The graph is a formal subgroup, and its Zariski closure is a connected algebraic subgroup. For example the kernel of restriction of functions is prime; applying the formal group law to two independent parameters gives closure under addition, since the products of the two dense germs are dense in the product of their closures. Here $E$ is ordinary and its endomorphism algebra is $K$. A quasi-endomorphism relation would give the same equality of scalars on its rational formal group via the connected embedding $K\hookrightarrow\mathbf Q_q$.

For each $\alpha$ let $F_\alpha$ be a nonconstant rational function with at least one pole on its copy of $E$. A sum of their pullbacks with nonzero scalar coefficients is nonconstant on $A$. At a pole in one chosen coordinate, each component of that fibre dominates every other individual copy: surjectivity to the pair means the map on the connected kernel of the first projection to the second copy is surjective. Hence the generic point of that component lies on no competing pole. This argument also works if one uses a single copy.

For the étale graph, the union of full primitive shells of unbounded levels is dense in $A$. One can also restrict at each level to the points with $[\lambda^{n-s}]P=P_s$ for any fixed $s\ge1$ and coherent choice of $P_s$. The closures of the unions of tails stabilize by noetherianity. Every fixed axis point translates each sufficiently high restricted shell to itself. The stable closure is therefore a nonempty closed subset of $A$ invariant under the dense full axis group, so equals $A$.

## Two local Mellin calculations

At $\bar\lambda$, work over the integers of the completed maximal unramified field so as to include the entire étale axis. Use a topological generator of $1+q\mathbf Z_q$ for the wild coordinate. For tame $\theta$, the distribution on this coordinate has masses at level $n-1$
$$
  b^{1-n}\sum_{\alpha\in\mu_{q-1}/\mu_6}
            \theta(\alpha)G([\alpha u]P_n),\qquad
                         u\in(1+q\mathbf Z_q)/(1+q^n\mathbf Z_q).
$$
They are integral and are compatible by (4), since the $q$ children are exactly the $\lambda$-kernel translates in the next fibre. Their Iwasawa series has nonzero reduction. Otherwise every such mass would vanish on reduction, whereas the tame sum is a nonconstant rational function on the graph just described. For evaluating that sum it suffices to use all primitive points: translating by a tame unit multiplies it by a nonzero tame scalar. Define $k_\theta^-$ as the first degree with nonzero coefficient in its reduction. At a primitive wild character $\nu$ of order $q^{n-1}$ its evaluation has valuation $k_\theta^-/\varphi(q^{n-1})$ for $n$ large. Indeed all earlier coefficients are divisible by $q$, the coefficient of degree $k_\theta^-$ is a unit, and all higher coefficients are integral. The factor $b^{n-1}$ does not change the opposite valuation. This proves the second part of (2) and nonvanishing for all primitive $\chi$.

At $\lambda$ take a formal-group isomorphism with $\widehat{\mathbf G}_m$ over the completed maximal unramified integers, as for a height-one ordinary CM formal group. The action of the connected factor $\mathbf Z_q$ becomes multiplicative exponentiation. The Taylor series of the original rational $G$ in this parameter is integral: its horizontal poles have prime-to-$q$ order and its reduction is regular at the origin. Write $\mu$ for its bounded additive Amice measure. Its restriction to $\mathbf Z_q^\times$ has transform on the disk
$$
                   F_\lambda(P)=G(P)-(b/q)G([\lambda]P).           \tag{5}
$$
In fact averaging the $q$ translates by $\mu_q$ in the multiplicative coordinate selects exactly the inputs in $q\mathbf Z_q$. Equation (4) now gives (5). The quotient $b/q$ is a connected unit and $[\lambda]$ is purely inseparable of degree $q$ on the connected special fibre. The projected polar divisor of (5) is nonempty: a pole of the second summand has order $q$, while the first summand has only simple poles. Thus (5) is nonconstant on reduction.

Fold this unit measure to the wild group with tame weight $\vartheta$, by integrating $\vartheta(\omega(x))$ times a function of $x/\omega(x)$, where $\omega(x)$ is the Teichmüller unit. Its Iwasawa series has nonzero reduction for every $\vartheta$ trivial on $\mu_6$. To see this, projecting its additive Amice transform to the corresponding tame eigenspace gives a nonzero scalar multiple of the sum of $F_\lambda([\alpha]P)$ with the appropriate root-of-unity weights. The measure of $G$ is rotation-invariant, so the repeated six representatives introduce only the unit $6$. The finite tame Fourier change of coordinates and restriction to the principal-unit component identify the vanishing of this projected additive measure with that of the folded measure. Its transform is nonconstant by the formal-graph pole argument. Denote the order of the reduced folded series by $k_\vartheta^+$.

Choose a primitive additive root $\zeta_{q^n}$ by the image of $P_n$ in the multiplicative coordinate. For primitive $\chi=\theta\nu$, orthogonality gives exactly
$$
 g_n(\chi)=\frac{\tau_n(\chi)}6
          \int_{\mathbf Z_q^\times}\chi(x)^{-1}\,d\mu(x),\qquad
 \tau_n(\chi)=\sum_{u\in(\mathbf Z/q^n)^\times}\chi(u)\zeta_{q^n}^u .
$$
The finite Fourier sum at any nonunit $x$ vanishes by primitivity, and at a unit it is $\chi(x)^{-1}\tau_n(\chi)$. Therefore
$$
  \operatorname{ord}_\lambda g_n(\theta\nu)
       =\operatorname{ord}_\lambda\tau_n(\theta\nu)
                       + k_{\theta^{-1}}^+/\varphi(q^{n-1}).
$$
Changing the compatible primitive root multiplies the Gauss sum by a unit. Primitive inverse characters have Gauss product $q^n$ since all the characters are trivial on $-1$. Summing over the $\varphi(q^{n-1})$ wild characters for each tame character proves the first part of (2). In particular the exterior positive factors of the equivalent determinant (1) cannot be assigned to the universal connected Gauss power or to extra copies of a single wild zero.

## Every fixed external residue characteristic

Fix $v\nmid q$ with residue characteristic $\ell$. At a fixed potential-good extension let $R$ be the reduction of $c_vG$. Work over a finite residue extension defining all the fixed data, the CM action and the tame character values. Its arithmetic Frobenius acts on the étale $\lambda$ axis by a single $q$-adic scalar. This follows from centralization of CM, or from the rank-one action on that axis. A Frobenius power of residue degree $f$ acts on the wild character values by the $\ell^f$ power. Its closed multiplicative subgroup in $\mathbf Z_q^\times$ contains $1+q^s\mathbf Z_q$ for some fixed $s\ge1$, since the integer $\ell^f>1$ is not a $q$-adic root of unity.

Suppose primitive character sums of $R$ vanish on an unbounded sequence of levels. Fix the tame character along a subsequence. The zeros are invariant under replacing the wild character by its $\ell^f$ power: Frobenius on the values of $R$ merely translates the initial point by a unit of the ray group, contributing a nonzero character scalar. For $n>s+1$ the zero set thus contains all wild characters with a specified primitive restriction to the subgroup
$$
 B_{s,n}=(1+q^{\,n-s}\mathbf Z_q)/(1+q^n\mathbf Z_q)
$$
of order $q^s$. Indeed the exponents of their order-$q^{n-1}$ characters form a full coset modulo $q^s$. Orthogonality on the wild quotient, whose order is invertible in the residue field, gives a vanishing partial sum on every coset of $B_{s,n}$ after first summing over the tame marking with its actual weight. In particular, for every primitive $P$ such that $[\lambda^{n-s}]P=P_s$, it gives
$$
 \sum_{\alpha\in\mu_{q-1}/\mu_6}\bar\theta(\alpha)
               \sum_{T\in E[\lambda^s]}\xi(T)\,
                    R\bigl([\alpha](P+T)\bigr)=0 .                  \tag{6}
$$
Here the bar on $\theta$ denotes reduction at $v$, and $\xi$ is an additive character of the fixed finite translation group. For this identification, write an element of $B_{s,n}$ as $1+q^{n-s}k$. Its added point is $[k\bar\lambda^{n-s}]P_s$; when $n\ge 2s$ the multiplication law for $k\bmod q^s$ is additive. On a subsequence the resulting character $\xi$ is fixed, since there are only finitely many. Replacing the marking by any other point satisfying the same displayed constraint changes the original vanished sum only by the Fourier phase of its coset. The tame group order is never inverted in this argument; the weights remain nonzero even if $\ell$ divides that order.

For each $\alpha$ the translated poles in the inner sum of (6), viewed as a rational function of $[\alpha]P$, are pairwise disjoint as $T$ varies. A difference of two poles of $R$ has order supported on $90$, and no nonzero element of $E[\lambda^s]$ can be such a difference. Each inner sum therefore has a pole. The finite collection of these functions cannot cancel on $A$ by the pair-projection argument. The restricted primitive points in (6) are dense in $A$, a contradiction. This proves (3) including the fixed small vertical places. This proof concerns an individual fixed $v$ as $n$ increases.

## Remaining positive factors and the size at infinity

At good places away from $q$, each $g_n(\chi)$ is integral, and (1) gives the same exterior ideal for the two products. Equivalently, at such a place the integral direct summand cut out by one minus the normalized trace to the preceding shell has $\Delta$-determinant of valuation zero. This also holds if the residual characteristic divides $M_1$. Thus neither a choice of power basis nor an interpolation denominator enters this determinant. For any finite exterior set the formulas show exactly that, eventually, only its fixed vertical contribution remains.

For the chosen complex embedding the simple marked poles give
$$
 \sum_{u\in D_n}|G([u]P_n)|^2\ll M_n\log(2M_n).
$$
This follows by counting the $\lambda^n$ grid in concentric disks at each pole; the separation of the old $90$-torsion marks from this grid at its mesh scale handles the innermost disks. Parseval for the unnormalized transform and the arithmetic-geometric mean inequality give
$$
 2\log |U_n|\le d_n\log\!\left(\frac{C M_n^2\log(2M_n)}{d_n}\right).
$$
Let $S$ include the fixed vertical set, let
$C_S=\prod_{v\in S}(\mathrm N v)^{-\operatorname{ord}_v c_v}$,
and write $\mathfrak b_n$ for the integral ideal of $U_n$ outside $S$ and both places over $q$. After increasing $n$ for this fixed $S$ and $q$, the product formula gives the exact comparison
$$
 |U_n|^2=C_S^{\,d_n}\,
          q^{\,n d_n/2+\sum_\theta(k_\theta^++k_\theta^-)}
                     \mathrm N\mathfrak b_n .                       \tag{7}
$$
If $\mathfrak b_n=(1)$, (7) prescribes the entire complex absolute value, including the two first nonzero Mellin degrees at all tame characters. Conversely a strict increase over the indicated threshold forces a genuine exterior prime of the original and inverse determinants, absent at every prescribed fixed place for all sufficiently high $n$. In particular
$$
 0\le\log\mathrm N\mathfrak b_n
 \le d_n\bigl(\tfrac n2\log q+\log\log(2M_n)+O_E(1)\bigr)
                 -\sum_\theta(k_\theta^++k_\theta^-)\log q.
$$
The comparison applies to the actual character determinant of the original inverse through (1). It leaves open the strict increase in (7) at infinitely many layers and the vanishing order of the specified trivial tame character as the study prime varies.
