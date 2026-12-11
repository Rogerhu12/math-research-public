# R2143 — A primitive relative class-number bound for the entire original primary corank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-primitive-relative-class-number-bound-for-the-entire-original-primary-corank.md)。以下保留全部证明正文。

# A primitive relative class-number bound for the entire original primary corank

Put $E:y^2=x^3+225,\ K=\mathbf Q(\sqrt{-3}),\ F=K(E[\pi]),\ \Delta=\operatorname{Gal}(F/K),\ n=p-1,\ s=\operatorname{rad}(n),\ t=\varphi(n)$, for large ordinary $p$ and either prime $\pi$ above $p$. For $d\mid s$ let $C_d$ be the subgroup of order $d$, $F_d=F^{C_d}$, and $A_d^{\rm st}$ the subgroup of $\mathrm{Cl}(F)$ of classes represented by fractional ideals fixed by $C_d$. Then
$$
 H_{\rm st}=\prod_{d\mid s}|A_d^{\rm st}|^{\mu(d)}\in\mathbf Z_{>0}.
$$
Its $p$-valuation is the sum of the full lengths of all faithful character components in $\mathrm{Cl}(F)_p$. In particular, write $h_p=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$, $r_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$, and let $d_1$ be the codimension of the rational finite Selmer localization in the one-dimensional local Kummer line at $p$. Then
$$
 1+r_p\le 1+h_p+d_1\le v_p H_{\rm st}\le
 \frac t2+\frac{t}{2\log p}\sum_{q\mid n}\frac{\log q}{q-1}
                 +O_E(t/\log p).                                         \tag{1}
$$
Here and below $q$ indexes rational primes. In the proof the strong ambiguity formula absorbs all the norm-unit indices into one Euclidean covolume. The relative contributions of the ramification indices at all old places are at most one.

## The integer and its unit factors

Localize the groups at a prime $\ell$. For $d$ prime to $\ell$, strong ambiguity agrees with invariance on the $\ell$-group, by averaging ideal representatives. More generally, if $\ell\mid s$ and $(d,\ell)=1$, the $\ell$-part of $A_{\ell d}^{\rm st}$ is the $C_d$-invariant subgroup of the $\ell$-part of $A_\ell^{\rm st}$. For a $C_d$-fixed $\ell$-primary class with a $C_\ell$-fixed representative $I$, the product of the $C_d$-conjugates of $I$ is $C_{\ell d}$-fixed and represents the $d$-th power of the class. An integer inverse to $d$ modulo the order of the class recovers an invariant representative for the class itself. Thus, after taking the commuting nontrivial projectors for all $C_q$ with $q\ne\ell$, the Möbius product on the $\ell$-part is the order of the selected module if $\ell\nmid s$; for $\ell\mid s$ it is its index over the selected submodule of $A_\ell^{\rm st}$. Both are integers. For $\ell=p$ this is exactly the faithful packet, with the faithful character $\psi$ of the one-sided CM representation among its constituents. For the finite-level lower bound, the rational $p$-Selmer group has dimension $2+h_p$ on this rank-two curve. Its kernel at $p$ has dimension $1+h_p+d_1$: at a retained $p$ the local Kummer line has dimension one, since the rational point of order three and the Hasse bound rule out $p$-torsion in $E(\mathbf F_p)$. Restriction to $K$ is injective by degree two. Projection to $E[\pi]$ is still injective on these rational classes because conjugation exchanges the two CM components. Restriction on this component to $F$ is injective by $[F:K]=p-1$. The image consists of homomorphisms, everywhere unramified: the original classes vanish at $p$, vanish at the fixed old bad places after omitting the finitely many primes dividing their local $p$-completion orders there, and are unramified at all other finite places by good reduction. The resulting maps on $\mathrm{Cl}(F)/p$ are $\Delta$-equivariant with values in $E[\pi]$. This proves the lower bound for the full finite layer, including classes without compatible lifts to all higher levels. It strengthens the corank lower bound in [the single division-field theorem](../notes/2026-12-11-an-infinite-hilbert-class-field-tower-over-either-single-ordinary-division-field.md).

Write $U_L=\mathcal O_L^\times$, $N_d=N_{F/F_d}$, $e_d=\prod_{v\ {\rm finite}} e_v(F/F_d)$ with one factor per place of $F_d$, and $w'_d=|\mu(F_d)\cap N_d U_F|$. The cyclic strong ambiguous class formula is
$$
            |A_d^{\rm st}|=h(F_d)e_d/(d[U_{F_d}:N_d U_F]).
$$
One direct verification takes the index of the extended ideal group of $F_d$ in $I_F^{C_d}$, which is $e_d$, and divides by $|P_F^{C_d}/P_{F_d}|=|H^1(C_d,U_F)|$, by Hilbert 90. The unit Herbrand quotient in this totally imaginary extension is $1/d$. Indeed the torsion has quotient one, and the rational logarithmic unit representation as a $C_d$-module is $n/d$ copies of the regular representation minus one trivial representation. Commensurable lattices have the same Herbrand quotient. This gives $|H^1(C_d,U_F)|=d[U_{F_d}:N_d U_F]$.

Use $(2\log|\sigma u|)_\sigma$ at the $n$ complex places to define the Euclidean lattice $\Lambda$ of units of $F$, and write $P_d=N_d/d$ for orthogonal averaging on its real span. With $N=n/d,\ k=N-1$, the logarithms of norms embedded in $\mathbf R^n$ have covolume $d^k\operatorname{covol}(P_d\Lambda)$. The covolume for the embedded subfield units is $d^{k/2}\sqrt N\,\operatorname{Reg}(F_d)$. The logarithmic index must be multiplied by $|\mu(F_d)|/w'_d$ to obtain the index on the units. Thus the analytic and strong ambiguous formulas together give
$$
 |A_d^{\rm st}|=
 \frac{w'_d e_d\sqrt n\,d^{-n/(2d)-1}}
      {(2\pi)^{n/d}\operatorname{covol}(P_d\Lambda)}
     |D_{F_d}|^{1/2}\operatorname*{res}_{z=1}\zeta_{F_d}(z).              \tag{2}
$$

## Exact cancellation of projected lattices

For $T$ a subset of the primes dividing $s$, set $V_T=\bigcap_{q\in T}\ker P_q$. If $d\mid s$ has no prime in $T$, then
$$
                     P_d(\Lambda\cap V_T)=P_d\Lambda\cap V_T.             \tag{3}
$$
In fact for $x=P_d y\in V_T$, $dx$ lies in $\Lambda\cap V_T$ and is fixed by $C_d$. Also $\prod_{q\in T}(q-N_q)y$ lies in $\Lambda\cap V_T$ and its projection is $(\prod_{q\in T}q)x$. The two integer multipliers are coprime. For an orthogonal rational projection $P$ and any lattice $L$, the covolumes of $L\cap\ker P$ and $PL$ multiply to that of $L$. This follows by taking a basis of the kernel and lifting a basis of the projected lattice; the determinant in orthogonal coordinates is block triangular. Apply this identity to $P_q$ on $P_d(\Lambda\cap V_T)$ and use (3). Pairing the terms indexed by $d$ and $dq$, one prime after another, gives the exact positive identity
$$
 \prod_{d\mid s}\operatorname{covol}(P_d\Lambda)^{\mu(d)}
   =\operatorname{covol}\left(\Lambda\cap\bigcap_{q\mid s}\ker P_q\right)
   =D_* .                                                                 \tag{4}
$$
The primitive subspace dimension is $t$, by the regular character decomposition of the complex places.

Every nontorsion unit in these fields has absolute logarithmic height at least a positive constant $c_K$, since the entire family lies in $K^{\rm ab}$. This is the case of relative degree one in the theorem of Amoroso and Zannier. Consequently any nonzero log vector has Euclidean norm at least $4c_K\sqrt n$: its $\ell^1$-norm is $4n h(u)$. The radius-$2c_K\sqrt n$ ball injects modulo the primitive lattice up to its boundary, and its inscribed cube gives
$$
                              D_*\ge(4c_K\sqrt{n/t})^t.                    \tag{5}
$$
[Amoroso–Zannier, Annali SNS Pisa 29 (2000), 711–727](https://numdam.org/item/ASNSP_2000_4_29_3_711_0/)

## Each local ramification factor and the cyclotomic discriminant factor

For a finite place $v$ of $K$ let $D$ and $e$ denote the orders of its decomposition and inertia groups in $\Delta$. The number of places above $v$ in $F_d$ is $n/\operatorname{lcm}(D,d)$, and the inertia order over each in $F/F_d$ is $\gcd(e,d)$. The log contribution at $v$ of $\prod e_d^{\mu(d)}$ is therefore
$$
 -\frac nD\sum_{q\mid e}(\log q)
       \prod_{\substack{\ell\mid s\\\ell\ne q}}
             \left(1-\frac{\gcd(D,\ell)}{\ell}\right)\le0.                \tag{6}
$$
Indeed expand $\log\gcd(e,d)=\sum_{q\mid(e,d)}\log q$, use $q\mid D$, and factor the remaining squarefree sum. In particular the contribution vanishes whenever $D$ has at least two distinct prime divisors, including at the unique totally ramified prime $\pi$. This applies equally to the two old cubic inertia places, with their actual decomposition orders.

The root-of-unity orders $|\mu(F_d)|$ are uniformly bounded, hence so are $w'_d$. To see this, $F/K$ is unramified at the conjugate of $\pi$, ruling out $\mu_p$. Outside $2,3,5,p$ it is unramified, while at the old primes it has bounded inertia from potential good reduction. The local ramification degrees required for roots of growing prime-power order exclude unbounded orders at the old primes as well. Thus $\sum\mu(d)\log w'_d=O_E(2^{\omega(n)})=O_E(t)$.

In the scalar factor of (2), the $\sqrt n$ cancels in the Möbius product, as does $d^{-1}$, since $s$ has the two prime divisors 2 and 3. Direct logarithmic differentiation of the finite Euler product gives
$$
 \prod_{d\mid s}\left(d^{-n/(2d)}\right)^{\mu(d)}
   =\prod_{q\mid n} q^{t/(2(q-1))}.
$$
Its square equals $n^t/|\operatorname{disc}\mathbf Q(\zeta_n)|$. By abelian conductor-discriminant, $\prod |D_{F_d}|^{\mu(d)}$ is $|D_K|^t$ times the product of the Hecke conductor norms of the $t$ faithful characters of $\Delta$. Every such conductor is bounded by a fixed ideal times $\pi$, and contains $\pi$ to exponent one. Indeed the connected inertia is all of $\Delta$, the other prime above $p$ is unramified, and the finitely many old inertia conductors are bounded independently of $p$. For the last statement fix one local extension of good reduction at each old place. The Tate-module action factors on old inertia through the corresponding fixed finite quotient. Artin factorization likewise gives
$$
 \prod_{d\mid s}(\operatorname*{res}_{z=1}\zeta_{F_d}(z))^{\mu(d)}
                    =\prod_{\chi\ {\rm faithful}} L(1,\chi),              \tag{7}
$$
with the trivial character cancelling.

## A second moment for the actual one-sided ray characters

The faithful characters in (7) all have the same primitive Hecke conductor $\mathfrak m$, the conductor of $F/K$, since they are injective on $\Delta$. Write $X=p$, so $N\mathfrak m\asymp_E X$. For each faithful $\chi$ there is a uniform truncation
$$
 L(1,\chi)=\sum_{\substack{N\mathfrak a\le X\$\mathfrak a,\mathfrak m)=1}}
               \frac{\chi(\mathfrak a)}{N\mathfrak a}+O_E(1).             \tag{8}
$$
To prove this, use the class number one of the Eisenstein integers to sum on generators and divide by six. The nontrivial finite multiplicative character modulo $\mathfrak m$ has complete sum zero after extension by zero. Its ideal partial sum up to $x$ is $O_K(\sqrt{xN\mathfrak m}+N\mathfrak m)$: the lattice $\mathfrak m$ is a rotated, rescaled Eisenstein lattice, and only fundamental cells meeting the boundary of the radius-$\sqrt x$ disk contribute. The number of lattice points in this boundary strip has the indicated bound. Partial summation from $X$ gives (8).

For this elliptic division field, any fixed Artin value $g\in\Delta$ occurs at only $O_E(1)$ ideals of norm at most $X$ prime to $\mathfrak m$. Indeed the CM character attached to $E[\pi]$ is the reduction of the one-sided Hecke character; its value at $(\alpha)$ is $\varepsilon_\alpha\alpha\bmod\pi$, with $\varepsilon_\alpha\in\mathcal O_K^\times=\mu_6$, in the arithmetic Frobenius convention. The complex conjugate choice of embedding gives the identical argument on the other side. Thus the Eisenstein integer generators with the prescribed value occur in at most six residue classes modulo the planar lattice $\pi\mathcal O_K$, of mesh comparable to $\sqrt p$. Only boundedly many points of each class meet the radius-$\sqrt p$ disk. This uses the actual CM quotient of the ray group.

Sum the squared absolute value of the finite Dirichlet polynomial in (8) over *all* characters of $\Delta$, always omitting the ideals not prime to the one common modulus. Orthogonality gives $n$ times the sum over $g$ of the squared total coefficient over the corresponding ideals. By the bounded multiplicity, this is at most $C_E n\sum_{\mathfrak a}(N\mathfrak a)^{-2}\ll_E n$. Discard the other characters and use the pointwise tail bound in (8). The arithmetic-geometric mean inequality now gives
$$
          \prod_{\chi\ {\rm faithful}} |L(1,\chi)|
                              \le (C_E\sqrt{n/t})^t.                       \tag{9}
$$
The factor $(n/t)^{t/2}$ cancels exactly with the lower bound for the single covolume in (5). Combining (2), (4), (6), (7) and (9) proves (1).

## Consequences for the fixed curve and the faithful packet

Since $\sum_{q\mid n}\log q/(q-1)\ll\log\log(3n)$, the upper bound is $(1/2+O_E(\log\log p/\log p))\varphi(p-1)$. For the displayed elementary prime estimate, split at $\log(3n)$, apply Mertens' prime sum estimate below it, and use $\sum_{q\mid n}\log q\le\log n$ above it. At the ordinary primes $6\mid n$, so $r_p\le(1/6+o(1))p$. Given $\epsilon>0$, take a fixed squarefree multiple $a$ of 6 with $\prod_{q\mid a}(1-1/q)<2\epsilon$. On the positive-density progression $p\equiv1\bmod a$, all sufficiently large primes satisfy $r_p\le\epsilon p$. In particular $r_p/p$ has lower limit zero.

Inside each individual $F$, at least $(1/2-o(1))t$ faithful components of its ordinary $p$-class group vanish entirely. At most $(1/6+o(1))t$ can have residual dimension three or more, which is the rank required by R2139 at the distinguished character when $r_p>0$. The full $p$-rank $h_p$ is even here: the finite nondivisible quotient has alternating nondegenerate Cassels–Tate pairing for odd $p$, and the divisible corank is even by the parity theorem for this rank-two curve. Consequently a distinguished component of dimension at most two forces $\Sha(E/\mathbf Q)[p^\infty]=0$. The theorem bounds the sum over these characters. Establishing the vanishing of $r_p$ at infinitely many primes still requires control of the distinguished character selected by the original curve.
