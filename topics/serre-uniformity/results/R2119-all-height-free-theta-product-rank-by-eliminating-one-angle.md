# Half-power rank of free theta products at every height by eliminating one angle

Retain the curves, parameters and six marks of [the two scalar gluings](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md), including the notation for formulas (2)–(6) there. Put $H=h(j(E))$ and $H_\infty=\log^+|j(E)|$.

**Theorem (proved).** At every height, for any $M\ge p^\nu$ profiles with fixed $\nu>0$, the $W_1,W_w$ together have rank at least $M p^{-o(1)}$ in $K^\times$ modulo torsion. There is a matching of this size from distinct profiles to distinct $q>7$, $q\nmid fp$ of potentially good reduction split in $K$, at each of which an actual free even mark vanishes on one of the associated polarized reductions. Each such reduction is either a product or a smooth hyperelliptic Jacobian. In the latter case $q$ splits completely in $K\mathbf Q(E[2])$. On the full family the rank and matching size are $p^{1/2+o(1)}$.

More precisely if $H_\infty\ge cp$ for fixed $c>0$, put $L=p^{-1}\log|Q|^{-1}$ for the real elliptic nome. All six evaluations for both signs and both gluings are nonzero and, outside $p^{o(1)}$ profiles, at least one choice satisfies
$$
                 \log|W_\tau-1|=-b_\tau L+O_c(\log p).                \tag{1}
$$

## 1. Elimination of the second angle

At infinity take a real $p$-th root of the real nome, so complex conjugation in the Tate basis is diagonal with eigenvalues $-1,1$. Since it negates $u$, one has $\alpha=0$. We have $|T|=\exp(-L)\le\exp(-c/2)$ for large $p$. Use compatible powers throughout, for instance in a single variable $T^{1/(8f)}$.

For $j=0,1$ set
$$
 \begin{split}
 E_j(Y)&=\sum_{k\equiv j\bmod2} T^{fk^2/2}Y^k,\\
 D_{\tau,j}(Z)&=\sum_{k\equiv j\bmod2}
          T^{((fk+z_\tau)^2-\tau^2)/(2f)}
                       ( Z^{fk+z_\tau}-Z^{-fk-z_\tau} ).
 \end{split}
$$
All exponents here are nonnegative and the two choices use identical $Y,Z$. The sums $E_0$, $E_0+E_1$, $E_0-E_1$ have absolute values bounded above and below in terms of $c$ by the Jacobi triple product on the unit circle. The leading $A$ sums have the same bounds. The leading $B$ sum after extracting its monomial is proportional to
$$
          \sum_{k\in\mathbf Z+1/2}T^{f(k^2-1/4)/2}Y^k ,
$$
where $Y^{1/2}$ is taken compatibly with (5). The triple product gives bounds by positive constant multiples of $|1+Y|$, hence a lower bound $\gg_c1/p$. The leading $C$ terms are $2T^{r/(8f)}(E_0+(-1)^j E_1)$.

In particular all the evaluations are nonzero for large $p$. In the distinguished slice the two $C$ signs are $1$ and $(-1)^{k+1}$. Dividing by their respective heads and adding the first corrections gives
$$
 W_\tau-1=32\,T^{b_\tau}
   \left(\frac{D_{\tau,1}E_0-D_{\tau,0}E_1}{E_0^2-E_1^2}
                 +O_c(p^{C_0}e^{-c_0 L p^{1/3}})\right)             \tag{7}
$$
for absolute positive constants $C_0,c_0$. Indeed the head lower bounds cost only powers of $p$. The gap of §3 of the two scalar gluings bounds all discarded slices, by first summing the vertical Gaussian with an arbitrary real shift, then using the completed square $r(y-sx/r)^2+(n/r)x^2$. Outside a fixed box the latter grows at least as an absolute positive constant times $\sqrt p(x^2+y^2)$ and absorbs the leading exponents. Inside the box apply the stated gaps. Quadratic terms in forming the quotient have even larger gaps. The identical $x=0$ series in the two signs allow this calculation even when smaller corrections internal to that slice precede $b_\tau$.

Consider the determinant
$$
           \mathcal H_T(Z)=D_{1,1}(Z)D_{w,0}(Z)
                              -D_{1,0}(Z)D_{w,1}(Z).
$$
Its Laurent coefficient at $Z^{1+w}$ is exactly
$$
             \sum_{h\in\mathbf Z}(-1)^h T^{fh^2+(1-w)h}.             \tag{8}
$$
Indeed modulo $f$ only the positive choices of both frequencies can contribute, since $1<w<f/2$. Write these frequencies as $1+fh$ and $w-fh$. Their $k$-indices are $1+h$ and $-h$, giving the sign and the exponent in (8). By the Jacobi triple product this coefficient equals
$$
        \prod_{j\ge1}(1-T^{2fj})
                (1-T^{(2j-1)f+1-w})(1-T^{(2j-1)f-1+w}),
$$
uniformly bounded away from zero since $w-1<f$.

For clarity the family $\mathcal H_T$ is a compact family of holomorphic functions on a fixed open annulus around the unit circle, including at $T=0$ by taking the indicated fractional root as parameter. No member is identically zero by (8). Consequently for each parameter there are $O_c(1)$ points in a slightly larger annulus such that outside their $1/p$ disks on the unit circle $|\mathcal H_T|\gg_c p^{-C_c}$. To see this, fix one member and circles just inside and outside the unit circle free of zeros of that member. Enclose the finitely many zeros between them in disjoint smaller disks. On the remaining compact region the modulus has a positive minimum, preserved up to a factor two on a parameter neighborhood. Rouché gives constant zero counts in each disk. Divide by the corresponding monic product of linear factors and apply the minimum modulus principle to the zero-free quotient in the disk. A finite cover in the parameter gives the uniform statement.

For a fixed source and Tate basis the quantity $c'/\gamma^2$ is constant over profiles since all trace-zero operators are nonzero scalar multiples of a fixed one. The square modulo $p$ of the exponent of $Z$ therefore equals the fixed nonzero multiple $c' N_0/(4 f^2\gamma^2)$. The $p$-th roots are spaced $\gg1/p$ and $0<N_0<p$ for large $p$. The multiplicity result of §1 of that construction thus discards only $p^{o(1)}$ profiles. For all others, eliminate $E_1$ from the two numerators in (7). Their linear combination with coefficients $D_{w,0},-D_{1,0}$ equals $\mathcal H_T E_0$. The coefficients are bounded above and $E_0$ is bounded below, so one of those numerators has modulus at least a fixed negative power of $p$. Equation (7) now proves (1).

## 2. Selecting one gluing per profile

By [the all-height lower bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md), $H\gg p$. Individual nonvanishing for integral $j$ follows from §1, and for nonintegral $j$ from the finite-pole calculation of the two scalar gluings. If $H_\infty\ge H/2$ apply (1), dropping its exceptional profiles, and retain one successful gluing per remaining profile. Otherwise choose $\tau=1$ throughout and use (6) of the two scalar gluings at every pole.

Retain one profile per distinct depth (multiplicity $p^{o(1)}$), then one largest class of twice these depths modulo $2G$ with $G=\lceil(\log p)^2\rceil$. Thus $m\ge M p^{-o(1)}$ remain, with depths separated by at least $G$. The argument of [the diagonal rank proof, §3](R2119-half-power-rank-in-the-actual-cartan-field-at-every-height-and-every-prime.md) applies verbatim to the retained values since they have norm one and height $O(H)$. In detail choose $B_*=\lfloor\exp(c_1 G H/p)\rfloor$ with $c_1$ small. At infinity (1) separates the ordered small logarithms by factors at least $B_*^3$, starting below $B_*^{-3}$, in the first case. In the second case the local logarithms at every pole have valuations $b_1(-v_q(j(E)))/p$ by (6), forcing any first nonzero coefficient in a torsion relation to have size at least $\exp(G(H-H_\infty)/p)$ by divisibility. Thus the $B_*^m$ products with exponents from zero through $B_*-1$ are distinct modulo torsion. Packing in the logarithmic lattice gives rank at least $(1-o(1))m$ since $\log(mH)=o(\log B_*)$.

In the imaginary quadratic field $K$, valuation rank agrees with multiplicative rank modulo torsion, and a norm-one element has opposite valuations above split primes, zero at nonsplit ones. True poles are units in the finite-pole case by (6). In the archimedean case where $\tau=w$ may also be selected, the head calculation of §3 of the two scalar gluings gives the same leading valuation for both signs at every true pole, hence again a unit. Removing the bounded exclusions costs bounded rank. A nonsingular minor and a nonzero term of its determinant give the matching. A nonunit at such a place requires a vanishing even mark by the individual evaluation formula, and the indecomposable case follows from uniqueness of the vanishing mark and its trivial stabilizer as there.
