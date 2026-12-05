# A rank-two quadratic pair with complementary primitive CM pole sets

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Consider the two short models
$$
 E_0:y^2=x^3+1680,\qquad E_1:y^2=x^3+210000 .
$$
They have rational rank two and the same CM-character conductor. On $E_0$ over $\mathbf Q(\sqrt5)$ there are two conjugate functions $G_+,G_-$ whose simple poles partition the set of primitive points of that conductor into two equal sets. At every sufficiently large prime $p$ split in $K=\mathbf Q(\sqrt{-3})$, if **both whole usual** $\Sha(E_i/\mathbf Q)[p^\infty]$ are infinite, then each of the two corresponding unit-disk Mellin functions has a zero of order at least four at the origin. This includes the primes inert in $\mathbf Q(\sqrt5)$. The construction and a coefficient consequence follow.

## The two curves and the common ray

John Cremona's source tables give the following rows. Coordinates in the generator column are projective coordinates on the indicated minimal model $y^2+y=x^3+a_6$.

| Cremona label | $a_6$ | Mordell–Weil rank | Free generators | Atkin–Lehner eigenvalues at $3,5,7$ |
|---|---:|---:|---|---|
| 297675cs1 | 26 | 2 | $[4:9:1], [2:37:8]$ | $+,+,-$ |
| 297675bs1 | 3281 | 2 | $[25:137:1], [50:471:8]$ | $-,-,-$ |

The rank and free generators are the database fields R and GENS. The negative product of the three Atkin–Lehner eigenvalues gives functional-equation sign $+1$ in both cases. This uses the exact eigenvalue fields rather than a numerical leading derivative or a listed analytic order of $\Sha$. The coordinate change $x'=4x,\ y'=8y+4$ gives the two short equations above with respective generators $(16,76),(1,41)$ and $(100,1100),(25,475)$. [Data format](https://github.com/JohnCremona/ecdata/blob/master/docs/file-format.txt), [curves](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.290000-299999), [generators](https://github.com/JohnCremona/ecdata/blob/master/allgens/allgens.290000-299999), [eigenvalues](https://github.com/JohnCremona/ecdata/blob/master/aplist/aplist.290000-299999).

Write $\mathcal O=\mathbf Z[\omega]$ with $\omega^2+\omega+1=0$. All endomorphisms of these curves are defined over $K$ and the CM order is $\mathcal O$, since $[\omega]$ already acts. Let $\psi_i$ be the algebraic CM Hecke character normalized to infinity type $(1,0)$ with the same action of $\mathcal O$ on the two differentials. Its conductor $\mathfrak f_i$ satisfies $297675=3N\mathfrak f_i$ by the conductor-discriminant formula for induction of $\psi_i$ from $K$. It is invariant under conjugation since $\psi_i(\overline{\mathfrak a})=\overline{\psi_i(\mathfrak a)}$. Over a split rational prime the exponents at its two primes must therefore be equal; at an inert or ramified rational prime there is only one exponent to determine. The norm $315^2$ now gives $\mathfrak f_i=(315)$ for both (at $3$ the unique ramified prime has exponent four). Set $f=315$.

For $b$ prime to $f$ put $\chi_i(b)=\psi_i((b))/b$. This is the primitive character of $(\mathcal O/f)^\times$ with values in $\mu_6$ and $\chi_i(\epsilon)=\epsilon^{-1}$ on units. The normalized real isomorphism
$$
 \phi:E_0\longrightarrow E_1,\qquad (x,y)\longmapsto(5x,5\sqrt5\,y)
$$
changes by $[-1]$ under the nontrivial automorphism of $\mathbf Q(\sqrt5)$. Twisting the CM Tate representation therefore gives $\psi_1(\mathfrak a)=\eta(\mathfrak a)\psi_0(\mathfrak a)$ away from the conductors, with $\eta((b))=(Nb/5)$ the quadratic Dirichlet character pulled back by the norm. This proves the same equality on the whole conductor-unit group. There $\eta$ is nontrivial: five is inert in $K$, the norm $\mathbf F_{25}^\times\to\mathbf F_5^\times$ is onto, and the other components may be fixed by CRT. It is trivial on $\mu_6$.

## The normalized functions and every polar residue

Let $\varpi_i=dx/(2y)$, and choose Abel parameters $w_i$ and lattice generators $\Omega_i$ such that $\phi^*\varpi_1=\varpi_0/\sqrt5$ and $\Omega_1=\Omega_0/\sqrt5$. The lattice is $\Omega_i\mathcal O$. Put $T_i=\Omega_i/f\bmod\Omega_i\mathcal O$, $P_{i,b}=-[b]T_i$. Then $\phi(P_{0,b})=P_{1,b}$, $\overline{T_i}=[u]T_i$, with the same $u=\bar\Omega_i/\Omega_i\in\mu_6$. Choose $\lambda\in K^\times$ with $\lambda/\bar\lambda=u^{-1}$; for $u\ne-1$ take $1+u^{-1}$, and for $u=-1$ take $\sqrt{-3}$.

Let $g_i$ be the unique function regular at $O$, vanishing there, with precisely these simple poles and residues
$$
 \operatorname{Res}_{P_{i,b}}(g_i\varpi_i)=\lambda\chi_i(b)^{-1},
 \qquad b\in(\mathcal O/f)^\times .
$$
Existence follows from the sum of the residues being zero: on a genus-one curve the space of differentials with prescribed simple poles maps onto the hyperplane of residue vectors of sum zero, by Riemann–Roch and the residue theorem. The remaining constant in $g_i$ is fixed by its value at $O$. In particular no imprimitive point has been inserted.

For descent over $K$, the action on $T_i$ is by scalars $c$ in $\ker\chi_i$: at a good Frobenius from a prime $(a)$ the scalar is $\psi_i((a))=a\chi_i(a)$ and $\chi_i(a\chi_i(a))=1$. These Frobenii are dense in the finite division-field image. Conjugation permutes $P_{i,b}$ by $b\mapsto u\bar b$ and $\chi_i(\bar b)=\overline{\chi_i(b)}$. The choice of $\lambda$ therefore makes the residues conjugation-equivariant. Uniqueness gives $g_i\in\mathbf Q(E_i)$. It also gives $g_i([\epsilon]Z)=g_i(Z)$ for every $\epsilon\in\mu_6$, since the residues of the pullback differential acquire the factor $\epsilon$. In particular $g_1\circ\phi$ is defined over $\mathbf Q$ by its invariance under $[-1]$.

With the differential on $E_0$ the exact normalization is
$$
 G_\pm=g_0\ \pm\frac{g_1\circ\phi}{\sqrt5},\qquad
 \operatorname{Res}_{P_{0,b}}G_\pm\varpi_0
  =\lambda\chi_0(b)^{-1}\bigl(1\pm\eta((b))\bigr).
$$
The factor $1/\sqrt5$ is required by pullback of the invariant differential. Each surviving residue is nonzero, so each function has exactly half the primitive poles. The two functions are exchanged by conjugation over $\mathbf Q$. If $b_{i,j}=[w_i^{6j}]g_i$, then
$$
 [w_0^{6j}]G_\pm=b_{0,j}\ \pm 5^{-3j-1/2}b_{1,j}.
$$

## Ordinary transport of the two original Mellin functions

Take a sufficiently large good $p$ split in $K$, fix $\mathfrak p\mid p$, and put $I=\mathcal O_{\widehat{\mathbf Q_p^{\mathrm{nr}}}}$. Finite exclusions include primes dividing $6f\lambda\bar\lambda$ and fixed denominators of the functions and models. Let $\pi_i=\psi_i(\mathfrak p)$ be the connected CM generator and $\bar\pi_i=p/\pi_i$. Let $\delta_i:\widehat{\mathbf G}_m\to\widehat E_i$ be a formal isomorphism over $I$, with linear coefficient $\Omega_{p,i}$ in the Abel parameter. At an ordinary prime this is a unit. The integral series $g_i(\delta_i(T))$ is the Amice transform of a bounded $I$-valued measure $\mu_i$ on $\mathbf Z_p$. Define the unit Mellin function by
$$
 M_i(s)=\int_{\mathbf Z_p^\times}\langle x\rangle^s\,d\mu_i(x).
$$
Here $\langle x\rangle=x/\omega_p(x)$, with $\omega_p$ the actual Teichmüller character.

We check that $M_i$ retains the original Selmer order. At each positive $N$ divisible by $p-1$, set $n=N+1$. Directly expanding the simple poles on the lattice (equivalently differentiating the normalized zeta partial fractions as in [the pure fourth subsequence](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md)) gives
$$
 D_i^N g_i(O)=6\lambda N!(f/\Omega_i)^n L_{\mathfrak f}(\bar\psi_i^{\,n},n).
$$
Indeed a polar lift $\Omega_i a/f$ has residue $\lambda\chi_i(-a)^{-1}=-\lambda\chi_i(a)^{-1}$. Its contribution at $O$ is its negative residue divided by that lift to the power $N+1$. The sum over $\mu_6$ contributes six, and $n\equiv1\bmod6$ turns the sum of $\chi_i(a)^{-1}/a^n$ over unit orbits into the indicated Hecke series. These sums converge absolutely for $N\ge2$. The trace over the connected kernel satisfies
$$
 \sum_{A\in E_i[\pi_i]}g_i(Z+A)=\pi_i g_i([\pi_i]Z)+\text{constant}.
$$
Indeed every preimage of an old pole is a translate by that kernel of a unique old pole, and multiplying its conductor label by $\pi_i$ preserves the residue because $\chi_i(\pi_i)=1$. The two sides thus have the same simple principal parts. On Amice transforms, averaging over $T\mapsto\zeta(1+T)-1$ for $\zeta^p=1$ restricts a measure to $p\mathbf Z_p$. The trace identity after $N>0$ derivatives gives
$$
 M_i(N)=\Omega_{p,i}^N (1-\pi_i^{\,N+1}/p)D_i^N g_i(O).
$$
Consequently, in the notation of Coates–Liang–Sujatha, Proposition 2.4, (28),
$$
 M_i(s)=6\lambda f\,\Omega_{p,i}^{-1}\,\langle f\rangle^s
          H_{p,i}\big((1+p)^{1+s}-1\big).
$$
Both sides agree at all positive multiples of $p-1$, which are dense in $\mathbf Z_p$, and the multiplier is an analytic unit. A fixed change from the short differential to a minimal differential changes the matching period factors in the same identity. Formula (32) in the proof of their Theorem 2.1 gives divisibility at the shifted origin to at least the connected Selmer corank over $K$. For odd $p$ the $\mathfrak p$ and $\bar{\mathfrak p}$ summands over $K$ are interchanged by conjugation. Projection identifies their diagonal invariants with the connected summand, and restriction identifies the invariants with the usual Selmer group over $\mathbf Q$ (the extension degree is two and the local Kummer conditions descend). If the whole $\Sha(E_i/\mathbf Q)[p^\infty]$ is infinite, the usual Selmer corank is larger than two. By the $p$-parity theorem and sign $+1$ it is at least four. In particular $M_i$ then has a zero of order at least four, and (32), with its integral power-series quotient, yields $v_p(M_i(N))\ge4$.

For synchronization, $\sqrt5\in I^\times$ even when $(5/p)=-1$. Take $\delta_1=\phi\circ\delta_0$ over $I$, so $\Omega_{p,1}=\Omega_{p,0}/\sqrt5$. Any alternative choice differs by an automorphism $[a]$ of the multiplicative formal group with $a\in\mathbf Z_p^\times$. Indeed the group law in characteristic zero forces the automorphism to be $(1+T)^a-1$; reduction as an endomorphism of the height-one multiplicative group gives the same scalar in $\mathbf Z_p$. Such a change pushes the measure forward by $x\mapsto ax$ and multiplies its unit Mellin transform by $\langle a\rangle^s$. In Frobenius notation $b_i=\Omega_{p,i}^{-1}$ satisfies $\sigma b_i=\bar\pi_i b_i$: on reduction absolute Frobenius gives $\delta_i^\sigma\circ[p]=[\pi_i]\circ\delta_i$, and reduction is injective on multiplicative formal-group scalar endomorphisms. Our transported $b_1=\sqrt5 b_0$ has precisely this transformation since $\sigma(\sqrt5)=(5/p)\sqrt5$ and $\bar\pi_1=(5/p)\bar\pi_0$. The ratio of any two such frames is therefore a Frobenius-fixed unit, in $\mathbf Z_p^\times$.

In this common multiplicative coordinate the measure of $G_\pm$ is exactly $\mu_0\pm\mu_1/\sqrt5$, including after restriction to $\mathbf Z_p^\times$. If both original groups are infinite, its unit Mellin transform has order at least four in **every** chosen $I$ over an ordinary split prime of $K$. The coefficient implication also follows directly for $h=(p-1)/6$ and $1\le l\le4$:
$$
 v_{\mathfrak P}\big([w_0^{6lh}]G_\pm\big)\ \ge\ 5-l
 \qquad(\mathfrak P\mid p).
$$
Indeed the Euler factor and the periods above are units for $N=l(p-1)>0$, and $v_p((l(p-1))!)=l-1$ for large $p$. The two summands in the coefficient identity thus separately satisfy this bound. This argument requires no splitting condition on $5$ at $p$.

The CM analytic and one-variable Iwasawa inputs are J. Coates, Z. Liang and R. Sujatha, *Tate Safarevich groups of elliptic curves with complex multiplication* (2009), §2, (23)–(36), including the references there to the CM theory and the main conjecture. The parity input is T. Dokchitser and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Ann. of Math. 172 (2010), Theorem 1.4. [CLS primary text](https://arxiv.org/pdf/0901.3832), [Dokchitser–Dokchitser](https://annals.math.princeton.edu/2010/172-1/p11).

## Size of the surviving discrete support

Each primitive residue class of $\mathcal O/(315)$ has equal planar density. There are $315^2(1-1/3)(1-1/25)(1-1/7)^2=46656$ such classes, and each sign retains 23328. On the fourth subsequence the nodes are $x_\delta=(f/(\Omega_0\delta))^{24}$, one per retained primitive orbit modulo $\mu_6$, with nonzero weights. Equality of two nodes forces $\delta'/\delta\in\mu_{24}\cap K=\mu_6$. Thus both conjugate functions still give infinitely many nonzero principal Hankel minors by the elementary recurrence argument in the [pure subsequence note](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md).

More quantitatively, write the full-orbit count up to radius $R$ in the $\delta$-plane as $cR^2+O_f(R)$. For either sign this is $(c/2)R^2+O_f(R)$ by fixed-lattice-point counting. Thus the large-$j$ envelope of the ordered node moduli changes from $|f/\Omega_0|^{24}(c/j)^{12}(1+O_f(j^{-1/2}))$ to the same expression with $c/2$. In the elementary squared-Vandermonde upper bound using $|x_i-x_j|\le2|x_i|$ for $i<j$, this improves the logarithmic bound by $12(\log2)s(s-1)+O_f(s^{3/2})$ at size $s$. It applies at both real embeddings, which simply exchange the retained sets. This comparison is relative to the full primitive support at conductor $(315)$. The single-curve $E_{17}$ source has 1728 primitive points at its own conductor and a different period. No absolute improvement over that curve, positive global determinant budget, or infinitude of successful primes follows from the half-density calculation alone.
