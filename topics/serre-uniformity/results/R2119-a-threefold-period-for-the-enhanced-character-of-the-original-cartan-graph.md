# A threefold period for the enhanced character of the original Cartan graph

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and $H_J=1+h(J)$, with logarithmic Weil height. Take any nonempty set of attained nonsplit Cartan-normalizer levels $\ell^{a_\ell}$ of the same $E$, at distinct primes $\ell>37$ with the same actual quadratic quotient $K$. Write $D=|\operatorname{disc}K|$, $s=h_K$, $N=\gcd_{v_qJ<0}(-v_q J)$, with $N=0$ if $J$ is integral. Set
$$
 n=\prod_\ell \ell^{a_\ell},\qquad m=\prod_\ell\ell^{k_\ell},\qquad
 k_\ell=\max\{a_\ell,\min(2a_\ell,v_\ell(N))\},\qquad
 U=\prod_{\ell\mid n}\gcd(12,\ell+1).
$$
Use $v_\ell(0)=+\infty$. Then $n\mid m\mid n^2$. With effective absolute constants,
$$
 (nm)^{2/3}D^{1/6}
  \ll U\{s[H_J+\log(2nmUs)]+\sqrt D\,\log^2(2D)\}.                 \tag{1}
$$
For $s>1$, every $\epsilon>0$ has an effective constant such that
$$
               n^{2/3}m^{5/3}\ll_\epsilon H_JD^{5/6+\epsilon}.       \tag{2}
$$
These estimates hold for all rational invariants, with the actual pole orders in $m$. In particular an integral invariant satisfies $n^4\ll_\epsilon H_JD^{5/6+\epsilon}$ when $s>1$. If $s=1$, (1) gives $H_J\gg (nm)^{2/3}/U$ after an absolute adjustment, even for nonintegral $J$. At the shallow level $m=n$ this specializes to the existing threefold period estimate, including $H_J\gg\ell^{4/3}$ at one prime in all nine class-number-one fields.

For an original positive small-support integral point of [the untwisted zero-fiber theorem](R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md), let $p_0$ be its indicated exceptional prime, and take $n$ as above including $p_0$. For all sufficiently large $p_0$ one has $s>1$ and
$$
        n^4\ll_\epsilon p_0\log(2p_0)D^{5/6+\epsilon}.
                                                                    \tag{3}
$$
Thus $D\gg_\epsilon p_0^{18/5-\epsilon}$ with an effective constant under the stated zero-fiber/height hypothesis. The same effective exponent holds under just $s>1$, integral $J$, and $H_J\le C_0p_0\log(2p_0)$, with dependence on the specified $C_0$. The earlier [many-class trace estimate](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md) gives the stronger single-exponent discriminant consequence $D\gg_\epsilon n^{4-\epsilon}$ for integral $J$ and $s>1$ with a possibly ineffective constant. Equation (2) retains the original height and effective constants. No upper bound on the varying $D$ follows here.

## 1. The enhanced line on a global abelian surface

Let $H=K(j(\mathcal O_K))$ be the Hilbert class field and take a CM elliptic curve $A/H$ of this principal-lattice invariant at the chosen complex embedding. All its CM endomorphisms are defined over $H$. Fix the CM type by the structural action of $K$ on its tangent line. Denote by $\psi_\ell$ its character on $A[\ell^{k_\ell}]$, a free rank-one module over $\mathcal O_{K_\ell}/\ell^{k_\ell}$. For each $\ell$ write $O=\mathcal O_{K_\ell}$, with bar its nonidentity automorphism. Here $\ell$ is inert. In an integral lift of the properly oriented Cartan basis the action on $T_\ell E=O$ has the form
$$
                       z\longmapsto c_g z+b_g\bar z,\qquad
                       b_g\in \ell^{a_\ell}O \quad (g\in G_K).
$$
The [doubled-character theorem (1), (2), (4)](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md) shows $c_g\bmod\ell^{k_\ell}$ is a character $c_\ell$ with cyclotomic norm and $c_\ell^{12}((\alpha))=\alpha^{12}$ for all $\ell$-units of $K^\times$. Indeed, at a pole the off-coefficient correction in the diagonal character on inertia is divisible by $\ell^{v_\ell(-v_qJ)}$; hence it disappears at $k_\ell$, including at 2 and 3. All other primes outside $\ell$ are already unramified for its twelfth power. This covers the case $k_\ell=a_\ell$ by the actual-level comparison as well.

Consequently $c_\ell^{12}|_{G_H}=\psi_\ell^{12}$. To fix branches explicitly, a good degree-one prime of $H$, away from the levels and discriminant, lies over a principal prime $\mathfrak l=(\alpha)$ of $K$ of rational prime norm. The CM Frobenius is integral in $K$ since it centralizes the specialized CM action. Its norm is the residue characteristic and its differential vanishes for the chosen tangent CM type, so it generates precisely $\mathfrak l$. The unit ambiguity is killed by twelve. These degree-one primes detect the finite characters by Chebotarev. This is also the argument of [the actual Hilbert class polynomial theorem, §1](R2119-the-hilbert-class-polynomial-of-the-original-cartan-field-and-all-same-field-depths.md). Each quotient has norm one and order dividing twelve, hence image size at most $\gcd(12,\ell+1)$, since reduction is injective on twelfth roots. Let $L/H$ cut out all these discrepancies. Then $[L:\mathbf Q]\le 2sU$.

Extend the principal complex embedding to $L$. Up to homothety write $\Lambda_E=\mathbf Z v+\mathbf Z w$ with $w/v=\tau_E$ in the usual fundamental domain. Identify $\Lambda_E\otimes\mathbf Z_\ell=T_\ell E$ through analytic uniformization. In the lifted basis above $v,w$ are denoted by the same symbols in $O$. The first is a unit and $\gamma_\ell=w/v$ in this **local coefficient ring** has residue outside $\mathbf F_\ell$ by linear independence of the periods modulo $\ell$. This ratio in the chosen integral basis of the Tate module uses no characteristic-zero endomorphism of $E$. In $E^2[n]$ take the product $\Gamma$ of the graphs of multiplication by $\gamma_\ell\bmod\ell^{a_\ell}$. It is $G_K$-stable by the original Cartan action. Set
$$
  B=E^2/\Gamma,\qquad \phi_1:E^2\longrightarrow B,\qquad
  \rho_1:B\longrightarrow E^2,\qquad \rho_1\phi_1=[n].
$$
Both isogenies have degree $n^2$.

In the local coefficient coordinates on $T_\ell E^2$, write
$$
       (z_1,z_2)=(u+v',\,\gamma_\ell u+\bar\gamma_\ell v').
$$
This is an integral change of coordinates since $\gamma_\ell-\bar\gamma_\ell$ is a unit. In these coordinates $g(u,v')=(c_gu+b_g\bar v',\,c_gv'+b_g\bar u)$. Using $\phi_1$ to identify rational Tate spaces, the Tate lattice of $B$ is $n^{-1}O\oplus O$. Its integral coordinates are $(\widetilde u,v')=(nu,v')$. The first transforms by
$$
                   \widetilde u\longmapsto c_g\widetilde u+nb_g\bar v'.
$$
The error is zero modulo $\ell^{k_\ell}$. Thus projection of $T_\ell B/\ell^{k_\ell}$ onto $\widetilde u\bmod\ell^{k_\ell}$ is a surjective homomorphism of actual $G_K$-modules onto the enhanced character. Restrict to $G_L$, identify each such line with $A[\ell^{k_\ell}]$, and combine by CRT. This constructs a surjective morphism of finite étale groups
$$
                               f:B[m]\longrightarrow A[m]
$$
over $L$.

The vector $b=d\phi_1(v/n,w/n)$ is a period of $B$ by the graph condition. Locally its two integral coordinates in $T_\ell B$ are $(v,0)$, since $w=\gamma_\ell v$ by choice of lift. Hence $f(b/m)$ is primitive in every $\ell$-component. Here and below a divided period denotes its class modulo the lattice. Let $s_A$ be the first primitive period of the principal lattice of $A$. The group of local CM units modulo $m$ acts simply transitively on the product of primitive generators of these rank-one local modules. Composing $f$ by one of these $L$-defined automorphisms of $A[m]$ makes $f(b/m)=s_A/m$.

## 2. A period generating the threefold

Take the graph of the entire quotient $f$ and put
$$
 C=(B\times A)/\operatorname{graph}(f),\quad \phi_2:B\times A\to C,\quad
 \rho_2:C\to B\times A,\quad \rho_2\phi_2=[m].
$$
The graph has size $m^4$, so $\deg\rho_2=m^2$. The resulting $L$-isogeny
$\rho=(\rho_1\times1)\rho_2:C\to E^2\times A$ has degree $n^2m^2$. The vector $\omega=d\phi_2(b/m,s_A/m)$ is a genuine period, and $d\rho(\omega)=(v,w,s_A)$. This period generates all of $C$ in the period theorem. On $E^2$ a proper positive-dimensional abelian subvariety is killed by a nonzero linear form with rational coefficients, since $\operatorname{End}^0(E)=\mathbf Q$; no such form vanishes at $(v,w)$. The projection to $A$ is nonzero and $\operatorname{Hom}(E,A)=0$. Complete reducibility therefore gives the asserted full dimension after $\rho$.

Write $y=\operatorname{Im}\tau_E$, $y_A=\sqrt D/2$ for the principal CM lattice. Put $t=\max(1,y)$ and use the pullback by $\rho$ of the three principal polarizations to integer powers $\lceil ty\rceil,\lceil t/y\rceil,\lceil t y_A\rceil$. All these powers are comparable to the respective unrounded values with absolute constants since $y,y_A\ge\sqrt3/2$. The squared norms of $v,w,s_A$ for the individual principal polarizations are $1/y,|\tau_E|^2/y,1/y_A$; in the fundamental domain $|\tau_E|^2/y\asymp y$. For this product pullback $\mathcal L$ one has
$$
        \|\omega\|^2\asymp t,\qquad
        (\deg_{\mathcal L} C)^{1/3}\asymp (nm)^{2/3}t D^{1/6}.
$$
Indeed the top intersection degree is $3!n^2m^2$ times the product of the three powers. The logarithm of $t$ is $O(1+\log H_J)$ by the classical cusp expansion of $j$. Stable heights satisfy $h_F(C)\le 2h_F(E)+h_F(A)+\log(nm)$, by the degree of $\rho$, and $h_F(E)\le h(J)/12+O(1)$ in a fixed normalization. Apply [Gaudron–Rémond, *Théorème des périodes et degrés minimaux d’isogénies* (2014), Théorème 1.3, p. 346](https://lmbp.uca.fr/~gaudron/art11.pdf#page=4) to this full period with field $L$. Cancel $t$ to obtain
$$
 (nm)^{2/3}D^{1/6}\ll Us\{H_J+\max(0,h_F(A))+\log(2nmUs)\}.        \tag{4}
$$

For completeness, the conjugates of $j(\mathcal O_K)$ are the integral singular moduli indexed by the ideal classes. For a reduced primitive quadratic form $(a,b,c)$ in such a class, the corresponding imaginary part is $\sqrt D/(2a)$, and $a\ll\sqrt D$. Distinct classes with the same chosen $a$ give distinct ideals of norm $a$ (using $(a,(-b+\sqrt{-D})/2)$ and its class). There are at most $\tau(a)$ ideals of norm $a$ by quadratic prime factorization. The cusp upper bound and $\sum_{a\le X}\tau(a)/a\ll\log^2(2X)$ bound the absolute logarithmic height of the singular modulus by $O(1+\sqrt D\log^2(2D)/s)$. Also $s\ll\sqrt D\log(2D)$ by the imaginary quadratic class-number formula and the elementary bound for $L(1,\chi)$. The same upper height comparison as for $E$ now gives $s\max(0,h_F(A))\ll\sqrt D\log^2(2D)$. This proves (1). The earlier [principal-lattice period estimates, (8) and (10)](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) already use the shortest CM period and, in (10), the two independent periods of $E$ in dimension three. Their factor in (10) is $n^{4/3}$. The enhanced quotient of $B[m]$ multiplies this by $(m/n)^{2/3}$, and the class average replaces $s\sqrt D$ in the additive error by $O(\sqrt D\log^2(2D))$.

## 3. Effective consequences for the original invariant

The [original period bound (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) gives $n\ll H_J$, since the true Cartan field is common. Suppose $s>1$. For every $\delta>0$ the [many-class trace bound (1)](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md) gives $sm\ll_\delta D^{1+\delta}$ effectively. In particular $U\le12^{\omega(n)}\ll_\delta D^\delta$ after adjusting the exponent, since a product of $r$ distinct primes is at least $r!$. The same argument gives $U\ll_\delta(nm)^\delta$.

If $D\le(nm)^{3/2}$, then $\log(2nmUs)\ll H_J$. The ratio of the last term of (1) to its left side is
$$
     \ll U\,D^{1/3}\log^2(2D)/(nm)^{2/3}
       \ll U\,\log^2(2nm)/(nm)^{1/6}.
$$
This is effectively smaller than any prescribed positive absolute constant at sufficiently large $nm$. Absorbing it, multiplying by $m$, and applying the effective bound for $sm$ proves (2), with small $\delta$ and adjusted constants for bounded $nm$. If $D>(nm)^{3/2}$, then
$n^{2/3}m^{5/3}D^{-5/6}\le n^{-7/12}m^{5/12}\le n^{1/4}\ll H_J$
using $m\le n^2$. This completes the unrestricted proof. For $s=1$ the finite discriminants and (1), together with $n\ll H_J$, give the asserted bound.

For an integral original point in the positive small-support range, [the large-cusp comparison at $x=J$](R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md) gives nonzero point space if $\log^+|J|>C p_0\log(2p_0)$, for an absolute effective $C$. This contradicts the point-space vanishing in the proof of the untwisted fiber theorem. Equivalently its large-cusp argument evaluates the same defining maps on the original divisor up to the cuspidal torsion constant. Hence $H_J\ll p_0\log(2p_0)$. With $m=n^2$, a class-number-one quotient at $p_0$ would already contradict (4) on the single prime $p_0$ for sufficiently large $p_0$, since $s=1$ and $U\le12$. Otherwise (2) gives (3). Discriminants arbitrarily larger than its lower bound and rational pole orders in (1) remain within the original quantifiers.
