# Many central values for the ternary quotient and a large coefficient at the specified rotation cusp

## 1. The exact ternary type

Let $M$ be an odd squarefree product of primes $s\ge5$. At each prime choose a regular principal character $\alpha_s$ of $\mathbf F_s^\times$, $\alpha_s^2\ne1$, and assume
$$
                         \alpha=\prod_{s\mid M}\alpha_s,
                     \qquad \alpha(-1)=-1.
$$
At 3 take the two-dimensional standard representation $\sigma$ of $S_3$ inflated along $\mathrm{PGL}_2(\mathbf F_3)=S_4\to S_4/V_4$. It is the unique regular finite cuspidal type of trivial centre, with parameter of order four on $\mathbf F_9^\times/\mathbf F_3^\times$.

**Theorem (proved).** For sufficiently large $M$, the number of complex normalized weight-two newforms $g$ of exact level $9M^2$ and trivial central character having finite types $\sigma$ and the selected principal pairs, with $L(g,1)\ne0$, is
$$
                         \gg \frac{\sqrt M}{\log^2(2M)}.             \tag{1}
$$
The total number with these types is at most $M^{1+o(1)}$. Both estimates are uniform in the tuple. No condition on the fourth powers of the $\alpha_s$ is needed. The forms are unramified at 2, so one may use the old Steinberg constituent at full marking level 2 if required.

### 1.1. Harmonic first moment at $9M$

Put $\omega=\alpha^{-2}$, an even primitive character at $M$. Write $\mathcal H$ for the subspace in $S_2(\Gamma_0(9M),\omega)$ with the indicated finite type at 3. Its orthogonal normalized newform basis consists of forms $h$ of exact level $9M$. Indeed $\omega$ is primitive at every $s\mid M$ and the local type at 3 is cuspidal. For each $h$, $g=h\otimes\alpha$ has the prescribed types and level. Conversely a $g$ of these types twists back to this space, since at $s\mid M$ exactly one of the two inertia characters becomes unramified and the other becomes the local character of $\omega$. The twist is injective. The index $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(9M)]\ll M\prod_{s\mid M}(1+1/s)$ gives the upper count by the weight-two dimension or valence bound.

We record explicitly the harmonic kernel for this space. If $(j,3M)=1$, then
$$
       \sum_{h\in\mathcal H}^{\rm new}
                \frac{a_j(h)}{4\pi\|h\|_{9M}^2}
         =\tfrac14\mathbf1_{j=1}+O_\epsilon(jM^{-3/2+\epsilon}),            \tag{2}
$$
with unnormalized Petersson area. This is a scalar special case of the vector Poincaré calculation in [the prescribed-type theorem](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md), where at 3 the local representation on the determinant-one group splits as two linear characters. We give the projection and normalization to ensure that the first moment counts the correct weighted forms.

Put $\Gamma=\Gamma_0(M)$ and $\Delta=\{\gamma\in\Gamma:\gamma\equiv\pm I\bmod3\}$. The map $h(z)\mapsto h(z/3)/3$ identifies the scalar space at $9M$ isometrically with the $\omega$ space for $\Delta$. In fact conjugating replaces $(b,c)$ by $(b/3,3c)$ and a diagonal determinant-one matrix modulo 3 is $\pm I$. The finite action, after removal of $\omega(d)$ from slash, is by $\Gamma/\Delta\simeq A_4$. The two nontrivial characters of $A_4/V_4$ give exactly $\mathcal H$ after the above identification. To see this, the old and new vectors at $9M$ span the contributions of the local spaces fixed by the principal subgroup at 3. The split diagonal of determinant one here is central modulo 3, so its fixed space is the entire connected scalar module. On restriction from $S_4$ only the inflated standard type contains these characters: the trivial and sign representations are trivial on $A_4$, and the two three-dimensional types restrict to the irreducible three-dimensional type. Equivalently restriction is the full-level intertwiner calculation in the prescribed-type theorem with $R=3$; the quadratic determinant twist of $\sigma$ is again $\sigma$. This gives the assertion for the sum of the two characters, without separating a connected component by an unjustified determinant twist.

Let $P$ be the scalar first-frequency Poincaré kernel at $9M$, with coefficients normalized by the Petersson formula in (2), and transport it to $\Delta$. It is the Poincaré sum on $\Delta$ with seed $e(z/3)/3$, $e(z)=\exp(2\pi i z)$. Indeed the stabilizer of infinity in $\Delta$ uses translation by 3, and the change of variable is the displayed isometry. Projection to a character $\xi$ of $A_4/V_4$ is the average of the twelve translated series weighted by $\overline\xi$. Within a coset of the full translation subgroup of $\Gamma$ there are three terms in this average. They cancel unless $\xi(T)=e(1/3)$, $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$, with the inverse character if inverse slash is used. In the surviving case they are equal. Thus the projected kernel transported back to level $9M$ has coefficients **one quarter** those of the weight-two series on $\Gamma$ with seed $e(z/3)$ and representation $\rho(\gamma)=\omega(d)\xi(\gamma)$, using frequency $j/3$ before transporting back. Equivalently the index $[\Gamma:\Delta]=12$ and the translation index 3 give precisely $3/12$.

For clarity, these latter coefficients vanish unless $j\equiv1\bmod3$ and are
$$
                 \mathbf1_{j=1}+O_\epsilon(jM^{-3/2+\epsilon}).
$$
For the nonzero congruence class the expansion is the scalar matrix-coefficient formula of [the real quadratic relation theorem §3.1](R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md). In detail the moduli have $M\mid c$, and for $c=3^b c_0$, $(c_0,3)=1$, lift the two inverse entries to fix the matrix modulo 3 independently of the unit modulo $c_0$ (fix them modulo $3^{b+1}$, or both zero modulo 3 if $b=0$). The twisted Kloosterman bound is $3^b\tau(c_0)\sqrt{c_0}$, since the $\xi$-factor has modulus one and the additive parameters are units at every prime of $M$. Multiplication by $2\pi\sqrt j/c$ and $J_1(4\pi\sqrt j/(3c))$, then $|J_1(x)|\le x/2$, gives the stated error. The same weight-two limiting argument used in that theorem justifies the expansion and finite averaging. By Petersson reproduction this proves the following precise version of (2):
$$
       \boxed{\displaystyle
       \sum_{h\in\mathcal H}^{\rm new}
                \frac{a_j(h)}{4\pi\|h\|_{9M}^2}
         =\tfrac14\mathbf1_{j=1}+O_\epsilon(jM^{-3/2+\epsilon}).}  \tag{3}
$$
The first-frequency seed on the narrower group and its projection must be distinguished.

### 1.2. Turning the kernel into an unweighted count

The root number at 3 is $-\theta(i)=1$, since the trace-zero line $i$ has order two and $\theta$ has order four. The principal roots multiply to $\alpha(-1)=-1$, cancelling the archimedean minus sign. The final conductor is $(3M)^2$, and there are no bad Euler factors. Thus
$$
 L_h=L(h\otimes\alpha,1)
      =2\sum_{(j,3M)=1}\frac{\alpha(j)a_j(h)}{j}
                                e^{-2\pi j/(3M)} .
$$
Equation (3) gives
$$
        \sum_h \frac{L_h}{\|h\|_{9M}^2}
          =2\pi e^{-2\pi/(3M)}+O_\epsilon(M^{-1/2+\epsilon}).
$$
As in [the binary multiplicity theorem](R2119-many-nonzero-twists-with-a-binary-sign-and-simultaneous-principal-types.md), the strip at $y_0=1/(6M)$ has bounded overlap on the level $9M$ quotient, and Parseval on that strip followed by Cauchy–Schwarz gives squared norm $O(\log(2M))$ for the linear functional defining $L_h$. Bessel and Cauchy therefore show
$$
                   \sum_{L_h\ne0}\|h\|_{9M}^{-2}\gg 1/\log(2M).
$$
For the lower bound on an individual norm, use the strip at $y_0=1/M$ instead. For every prime $l\le\sqrt M$ prime to $3M$ at least one of $|a_l(h)|/\sqrt l$, $|a_{l^2}(h)|/l$ is at least $1/2$, by the unramified Hecke relation. The corresponding distinct Parseval terms are each bounded below by an absolute constant. There are $\gg\sqrt M/\log(2M)$ such primes since omission of the prime divisors of $3M$ costs $O(\log M)$. This proves $\|h\|_{9M}^2\gg\sqrt M/\log(2M)$ and (1).

## 2. Quantitative complex first coefficients in either prescribed parity

Let $s\ge5$ be prime, $s\equiv2\bmod3$, $d\in\mathbf F_s^\times$ nonsquare, $\tau^2=d$. Take either nontrivial cubic angle $\kappa$ of $\mathbf F_{s^2}^\times/\mathbf F_s^\times$ and any nontrivial additive character $\psi$. For either prescribed $e\in\{1,-1\}$ and all sufficiently large $s$, there is a character $\alpha_s$ with $\alpha_s(-1)=e$ and $\alpha_s^4\ne1$, for which
$$
          \left|\sum_x\alpha_s(x^2-d)^{-1}
                    \kappa([x+\tau])\psi(x)\right|\gg\sqrt s.      \tag{4}
$$
The constant and threshold are absolute and no freedom in $\psi$ or the orientation is used.

Put $F(u)=\sum_{x^2=d+u}\kappa([x+\tau])\psi(x)$ on $\mathbf F_s^\times$ and $F_e(u)=F(u)+eF(-u)$. There are $s/4+O(1)$ mixed rows with $d+u$ a nonzero square and $d-u$ nonsquare, by expanding the two quadratic indicators. Their $x$'s are distinct up to sign and number $s/2+O(1)$ including both signs. On these rows $F_e(u)=b\psi(x)+b^{-1}\psi(-x)$, $b=\kappa([x+\tau])$, since $[-x+\tau]=[x+\tau]^{-1}$. For each of the three possible $b$, the values of $\psi(x)$ giving absolute value less than a sufficiently small absolute $c$ are confined to arcs of total length $O(c)$ on the unit circle. The set of $x$ in the union of these arcs has size $O(cs)+O(1)$ as $\psi$ enumerates the $s$th roots of unity exactly once. Hence $\|F_e\|_2^2\gg s$ for counting measure.

Write $D$ for the subspace of functions constant on cosets of fourth powers. Each such coset contains $s/(4[\mathbf F_s^\times:(\mathbf F_s^\times)^4])+O(\sqrt s)$ empty rows with both $d+u$ and $d-u$ nonsquares. Indeed expand the two quadratic indicators and use characters of order dividing four to cut out the coset. The nonconstant sums have the form of multiplicative character sums at the distinct roots $0,d,-d$, at least one exponent nontrivial; the ordinary Weil bound gives $O(\sqrt s)$, with at most three omitted points. In particular on each coset $F_e$ vanishes on at least a fixed positive fraction of the entries. By Cauchy–Schwarz on its support in that coset, the squared distance to constants is at least this fraction times its squared norm. Thus
$$
                         \|F_e-\operatorname{proj}_D F_e\|_2^2\gg s .
$$
Multiplicative Parseval now proves (4): only the selected parity occurs, the retained coefficients are twice those of $F$, and their squared norms sum to $\gg s^2$ over at most $s-1$ characters.

At a bounded prime $s$ we need only some regular character with nonzero coefficient. As at the pole, $F$ has precisely $(s+1)/2$ nonzero values (a cancellation on a pair would force $\psi(2x)$ of order dividing six). This rules out the span of the trivial and quadratic characters by support size. Finitely many small possibilities allow a uniform positive lower bound for the selected nonzero coefficient. One chooses the bounded-prime parities first and adjusts the total parity at a large prime. The argument for a trivial angular weight, if required separately, is the same with $b=1$.

## 3. The original marked tensor

Consider relation (5) of [the small-tower obstruction proof](R2119-the-two-possible-common-characters-with-the-full-small-division-towers.md), and retain the full marking $n=3M$ or $6M$. In the complex marked cusp the unipotent at 3 is itself a generator of the rotation quotient. Exactly one of the two orientation tensors contributes to the first coefficient, as in that proof. At 2 when present the two rotation vectors of the standard $S_3$ representation both have nonzero coefficient for the transposition frequency. Thus we apply (4) to the specified surviving orientation and the actual frequencies, and choose the total parity $-1$. In the unitary homogeneous principal model the weight vector has norm $\sqrt{s+1}$, and a unit unipotent functional on the affine chart divides the sum in (4) by $\sqrt s$. Hence each local overlap of unit vectors has absolute value $\gg s^{-1/2}$. The two orientation tensors are orthogonal at 3, so normalization of their reflection-invariant sum loses only $\sqrt2$. The factors at 2 and 3 cost only an absolute constant. Consequently the selected unit vector and the actual first-frequency line have overlap
$$
                            \gg M^{-1/2-o(1)}.                    \tag{5}
$$
This is uniform in the number of prime factors. In particular the squared overlap is at least $M^{-1-o(1)}$. The choice is simultaneous for the entire family (1) of forms of the selected type.
