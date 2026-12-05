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

## Isometry at the finite places

Write $c_{0,j}=b_{0,j}$ and $c_{1,j}=5^{-3j}b_{1,j}$, so that these are the coefficients of the two rational functions $g_0$ and $g_1\circ\phi$ on $E_0$. For $p\ne2,5$ the change of rows
$$
 (c_{0,j},c_{1,j})\longmapsto
 (c_{0,j}+c_{1,j}/\sqrt5,\ c_{0,j}-c_{1,j}/\sqrt5)
$$
and its inverse have integral entries at every place over $p$. Thus the minimum of the two valuations is preserved. When five is a nonsquare modulo $p$, **either output separately** has valuation $\min(v_p(c_{0,j}),v_p(c_{1,j}))$. After division by the minimum power of $p$, linear independence of $1,1/\sqrt5$ in $\mathbf F_{p^2}$ proves this directly. When five is a square, taking both places of $\mathbf Q(\sqrt5)$ for one output gives the same minimum.

There is also an isometry for values of the synchronized unit Mellin functions. Put $\Phi_0=g_0$, $\Phi_1=g_1\circ\phi$. Both are rational on $E_0$. Therefore in the common coordinate $\delta_0$, arithmetic Frobenius transforms **both** $M_i(s)$ by the factor $\langle\bar\pi_0^{-1}\rangle^s$, for $s\in\mathbf Z_p$: conjugation sends $\delta_0$ to $\delta_0\circ[\bar\pi_0^{-1}]$ and sends neither $\Phi_i$ to a different function. The two values, if nonzero, have ratio in the Frobenius-fixed field $\mathbf Q_p$. The preceding row change consequently gives the same minimum-valuation conclusion for $M_0(s),M_1(s)$ and the two signed transforms, including the separate equality for either sign when five is a nonsquare. In particular at such a prime the order at the origin of either signed transform is the smaller of the two original orders. To see the latter assertion directly, Frobenius exchanges the two signed transforms up to the displayed analytic unit, so their orders agree; the invertible row change preserves the minimum order. The convention for a zero value or zero series is valuation or order $+\infty$.

## A common rational two-row determinant

For distinct $1\le a,k\le4$ and $n\ge1$ put
$$
 d_{a,k}(n)=c_{0,an}c_{1,kn}-c_{0,kn}c_{1,an}\in\mathbf Q.
$$
At $e=p-1$, $h=e/6$, assume both original usual primary groups are infinite. Write $J_{i,j}=\int_{\mathbf Z_p^\times}(\log_p x)^j\,d\mu_i(x)$. The integral measure gives $J_{i,j}\in p^j I$ and the order-four assertion gives $J_{i,j}=0$ for $j<4$. Hence for each $l=a,k$,
$$
 M_i(le)\equiv (le)^4J_{i,4}/4!\pmod {p^5}.
$$
For large $p$ the remaining terms have valuation at least five since $v_p(j! )$ is zero for $5\le j<p$ and $j-v_p(j!)\ge5$ for $j\ge p$. All entries of the two-by-two $M$-matrix belong to $p^4I$; after dividing by $p^4$ its two columns are proportional modulo $p$. Its determinant therefore lies in $p^9 I$.

Put $U_{i,l}=\Omega_{p,0}^{le}(le)!\,c_{i,lh}$. The unit-disk computation above gives $M_i(le)=(1-\pi_i^{le+1}/p)U_{i,l}$; the shared period follows from $\Omega_{p,1}=\Omega_{p,0}/\sqrt5$. The Euler factors equal one modulo $p^{le}$ and $U_{i,l}\in p^4I$. Thus the determinant of the $U$-matrix still lies in $p^9I$, by expanding its two products. Its characteristic-zero determinant is exactly $\Omega_{p,0}^{(a+k)e}(ae)!(ke)!\,d_{a,k}(h)$. Consequently
$$
 v_p(d_{a,k}(h))\ge 9-(a-1)-(k-1)=11-a-k .
$$
With only the unconditional order at least two from rational rank two, $M_i(le)\equiv (le)^2J_{i,2}/2\bmod p^3$, and the same argument with $5$ in place of $9$ gives $v_p(d_{a,k}(h))\ge7-a-k$.

## Archimedean separation of the same two rows

Set $\Lambda=(f/\Omega_0)^6\in\mathbf R^\times$ and $L_\pm(n)=[w_0^{6n}]G_\pm$. The class $1$ modulo $\mu_6$ supplies the unique nearest orbit for $L_+$ with a nonzero coefficient, so $L_+(n)/\Lambda^n$ tends to a nonzero real constant. The nearest allowed norm in $L_-$ is $13$. Indeed the nonzero Eisenstein norms below $13$ are $1,3,4,7,9,12$, and among these only $1,4$ are prime to $315$, with quadratic character $+1$ at five. The norm $13$ splits and has character $-1$, giving two distinct conjugate orbits represented by $\delta,\bar\delta$. For example $\delta=4+\omega$ has norm $13$. The reality of the contributions can be seen without choosing an angular sign convention. The constant $\lambda/\Omega_0$ is real, since $\lambda/\bar\lambda=u^{-1}$, and $\chi_0(\bar\delta)=\overline{\chi_0(\delta)}$. The coefficient formula for the two leading orbits consequently gives fixed real phases $A,\theta$, a nonzero real $C$, and $0<r<1$ such that
$$
 \frac{L_-(n)}{\Lambda^n}
     =C\,13^{-3n}\bigl(\cos(A+n\theta)+O(r^n)\bigr).
$$
One may take $A=\arg(\chi_0(\delta)^{-1}/\delta)$ and $\theta=\arg(\delta^{-6})$. The other primitive norms are strictly larger; the indicated geometric error follows by absolute summability after extracting any one fixed positive coefficient weight. Moreover $\cos A\ne0$. If $\chi_0(\delta)^{-1}/\delta$ were purely imaginary, its inverse, a unit times $\delta$, would be a purely imaginary Eisenstein integer of norm $13$. Such an integer has the form $m\sqrt{-3}$ with $m\in\mathbf Z$ and norm $3m^2$.

The continuous functions $\cos(A+t),\cos(A+2t)$ have no common zero: a common zero would give $t\in\pi\mathbf Z$ and then $\cos A=0$. Their maximum absolute value therefore has a positive uniform lower bound on the circle. For each sufficiently large $n$, choose $a=1$ or $a=2$ having this lower bound at $t=n\theta$. Then $|L_-(an)/\Lambda^{an}|\gg 13^{-3an}$, whereas $|L_-(3n)/\Lambda^{3n}|\ll 13^{-9n}$. The determinant of the $L_\pm$ rows at $an,3n$ is $-2d_{a,3}(n)/\sqrt5$. The upper and lower estimates, together with the nonzero nearest coefficient of $L_+$, give for that choice of $a$
$$
 |d_{a,3}(n)|\asymp |\Lambda|^{(a+3)n}13^{-3an}.
$$
In particular at least one of the two indicated rational determinants is genuinely nonzero at every sufficiently large index, including $n=h$. The same expansion gives $5^{-3n}b_{1,n}/b_{0,n}=\sqrt5+O(13^{-3n})$. The estimates keep the two full original rows and their distinct factorials. The resulting pair of determinants varying with $h$ still requires a joint arithmetic height or divisibility argument to yield infinitely many successful primes.
