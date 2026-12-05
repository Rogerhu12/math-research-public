# R2. A simultaneous linear Padé zero estimate for the actual prime-dilation towers

**Proved intermediate result.** This extends 93e06dda R36 (fb8753834dea0a2cf705d7aaa39d8deee791d431) from one prime dilation to an entire pool. The joint rank does not follow by summing the ranks of its single-base submatrices.

Let $E:y^2=x^3-x=\mathbb C/\Lambda$, $\Lambda=\omega_0\mathbb Z[i]$, with the invariant coordinate $z$. Use the two actual even Robert derivatives $f_d$ for $d=137,219$ of 93e06dda R33 (bc8bc9360d568cf3723bc2744c6190ab383694a4). They vanish at $O$; their reduced nonempty simple pole sets $D_d$ are disjoint, contain no points of order two, and are annihilated by the fixed common marking multiple $N$. All residues are those of the original signed functions.

Fix $r\ge1$. For all sufficiently large $y$ take any nonempty set $A$ of distinct rational primes in $[y/2,y]$ congruent to $1\bmod N$; write $M=|A|$. Use the original R32 divided germs
$$
 H_{j,b,d}(\xi)=Y_{j,b,d}(\sqrt{\xi}),\qquad
 Y_{j,b,d}(z)=\sum_{k\ge j}\binom{k-1}{j-1}f_d(z/b^k),
 \quad \xi=z^2,\quad1\le j\le r.
$$
Their evenness makes $H$ single-valued meromorphic. For arbitrary complex polynomials $P_0,P_{j,b,d}$ of degree at most $\ell$, not all zero, we prove
$$
 \operatorname{ord}_{\xi=0}\left(P_0+
   \sum_{j=1}^r\sum_{b\in A}\sum_d P_{j,b,d}H_{j,b,d}\right)
 \le C_{D,r}M(\ell+1+\log y)(1+\log y)^{r-1}.                 \tag{1}
$$
In particular the joint jet map through this index has full column rank $(1+2rM)(\ell+1)$. On this session's sparse pool R1 (5fdaf3ff3465d2296e2ec99d3dbff3d24a197ea3), $M\ll\log X/\log\log X$, $y=(\log X)^C$. For $\ell+1\ge\log y$ and $r=4$, (1) is
$$
 O_{D,C}((\ell+1)\log X(1+\log\log X)^2).                       \tag{2}
$$
This is an invariant polynomial-coordinate result, not a native integral matrix assertion.

## 1. Unique polar lifts for the whole pool

Let $\mathcal P$ be the lift of $D=D_{137}\cup D_{219}$ in the complex plane. It is contained in $(\omega_0/N)\mathbb Z[i]$, stable under sign, and omits zero. Set $\mathcal S=\{t^2:t\in\mathcal P\}$, a set in the separated lattice $(\omega_0/N)^2\mathbb Z[i]$ with moduli in $c_0\mathbb Z_{>0}$, $c_0=|\omega_0/N|^2$. Uniformly in $a,v$,
$$
 \#\{\lambda\in\mathcal S:|\lambda-a|\le v\}\ll_D1+v .           \tag{3}
$$
Indeed $|t^2-a|\le v$ places $t$ in one of the radius-$\sqrt v$ disks at the two square roots of $a$. Consequently ordered moduli are $\gg_D k$ for the $k$th member. Also after omitting the nearest member to any point, ordered distances of the remaining members are $\gg_D k$ by (3) and uniform separation (separation handles bounded $k$).

Write $T=\ell+1$. Fix a surviving pole $P$ of each row with nonzero residue $u_P$. A disk $|t|\le A_0\sqrt T$ contains at least $4T$ members of $P+\Lambda$ for a fixed sufficiently large $A_0$. For each $h,b$ with $1\le h\le r$, exclude those for which $Nt/\omega_0$ is divisible in $\mathbb Z[i]$ by the rational integer $b$ or by $c^h$ for any other $c\in A$. For any positive integer $s$, the number of nonzero lattice vectors of this disk divisible by $s$ is zero if $s>C_0\sqrt T$, and otherwise $O_D(1+T/s^2)=O_D(T/s^2)$. Thus the excluded count is
$$
 O_D(T(b^{-2}+\sum_{c\ne b}c^{-2h}))=O_D(T/y),
$$
since $M\le y$. For large $y$ retain $T$ nodes. Their squares are distinct since $P\ne-P$ on $E$.

At $\rho=b^{2h}t^2$ no other function in the collection with $j\ge h$ has a pole. Indeed an equality $b^h t=\pm c^k t'$ with $t'\in\mathcal P$ and $k\ge j\ge h$ implies divisibility of $Nt/\omega_0$ by $c^h$ if $c\ne b$, by $b$ if $c=b,k>h$. The remaining $c=b,k=h$ is in the same row by sign symmetry and disjoint old poles. Its residue in $\xi$ is exactly
$$
              2b^{2h}t u_P .                                   \tag{4}
$$
Only the $k=h$ summand of $H_{h,b,d}$ contributes, with binomial coefficient one. The pullback scales the $z$-residue by $b^h$ and $\xi=z^2$ scales it by another $2b^ht$.

## 2. Common pole clearing including the near-collision cost

Choose a fixed large $R_*$ so all selected level-$h$ nodes lie inside $R_* y^{2h}T/3$. Choose $R_h\in[R_*y^{2h}T,2R_*y^{2h}T]$ and $s_h\in[R_h/4,R_h/3]$, each at radial distance at least $\delta y^{2h}/M$ from every $b^{2h}|\lambda|$, $\lambda\in\mathcal S$, $b\in A$. This is possible for sufficiently small fixed $\delta>0$: for each $b$ radial values lie in $c_0 b^{2h}\mathbb Z_{>0}$, so only $O_{D,r}(T)$ meet either interval enlarged by the excluded width. The removed intervals have total length $O_{D,r}(\delta T y^{2h})$, less than the candidate interval's length. Hence $R_{h+1}/s_h\asymp_{D,r}y^2$.

Set
$$
 Q_{h,b}(\xi)=\prod_{b^{2h}|\lambda|<R_h,\ \lambda\in\mathcal S}
           (1-\xi/(b^{2h}\lambda)),\qquad Q_h=\prod_{b\in A}Q_{h,b}.
$$
They have constant term one and clear all poles for $j\ge h$ in the disk, since every base fixes all old marks. Coincidences between factors are allowed. Put $B_0=M(T+\log y)$. We claim
$$
 \|Q_h\|_{R_h}\le e^{C B_0},\qquad
 \sup_{|\xi|=R_h\ {\rm or}\ s_h}|Q_h(\xi)|^{-1}\le e^{C B_0}.    \tag{5}
$$
For a single factor, scale by $b^{2h}$. The radius is $O_{D,r}(T)$, and the ordered moduli of the $O_{D,r}(T)$ centers are $\gg_D k$. The upper bound is the product of $1+CT/k$, at most $e^{C'T}$ by factorial bounds. For the reciprocal product the nearest scaled distance is at least $\delta/M$ by construction, while the remaining ordered distances are $\gg_D k$ by (3) and separation. Their denominators have size at most $CT$. This gives $M e^{C'T}$; multiplying over $M$ factors proves (5) as $\log M\le\log y$.

At a selected node $\rho=b^{2h}t^2$,
$$
                 |Q_h'(\rho)|^{-1}\le b^{2h}e^{C B_0}.          \tag{6}
$$
For $Q_{h,b}$ omit its zero at the node; the same reciprocal product estimate with uniform separation gives $b^{2h}e^{CT}$ for the derivative inverse (the omitted factor contributes the center modulus, and rescaling contributes $b^{2h}$). For every other factor $Q_{h,c}$, there is no zero at the selected node by the exclusions of step 1, even if the center was merely a possible pole. Both points belong to the fixed separated square lattice, so the nearest scaled distance is at least $c_0/y^{2h}$; all remaining distances are as before. Thus its reciprocal is at most $y^{2h}e^{CT}$. This proves (6). In particular one must not assume a uniform unit derivative in the joint product.

## 3. Boundary bounds and interpolation

On either chosen circle, $|H_{j,b,d}|\le e^{CB_0}$ for $j\ge h$. In fact $z^2=\xi$ there has distance $\gg_{D,r}y^h/(M\sqrt T)$ from every $b^h t'$, $t'\in\mathcal P$: for candidates of size at most $2|z|$ divide the radial gap for the squared points by $|z+b^h t'|\le3|z|$, while the other candidates are farther away. The poles of $f_d(z/b^k)$ for $k\ge h$ are a subset of $b^h\mathcal P$. By simple poles and compactness of the fixed elliptic quotient,
$$
 |f_d(z/b^k)|\ll_D 1+M\sqrt T\,b^k/y^h.
$$
Sum this for $b^k\le |z|/\varepsilon_0$ with fixed small $\varepsilon_0$: here $b^k/y^h\ll_{D,r}\sqrt T$ and the index is $O_{D,r}(1+\log T)$. The binomial factors cost at most $O_r((1+\log T)^r)$ in the sum. For larger $k$, use $|f_d(z/b^k)|\ll_D|z|/b^k$ since $f_d(O)=0$; the geometric tail with the binomial factors is $O_{D,r}((1+\log T)^r)$. This supplies the claimed exponential bound, uniformly over all bases.

For each selected set of $T$ nodes at level $h,b,d$, degree-$\ell$ polynomials satisfy
$$
              \|P\|_{R_h}\le e^{CT}\max_\rho|P(\rho)|.           \tag{7}
$$
Interpolate in $\xi/b^{2h}$. Nodes and disk have scaled moduli $O_{D,r}(T)$, distances from a node to the other ones in increasing order are $\gg_D k$ by (3) and separation. The denominator of each Lagrange term is at least $c^\ell\ell!$, the numerator at most $(CT)^\ell$; include the $T$ terms. The nodes are distinct in the invariant polynomial coordinate, not distinct old elliptic points.

## 4. Propagation of smallness and joint jet rank

Normalize the largest of $\|P_0\|_{R_r}$ and $\|P_{j,b,d}\|_{R_j}$ to be one. Define
$$
 F_h=P_0+\sum_{j\ge h,b,d}P_{j,b,d}H_{j,b,d},\quad
 G_h=Q_h F_h,\quad M_h=\|G_h\|_{R_h/2}.
$$
All $G_h$ are holomorphic on a neighborhood of their closed disks, and the boundary bounds and normalization give $\|G_h\|_{R_h}\le e^{CB_0}$, including the number of terms. If $n=\operatorname{ord}_0 F_1$, then $M_1\le e^{CB_0}2^{-n}$ by $Q_1(0)=1$ and the maximum principle on $G_1/\xi^n$; if $F_1\equiv0$, this holds for arbitrarily large $n$.

At the selected pole, $G_h(\rho)=Q_h'(\rho)P_{h,b,d}(\rho)2b^{2h}tu_P$, even if that coefficient vanishes. The product $|tu_P|$ has a fixed positive lower bound. From (6),(7),
$$
                  \max_{b,d}\|P_{h,b,d}\|_{R_h}
                        \le e^{CB_0}M_h.                       \tag{8}
$$
On $|\xi|=s_h$ use (5) to bound $F_h$ by $e^{CB_0}M_h$, subtract all level $h$ terms by (8) and the boundary bounds, then multiply by $Q_{h+1}$. The maximum principle gives $\|G_{h+1}\|_{s_h}\le e^{CB_0}M_h$. The outer bound is already available, so Hadamard three-circles gives
$$
 M_{h+1}\le e^{CB_0}M_h^{\theta_h},\quad
 \theta_h=\log2/\log(R_{h+1}/s_h)\asymp_{D,r}(1+\log y)^{-1}.
$$
The zero-norm case follows by analytic continuation. Iterating gives
$$
 M_h\le\exp(C_r B_0-c_r n(1+\log y)^{-(h-1)}).
$$
At $|\xi|=s_r$ the same subtraction bounds $P_0$ by $e^{CB_0}M_r$. The polynomial growth bound $\|P_0\|_{R_r}\le(R_r/s_r)^\ell\|P_0\|_{s_r}$ follows by the maximum principle on the reciprocal polynomial; its factor is at most $e^{CT}$. If $n$ exceeds the right side of (1) with sufficiently large constant, (8) and the final $P_0$ bound make all the normalized norms less than one, a contradiction. This proves (1) and independence; (2) follows directly from R1. Constants can be made uniform over embeddings of the fixed old marking field by a finite maximum.

## Scope

The only arithmetic source is the already registered R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f); the pole and compactness input is R33/R34 (bc8bc9360d568cf3723bc2744c6190ab383694a4 and 621a72a75e63ab10b4ab18e66fd3d1fd6427b8d6). R2 supplies a joint characteristic-zero jet bound, not an upper bound for a native shifted-minor denominator or a uniform arithmetic rank. R1 gives many individually integral native divided germs at each counted ordinary prime; only the generating bases have been paid, and the polynomial coefficients in $\xi=z(t)^2$ are not automatically native integral. No simultaneous global inverse of the multiple difference operators or original nonzero residue is proved here. Neither original usual-Sha goal is completed.
