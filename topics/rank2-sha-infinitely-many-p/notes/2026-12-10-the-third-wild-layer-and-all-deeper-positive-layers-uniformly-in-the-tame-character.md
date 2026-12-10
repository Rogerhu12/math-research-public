# The third wild layer and all deeper positive layers, uniformly in the tame character

Let $K=\mathbf Q(\sqrt{-3})$ and let $\psi$ be the CM character of $E_{225}:y^2=x^3+225$ or of the physical reference $E_{5625}$. Let $p$ be a sufficiently large good rational prime and $\Gamma_p$ the principal anticyclotomic $\mathbf Z_p$ group. Let $\theta$ be any tame ring class character at $p$ (the trivial character is allowed) and $\xi$ any character of $\Gamma_p$ of exact order $p^n$. We prove the following assertion **with one threshold on $p$ independent of $n,\theta,\xi$**:
$$
 n\ge3,\quad W(\psi\theta\xi)=+1
             \quad\Longrightarrow\quad L(1,\psi\theta\xi)\ne0 .       \tag{1}
$$
We use characters of the actual ring class quotient, hence trivial on rational scalars and global units. In particular at both reduction types the third wild layer of the original trivial-tame branch is nonzero. For the original Hankel problem the absolute bound on the first active depth in the [fixed-layer theorem](2026-12-10-a-fixed-positive-sign-anticyclotomic-layer-as-the-study-prime-varies.md) can therefore be replaced by **three**. No nontrivial-character assertion here is a nonvanishing assertion at augmentation.

## The average and why the tame character may be held fixed

Write $P=\log p$, $Q=p^{n+1}\ge p^4$,
$$
               a=1/16,\qquad X=p^a,\qquad y=P^{10}.
$$
Use the conductor, arithmetic Hecke normalization, old local conditions and folded Fricke integral of the fixed-layer theorem, (2)–(3). Inserting the unramified-away-from-$p$ ring class character $\theta$ does not alter the conductor at an old prime. At $p$ the wild conductor is $(p^{n+1})$ and the tame conductor is at most $(p)$. The sign is constant as the primitive wild character varies with the tame character fixed: at a split pair the inverse unit factors pair by their value on $-1$ and the unramified factors cancel. At an unramified inert place the relative sign uses the conductor parity and the value on a trace-zero generator, which has square rational; the odd-order wild character is trivial there. At any old ramified place above $3$ the same square argument applies, and at inert old places a rational uniformizer has trivial value. We only use a positive orbit. See also the [prescribed-angle first-layer calculation](2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md) for the tame local convention.

The order of $\theta$ divides $p-\chi_K(p)$ and is prime to $p$. The Galois group over the field of the fixed CM character values and of $\theta$ is transitive on the primitive $\xi$: the former values lie in $K$ and the cyclotomic compositum of conductor prime to $p$ is disjoint from $\mathbf Q(\mu_{p^n})$. Thus vanishing of one of these critical values implies vanishing of them all, by the critical-value algebraicity and Galois equivariance used in the fixed-layer theorem (Haijun Jia, *On L-functions of Hecke characters and anticyclotomic towers*, 2026, [§§2–3](https://arxiv.org/pdf/2412.05867)). We need no nonvanishing theorem for varying primes as an input.

Let $S_0$ be the rational primes of the actual fixed bad support and $p$; omit the prime ideals over them. Write $\mathfrak D_y$ for the squarefree product of the remaining prime ideals of norm at most $y$. Multiply the folded formula by the Möbius polynomial with coefficients $\mu_K(\mathfrak d)\psi(\mathfrak d)\theta(\mathfrak d)\xi(\mathfrak d)/N\mathfrak d$ on $\mathfrak d\mid\mathfrak D_y$, $N\mathfrak d\le X$. By primitive wild orthogonality the resulting average is
$$
  2\left(\frac p{p-1}T(H_n)-\frac1{p-1}T(H_{n-1})\right),
\quad
 T(H)=\sum_{\mathfrak b\in H}
   \frac{\psi(\mathfrak b)\theta(\mathfrak b)}{N\mathfrak b}
   \sum_{\substack{\mathfrak d\mid(\mathfrak b,\mathfrak D_y)\\N\mathfrak d\le X}}
   \mu_K(\mathfrak d)\exp\!\left(-\frac{c_\psi N\mathfrak b}{QN\mathfrak d}\right).
                                                                    \tag{2}
$$
Here $H_j$ is the kernel of the map to $\Gamma_p/p^j$, the omitted primes are understood, and $c_\psi=2\pi/\sqrt{|D_K|N\mathfrak f_\psi}$. In particular the second term keeps $Q$, not $Q/p$, in its exponential. Every ideal in the sum is uniquely $(k)\alpha$ with $k\ge1$ rational integral and $\alpha$ primitive. The factor on $(k)$ in the outer coefficient is $\chi_K(k)/k$; the tame phase depends only on $\alpha$ and equals one on the scalar term. The proof will be uniform even in these phases.

## A product count with the full projective multiplicity

A coset of $H_n$ or $H_{n-1}$ occupies at most $p+1$ projective directions modulo $Q'=Q$ or $Q'=Q/p$, respectively. For primitive ideals, choose generators in a fixed unit sector. Two distinct such generators on the same modular direction have nonzero determinant divisible by $Q'$ in the integral lattice basis. Thus the number of primitive ideals of norm at most $T$ in one coset is
$$
                \ll \min(T,\ p(1+T/Q')).                             \tag{3}
$$
Indeed directions of distinct representatives in the real sector are separated by $\gg Q'/T$; the first bound is the full lattice count. This bound holds also for products lying in a single power coset, **without requiring uniqueness in each direction**.

For the rest of this section take $Q'=Q$. For $z=y$ or $z=bP^2$ with $0<b<1$ fixed, call an ideal $z$-rough when every prime factor has norm greater than $z$. With $\tau_K$ the ideal divisor function, uniformly in a translate of $H_n$,
$$
 \sum_{\substack{1<N\beta\le X\\\beta\ {\rm primitive},\ z\text{-rough}\\
                       \beta\ \text{in the translate}}}
 \frac{\tau_K(\beta)}{\sqrt{N\beta}}
       \ll \exp(D_z)-1,\qquad
 D_z=C\frac{P}{\log z}\,z^{-1/5}.                                    \tag{4}
$$
Partition into the short bins $z^{i/8}\le N\beta<z^{(i+1)/8}$, $i\ge8$. Set $j=\lfloor i/8\rfloor$, $V=(i+1)\log z/8$ and $k=\lfloor 4P/V\rfloor$. The number of prime factors counted with multiplicity is at most $j$, since $(i+1)/8\le j+1$ and the upper end is open. In a nonempty bin $V\le aP+(\log z)/8$. If the bin has $B$ ideals, selecting one side of every split prime pair retains at least $2^{-j}B$ of them for some selection, by expectation. Primitive ideals here have no inert factors or factors at $3$. All ordered products of $k$ retained ideals are primitive and have norm at most $p^4$. By (3) there are $O(p)$ products. Each has at most $kj$ prime factors, hence at most $k^{kj}$ ordered factorizations, by assigning labelled occurrences to the factors. This gives $B\le(2k)^j(C'p)^{1/k}$.

For large $p$ we have $k\le4P/(j\log z)$ and
$$
 \frac{P}{k}\le\frac V{4-V/P}
           \le\frac3{10}\frac i8\log z,
$$
because $(i+1)/i\le9/8$ and $V/P\le1/16+o(1)$. Multiplying the bound for $B$ by $2^j z^{-i/16}$ gives at most $(D_z/j)^j$ after increasing $C$. There are at most eight bins for each $j$, and $j!\le j^j$. This proves (4). In particular $D_y\ll P^{-1}/\log P$ while $D_{bP^2}=O_b(P^{3/5}/\log P)=o(P/\log P)$.

We next need a bound with **no roughness assumption**. For a dyadic shell $T\le N\alpha<2T$ with $p^{1/32}\le T\le p^{9/4}$, set $t=\log T/P$ and $k=\lceil 5/(2t)\rceil$. Then $k\le80$ and
$$
                   5/2\le kt\le 5/2+t\le19/4.
$$
The same choice of split sides retains a proportion $p^{-o(1)}$: the number of distinct prime factors of an ideal of norm at most $2p^{9/4}$ is $o(P)$, for instance by the factorial bound on their product, with at most two primes above each rational prime. Unlike the previous argument this count uses distinct primes, sufficient for the orientation choice. With $k$ bounded, the number of ordered factorizations of a product is at most $\tau_K(\text{product})^k=p^{o(1)}$, by the fixed divisor bound. Its norm is at most $(2T)^k$. If the shell has $B$ primitive ideals in the given coset, (3) gives
$$
 B^k\le p^{1+\max(0,kt-4)+o(1)}.
$$
This is the step where allowing several products on a single modular direction is useful. On the entire indicated interval
$$
   kt/2-1-\max(0,kt-4)\ge1/4 .
$$
It follows, including the divisor weights, that
$$
 \sum_{\substack{T\le N\alpha<2T\\\alpha\ {\rm primitive\ in\ the\ coset}}}
             \frac{\tau_K(\alpha)}{\sqrt{N\alpha}}
                 \le p^{-1/320+o(1)} .                               \tag{5}
$$
All constants so far are independent of $n$.

## Uniform treatment of the high weights and the shallow subtraction

Truncate (2) at $N\mathfrak b\le M=QX(\log Q)^2$. The omitted contribution is smaller than every fixed inverse power of $Q$ uniformly: before regrouping $N\mathfrak a>Q(\log Q)^2$, where $\mathfrak a=\mathfrak b/\mathfrak d$, and the exponential absorbs the polynomial bounds for the two ideal sums. For each primitive $\alpha$ separate $\mathfrak d=\mathfrak d_1\mathfrak d_2$, $\mathfrak d_1=(\mathfrak d,\alpha)$. There are at most $\tau_K(\alpha)$ choices for the first factor. The second imposes precisely $k_0\mid k$ where $k_0$ is the squarefree product of its underlying rational primes. There are at most $3^{\omega(k_0)}$ second factors for each such integer, allowing either or both sides of a split prime. The bound $N\mathfrak d\le X$ can be retained in the choice of $\mathfrak d$ and then discarded in absolute upper bounds.

For **every interval** of $k>K_0\ge1$ the scalar sum with the exponential in (2), at fixed $\alpha,\mathfrak d$, is
$$
 \ll \min(K_0^{-1},k_0^{-1})
      \le K_0^{-u} k_0^{-1+u},\qquad u=1/\log y.                     \tag{6}
$$
For an unrestricted lower endpoint use just $O(1/k_0)$. Indeed $\chi_K(k)1_{(k,S_0)=1}$ has bounded interval sums uniformly in $p$, by a fixed periodic character sum followed by subtraction of the multiples of $p$. Factor out $k_0$ and apply Abel summation to the decreasing harmonic-exponential weight. The sum of $3^{\omega(k_0)}k_0^{-1+u}$ over possible squarefree $k_0$ is $O((\log y)^C)$ by the Euler product and $\ell^u\le e$ for $\ell\le y$. This avoids a factor $\log Q$ even when $n$ is unbounded.

Consequently any specified range of primitive norms in either term of (2) costs at most $(\log y)^C$ times the sum of $\tau_K(\alpha)/\sqrt{N\alpha}$ in that range, for any interval cutoffs on the scalar sum. For the shallow term, including its factor $1/(p-1)$, use (3) with $Q'=Q/p$ and $\tau_K(\alpha)\ll_\delta(N\alpha)^\delta$, $\delta=1/100$. Below $p$ use the full lattice count, above $p$ sum the two geometric series from (3). This gives
$$
 \frac{|T(H_{n-1})|}{p-1}
 \ll (\log y)^C\left(p^{-1/2+\delta}+
                       \frac{pM^{1/2+\delta}}{Q}\right)+O(Q^{-2})
        \ll p^{-c}
$$
for some absolute $c>0$, since $Q\ge p^4$. In the main kernel restrict the following high-weight estimates to $N\mathfrak b>X$. The part with $N\alpha>p^{9/4}$ costs
$$
  \ll(\log y)^C p\left(p^{(9/4)(-1/2+\delta)}
                         +\frac{M^{1/2+\delta}}{Q}\right)
        \ll p^{-c'}
$$
for an absolute $c'>0$. In these bounds $(\log Q)^{1+2\delta}$ in the growing endpoint term is absorbed by the strictly negative power of $Q$, uniformly for $Q\ge p^4$. The intervening range $p^{1/32}<N\alpha\le p^{9/4}$ is $O(p^{-1/400})$ by (5), summing $O(P)$ shells starting at $p^{1/32}$ and allowing a partial final shell.

There remains the part $N\alpha\le\sqrt X$ and $N\mathfrak b>X$ in the main kernel. Here $k>(X/N\alpha)^{1/2}\ge X^{1/4}$. By (6) its cost is at most
$$
 X^{-1/(4\log y)}(\log y)^C
 \sum_{\substack{N\alpha\le\sqrt X\\\alpha\ {\rm primitive},\ \alpha\in H_n}}
                     \frac{\tau_K(\alpha)}{\sqrt{N\alpha}} .
$$
Take $z=bP^2$ and separate the $z$-smooth part of $\alpha$. Its unrestricted divisor-weighted Euler product has logarithm $\ll_K\sqrt z/\log z$ by the prime upper bound and partial summation. For each fixed smooth part the remaining rough part is in one translate, so (4) bounds its sum including the identity by $O(\exp(D_z))$. The total logarithmic bound, including the saving from (6), is therefore
$$
  -\frac{aP}{40\log P}+C_K\sqrt b\,\frac{P}{\log P}
                        +o_b(P/\log P).
$$
Fix $b$ sufficiently small. This part is $O(\exp(-c''P/\log P))$.

## The nonzero main term and the original depth

For $N\mathfrak b\le X$ in $T(H_n)$ replace the exponential by one. The error is $O(X^{3/2+o(1)}/Q)$. Möbius inversion leaves just the ideals prime to $\mathfrak D_y$. Let $S$ be $S_0$ together with the rational primes under $\mathfrak D_y$. The contribution of $\alpha=1$ is
$$
 \sum_{k\le\sqrt X,\ (k,S)=1}\frac{\chi_K(k)}k
 =C_{y,p}+O(X^{-1/(2\log y)}(\log y)^C),\qquad
 C_{y,p}=L(1,\chi_K)\prod_{\ell\in S}(1-\chi_K(\ell)/\ell)
              \gg 1/\log y .
$$
Indeed inclusion-exclusion on the extra rational primes and (6) without the exponential give this truncation bound. Positivity and the lower bound follow from $L(1,\chi_K)>0$ and Mertens' product estimate. For each remaining primitive $\alpha$ the scalar partial sum costs at most $(\log y)^C$ by the same inclusion-exclusion, now without a tail saving. Such $\alpha$ are $y$-rough. Their total cost is $O((\log y)^C(\exp(D_y)-1))=o(C_{y,p})$ by (4). Thus (2) equals $2C_{y,p}(1+o(1))$, with all estimates uniform in $n\ge3$ and in the allowed tame phases. Some primitive wild member is nonzero. Transitivity proves (1).

For $\theta=1$ the bottom signs are positive, the split sign stays positive, and the inert sign is positive for odd $n$. Apply (1) at $n=3$ in the original physical transfer of the fixed-layer theorem: in the inert case the true signed ratio has unit reference and the stated nonzero value at primitive $p^3$ characters; in the ordinary case the same is true after the unit change of generator in the integral moment comparison. For either measure, vanishing of all masses modulo $p^3$ would kill every such Fourier value. Therefore the first mass-or-first-moment layer $h$ is at most three. In particular the full-size native upper bound of the [simultaneous parent theorem](2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md), in the infinite usual-primary case, is at most
$$
                   p^2(1+v_p L)+p+1 .
$$
Here we merely used at least one active parent and $v_p((p^2)!)=p+1$. Non-native ideals may be tested on the native subgrid with multiplier $(p-\chi_K(p))/\gcd(L,p-\chi_K(p))$, a $p$-unit. This quantitative improvement does not bound the number of primes contributing to the ideal sharply enough, and neither $h=1$ nor a nonzero central first derivative follows.
