# R2065：变化原 Cartan 域的 CM 周期、完整整层及二挠符号排除

**状态：已证明。** 变化二次域的定量必要条件，并对两条完整二挠符号支给绝对有效素数界；不宣称一般原曲线已全部排除。

2026-12-07，Astra-serre-272e3495-20261206。

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and $p>37$ an exceptional prime. Write $K$ for its original nonsplit Cartan quadratic field, $D=|\operatorname{disc}K|$, $h_K=\#\operatorname{Cl}(K)$, $H_J=1+h(J)$ and $H_\infty=1+\log^+|J|$. Use the absolute logarithmic Weil height. There is an absolute effective constant in
$$
 p\sqrt{H_\infty\sqrt D}\ \ll\
 h_K\{H_J+\sqrt D+\log(2p h_K)\}.                         \tag{1}
$$
In particular for integral $J$ one has
$$
 H_J\gg\max\left\{p,\frac{p^2}{\sqrt D\,\log^2(2D)}\right\},
 \qquad
 H_J\gg\frac{p^2\sqrt D}{h_K^2}\quad(D\le p^2).            \tag{2}
$$
All constants can be absolute. If $H_J\ll p^{1+\eta}$ for fixed $0\le\eta<1$, then $D\gg p^{2-2\eta}/\log^4(2p)$, with the constant depending on the height bound. These are joint estimates for the original field and the original height. They apply in particular with one exceptional prime and no constraint on $\omega(p+1)$.

## One linear comparison over the Hilbert class field

Set $H=K(j(\mathcal O_K))$, with the embedding in $\mathbf C$ coming from the principal complex lattice $\mathcal O_K$. The main theorem of complex multiplication makes $H$ the Hilbert class field, normal over $\mathbf Q$, of degree $2h_K$. Take any elliptic curve $A/H$ of that $j$-invariant. Choose its action of $\mathcal O_K$ to induce the structural inclusion of $K$ in $H$ on the tangent space. All its geometric endomorphisms are defined over $H$: in characteristic zero their differentials distinguish them, and those differentials are in $K$. The prime $p$ is inert in $K$ by R5, so $A[p]$ has rank one over $\mathcal O_K/p=\mathbf F_{p^2}$. Denote its character by $\psi$. [Main theorem of complex multiplication and the maximal-order class field](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec21.pdf#page=3).

Orient the identification of the original Cartan with $\mathbf F_{p^2}^\times$ as follows. By R21 Theorem A the twelfth power of its true linear character $\lambda$ on $G_K$ is unramified away from $p$. For the arithmetic convention at all finite primes it sends the reciprocity image of a $p$-adic unit $u$ to $\bar u^{-12}$ or $\bar u^{-12p}$ (bars here mean reduction). Interchanging the two Cartan identifications makes the first formula hold with the residue identification just chosen for $A$. For a principal prime ideal $\mathfrak q=(a)$ of $K$ away from $p$, principal idèle reciprocity therefore gives
$$
 \lambda^{12}(\mathrm{Frob}_{\mathfrak q})=(a\bmod p)^{12}. \tag{3}
$$
Replacing $a$ by a unit multiple preserves this formula. In particular (3) requires no bound on the class group, on $a$ or on its local conductor. [R21 Theorem A](R21-twelfth-power-signature-and-cm-twists.md).

Consider good primes $v$ of $H$ of absolute residue degree one, omitting the ramified primes, $p$ and finitely many primes of bad reduction of $A$. Their underlying rational primes $q$ split completely in $H$ because $H/\mathbf Q$ is Galois. Consequently $\mathfrak q=v\cap\mathcal O_K$ is principal. On the good reduction of $A$ the $q$-power endomorphism commutes with $\mathcal O_K$, since these endomorphisms and their reductions are defined over the residue field $\mathbf F_q$. Its rational endomorphism is therefore in $K$: in an elliptic endomorphism algebra the centralizer of an imaginary quadratic subfield is that subfield, also in the quaternion case. It is integral and its norm is $q$, so belongs to $\mathcal O_K$. Its differential vanishes. The fixed tangent space identification shows its reduction modulo $\mathfrak q$ is zero, hence its principal ideal is $\mathfrak q$, rather than the other prime over $q$. On prime-to-$q$ torsion this endomorphism is exactly the arithmetic Galois Frobenius. Thus $\psi^{12}(\mathrm{Frob}_v)=a^{12}\bmod p$, where $\mathfrak q=(a)$. It agrees with (3).

These degree-one primes detect all finite characters of $G_H$. Indeed in a common finite Galois closure over $\mathbf Q$ any element fixing $H$ can be chosen as Frobenius at a prime of the closure by Chebotarev, and its underlying prime splits completely in $H$. We conclude $\lambda^{12}|_{G_H}=\psi^{12}$. The determinants of the two representations equal the cyclotomic character, so the quotient of their oriented characters has norm one. On the extension $H'/H$ cut out by this quotient,
$$
 [H':H]\mid\gcd(12,p+1),\qquad
 E[p]|_{G_{H'}}\simeq A[p]|_{G_{H'}}                         \tag{4}
$$
as actual two-dimensional linear representations. Each is a line over the same $\mathbf F_{p^2}$, and any scalar in $\mathbf F_{p^2}^\times$ may be composed on the target in (4). These are endomorphisms of $A[p]$ over $H'$. Their being units in the CM order in characteristic zero is unnecessary.

## A period generating a two-dimensional abelian variety

Extend the chosen complex embedding of $H$ to $H'$. Write the two complex lattices up to homothety as $\mathbf Z+\tau_E\mathbf Z$ and $\mathbf Z+\tau_A\mathbf Z$, in standard reduced bases. Let $y_E=\Im\tau_E$, $y_A=\Im\tau_A$. Then $y_E\asymp H_\infty$ by the $j$-expansion at the cusp and boundedness on the complementary compact region. In the principal class $\tau_A$ has real part $0$ or $\pm1/2$ and $y_A=\sqrt D/2$; this includes the elliptic points. Let $v_E,v_A$ be the respective first primitive periods. Their $p$-division points are nonzero. Using the transitivity of $\mathbf F_{p^2}^\times$ on the nonzero points of $A[p]$, choose the scalar multiplying (4) so that the resulting $T$ maps $v_E/p$ to $v_A/p$ modulo their lattices.

Set $S=(E\times A)/\operatorname{graph}(T)$, and write $\varphi:E\times A\to S$ for the natural isogeny and $\rho:S\to E\times A$ for the map with $\rho\varphi=[p]$. Both have degree $p^2$ and are defined over $H'$. The vector $\omega=d\varphi(v_E/p,v_A/p)$ is an actual period of $S$, with $d\rho(\omega)=(v_E,v_A)$. The smallest abelian subvariety $S_\omega$ whose Lie algebra contains $\omega$ is all of $S$: its image under $\rho$ has nonzero projections onto both factors, and a one-dimensional such image would make the original non-CM curve isogenous to a CM curve.

Choose $n_E=\lceil y_E\rceil$, $n_A=\lceil y_A\rceil$, and let
$$
 L=\rho^*(L_E^{\otimes n_E}\boxtimes L_A^{\otimes n_A}),
$$
where $L_E,L_A$ are the canonical principal polarizations. This is an integral polarization over $H'$ for every $T$ chosen above. In the degree and Riemann norm conventions of the period theorem,
$$
 \deg_L S=2p^2n_E n_A,\qquad
 \|\omega\|^2=n_E/y_E+n_A/y_A\asymp1.                        \tag{5}
$$
Numerically each $y\ge\sqrt3/2$, so both estimates for the norm are absolute. No condition on the Weil multiplier of $T$ is needed for this pullback polarization.

Apply Gaudron–Rémond Theorem 1.3 with the entire abelian surface as $S_\omega$, hence with field of definition $H'$ itself. In dimension two it bounds $(\deg_L S)^{1/2}$ by an absolute constant times $[H':\mathbf Q]\|\omega\|^2\max\{1,h_F(S),\log([H':\mathbf Q]\|\omega\|^2)\}$. The stable isogeny inequality gives $h_F(S)\le h_F(E)+h_F(A)+\log p$. The elementary upper comparison $h_F(E)\le h(J)/12+2.38$ is recorded in R1838. For $A$ all the conjugates of $j(\mathcal O_K)$ have reduced periods with imaginary part at most $\sqrt D/2$, by the reduced ideal forms of discriminant $-D$. Their absolute logarithmic size is $O(1+\sqrt D)$; this algebraic integer has no finite denominator. Hence $h_F(A)\ll1+\sqrt D$. Together with $[H':\mathbf Q]\le24h_K$ and (5), these facts prove (1). [Gaudron–Rémond, Théorème des périodes et degrés minimaux d'isogénies, Théorème 1.3](https://ems.press/content/serial-article-files/43351#page=4). [R1838, §1](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md).

For integral $J$, $H_\infty=H_J$. R1838 for the single actual exceptional prime gives $H_J\gg p$. If $D\le p^2$ the terms $\sqrt D+\log(2p h_K)$ are then $O(H_J)$, since $h_K\ll\sqrt D\log(2D)$ by the quadratic class number formula and the elementary $L(1,\chi_{-D})\ll\log(2D)$ bound. Squaring (1) yields both claimed bounds here. If $D>p^2$, the second term of the maximum in (2) is already at most $p$, so the stated maximum holds everywhere. With $H_\infty\ge c H_J$ the same argument also applies to nonintegral rational $J$, with constants depending on the fixed proportion $c>0$.

## Transfer to the same level-six orbit

For each integer original $J$ in
$$
 D\le \frac{p^2}{(\log(2p))^{6+\eta}},\qquad \eta>0,           \tag{6}
$$
(2) gives $H_J\gg p(\log(2p))^{1+\eta/2}$. Let $N=p+1$ and $W$ be the rational span of the actual $C_N$-orbit of level-six neighbors in R2049. R2049 proves that if $1<d<N$ is a missing exact order, and $k=(N/d)2^{\omega(d)}\le c_1\sqrt p$, then $h_\infty(J)\ll p\log(2k)$. Thus for sufficiently large $p$ in (6) every such order occurs. The primitive order $N$ occurs by R2030. Each occurrence contributes a whole copy of $\mathbf Q(\zeta_d)$, and distinct orders are disjoint. For every remaining $d$ one has $d\ll\sqrt p\,2^{\omega(N)}$ (the possible missing order one is harmless). Consequently
$$
 N-\dim W\ll \sqrt p\,2^{\omega(N)}\tau(N)=p^{1/2+o(1)}.       \tag{7}
$$
Here $\sum_{d\mid N}\varphi(d)=N$ and each missing $\varphi(d)\le d$; the elementary divisor bound $\tau(N)=N^{o(1)}$ absorbs $2^{\omega(N)}$. This is a simultaneous bound for the orbit of the specified original curve. The same conclusion applies under the fixed archimedean proportion above. The arbitrary-denominator bound from (1) by itself retains both $H_\infty$ and $H_J$. [R2049, §§2–4](R2049-complex-period-characters-and-nearly-full-rank-in-the-integral-j-case.md).

For arbitrary unbounded $D$ or height this does not bound all exceptional primes. Its dependence on $D$ comes from the absolute degree of the comparison and the principal CM period; R2009 has a different, height-independent discriminant estimate and R1838 treats the self-product of the original elliptic curve. The fixed-CM special case of the mixed period argument also applies to the more restrictive cubic level diagrams, where independent upper height bounds have additional consequences.

## Simultaneous integral Cartan depths for the same original quadratic field

Let $\mathcal T$ be a nonempty finite set of distinct original exceptional primes $\ell>37$ of the same $E$. Assume they have the same actual Cartan field $K$, and that the original image modulo $\ell^{a_\ell}$ lies in the normalizer of an unramified Cartan, with $a_\ell\ge1$. Put
$$
 P=\prod_{\ell\in\mathcal T}\ell^{a_\ell},\qquad
 G=\prod_{\ell\in\mathcal T}\gcd(12,\ell+1).
$$
One has, for every rational $J$,
$$
 P\sqrt{H_\infty\sqrt D}\ \ll\
 Gh_K\{H_J+\sqrt D+\log(2PGh_K)\}.                         \tag{8}
$$
In particular with integral $J$ and fixed $K$, $1+h(J)\gg_K P^2/G^2$ (so $\gg_K P^{2-o(1)}$). For a single prime in (8), all depths use the very same field (4); $G\le12$ independently of the depth. More generally when $D\le P^2$ and $J$ is integral one has the uniform bound
$$
  1+h(J)\gg \frac{P^2\sqrt D}{G^2h_K^2}.                    \tag{9}
$$

Here the integral local identification needs a separate argument. Fix $\ell\in\mathcal T$, $a=a_\ell$, $R=\mathcal O_{K_\ell}/\ell^a$. The normalizer has the same quotient by its Cartan after reduction modulo $\ell$, so the original $G_K$ acts by a character $\lambda_a$ into $R^\times$. At a prime away from $\ell$ of potentially good reduction, inertia has finite image of order prime to $\ell$. Inside the Cartan this image is cyclic (by reduction to $\mathbf F_{\ell^2}^\times$), with element orders dividing $12$ as in R21. At potentially multiplicative places the inertia on the actual Tate module is a sign times unipotent. Inside the unramified Cartan modulo $\ell^a$ the unipotent part is trivial: a nonzero square-zero transvection $\ell^j B$ would have first nonzero residue coefficient $\bar B$ a rank-one nilpotent, whereas the first residue coefficient of an element of $\ell^jR$ belongs to $\mathbf F_{\ell^2}$. Equivalently the additive Cartan lattice inside $M_2(\mathbf Z_\ell)$ is saturated. Thus $\lambda_a^{12}$ is unramified away from $\ell$.

At $\ell$, R1737 §2 shows that for good supersingular reduction up to a quadratic twist, the full integral Cartan character restricts on inertia to a Lubin–Tate character, oriented by one of the two embeddings of $K_\ell$, times the possible quadratic twist. For defects $3,4,6$, R1743 §§4,7 show that at every depth where the normalizer condition holds, the true finite module, including descent, is isomorphic to the reduction of the actual CM reference with the same descent, formula (1743.13). Its inertia character is the reduction of one Lubin–Tate character times a tame twist of order dividing the defect. These identifications give the same Cartan algebra as the original global Cartan at the chosen depth: there is an inertia element nonscalar modulo $\ell$ in both, since the reference has residual Cartan index at most three. The centralizer of that element in $M_2(\mathbf Z/\ell^a)$ is the unique unramified quadratic algebra it generates, as follows by lifting a cyclic vector and applying Nakayama. An isomorphism of the two Cartans therefore leaves only the two embeddings of $R$. Choose the one agreeing with the principal CM curve at the residue level. The two oriented twelfth powers on the residual units are distinct since $\ell+1>12$. It follows that local reciprocity for $\lambda_a^{12}$ on units is exactly the reduction of $u\mapsto u^{-12}$ on $\mathcal O_{K_\ell}^\times$, including all principal units. [R1737, §2](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md). [R1743, particularly (1743.13) and §7](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md).

Consequently the original principal-ideal computation (3) holds modulo $\ell^a$. For good degree-one primes of $H$ the comparison curve has a genuine integral Frobenius generator for the same ideal, so Chebotarev compares the integral characters to precision $\ell^a$. Their quotient has twelfth power one and norm one. Its reduction to $\mathbf F_{\ell^2}^\times$ on this torsion subgroup is injective (the kernel is an $\ell$-group), and the residual image has order dividing $\gcd(12,\ell+1)$. This proves that the finite extension for this prime is exactly the field cut out by its residual discrepancy, independent of $a$ for every admissible depth.

Take the compositum of these comparison fields over $H$, of degree at most $G$ over $H$. The Chinese remainder theorem combines all the linear isomorphisms into one true isomorphism $E[P]\to A[P]$. The two shortest primitive periods give points of exact order $P$. At every $\ell\mid P$ their components are primitive modulo $\ell^{a_\ell}$, and $R^\times$ acts transitively on the primitive vectors of the rank-one $R$-module. Choose these scalar corrections separately at the primes and apply the same graph construction at level $P$. The graph quotient and its complementary isogeny have degree $P^2$; formula (5) changes only by replacing $p$ with $P$. This proves (8).

For (9), use the genuine simultaneous linear height inequality of R1838. The compositum of the Cartan quotient fields for the primes in this statement is $K$ itself, of degree two. Hence $H_J\gg P$ uniformly for integral $J$, also for the small initial range after reducing the constant. Since $\log(2PGh_K)\ll P$ if $D\le P^2$, (9) follows by squaring (8). For fixed $K$ the finitely bounded range $P<\sqrt D$ can be absorbed into its constant. Finally $G\le12^{\omega(P)}=P^{o(1)}$. No equality of the discrepancy fields for distinct primes was assumed. This is a simultaneous estimate for one quadratic field, not for an arbitrary set of different Cartan fields. [R1838, inequality (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md).


The stronger exponent has an immediate geometric consequence at the second genuine Cartan level. If the Galois image on $E[\ell^2]$ lies in the nonsplit normalizer, $J$ is integral, and
$$
     D\le \ell^4/(\log(2\ell))^{6+\eta},
$$
then for $\ell$ sufficiently large (depending only on $\eta>0$), (9) with $P=\ell^2$ and $G\le12$ gives $H_J\gg\ell^2(\log(2\ell))^{1+\eta/2}$. The exact alternative of R2020 bounds $h(J)\le \ell(\ell-1)\log\ell+O(\ell\log\ell)$ if even one nontrivial original rotation is missing. Hence **every nontrivial rotation** occurs on the same marked level-six orbit and its same indicated central $L$-value vanishes. Its rational rank is at least $\ell$; no assertion on the trivial character is needed. The argument also works for fixed $H_\infty/H_J\ge c>0$ and, more generally, for a member $\ell$ of the common-field product whenever $D\le P^2$ and $P^2\sqrt D/(G^2 h_K^2)$ dominates $\ell^2\log(2\ell)$ by an unbounded factor. [R2020, actual degree-wise height alternative](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md). [R2047, prior second-level rank range](R2047-the-cyclotomic-determinant-and-nearly-full-rank-at-a-second-exceptional-level.md).


## A second mixed period independent of the archimedean size of the original $j$

One can use the second independent period of $E$ to obtain another inequality, now for every rational $J$ with no archimedean proportion condition:
$$
  P^{4/3}D^{1/6}\ \ll\
        Gh_K\{H_J+\sqrt D+\log(2PGh_K)\}.                    \tag{10}
$$
In particular if $D\le P^2$,
$$
 H_J\gg\max\left\{P,\frac{P^{4/3}D^{1/6}}{Gh_K}\right\}
      \gg \max\left\{P,\frac{P^{4/3}}{G D^{1/3}\log(2D)}\right\}.   \tag{11}
$$
The single-prime second inequality with $P=p$ and $G\le12$ holds with the same absolute constants for all $D$, since for $D>p^2$ its second term is below $p$. The fixed-CM three-dimensional construction was found in the parallel work on the two marked mixed cubic lines. Here we apply it to the actual maximal-order principal CM lattice and the same original Cartan depths.

Retain the compositum used for (8). In addition to $T:E[P]\to A[P]$ take a Galois-equivariant $u:E[P]\to E[P]$ from the original product Cartan, making its action on the first shortest period divided by $P$ equal to the second reduced period divided by $P$ modulo the lattice. This is possible at every prime-power component because both points are primitive. Write $v_1,v_2$ for this reduced basis of the complex period lattice of $E$ and $v_A$ for the first period of $A$. Form
$$
 S_3=(E^2\times A)/\{(x,ux,Tx):x\in E[P]\}.
$$
The quotient $\varphi_3$ has degree $P^2$ and the complementary $\rho_3$ satisfying $\rho_3\varphi_3=[P]$ has degree $P^4$. The single actual period $d\varphi_3(v_1/P,v_2/P,v_A/P)$ maps to $(v_1,v_2,v_A)$. The abelian subvariety it generates is all of $S_3$. Indeed its projection on $E^2$ cannot lie in a proper abelian subvariety: as $\operatorname{End}^0 E=\mathbf Q$, such a subvariety would impose a nontrivial rational linear relation on $v_1,v_2$. The projection to $A$ is nonzero. The absence of nonzero homomorphisms between $E$ and $A$ then gives the claim by complete reducibility.

Take the pullback by $\rho_3$ of the product of the three principal polarizations with respective exponents
$$
 \lceil y_E^2\rceil,\quad 1,\quad \lceil y_E y_A\rceil.
$$
Since $|\Re\tau_E|\le1/2$ and $y_E,y_A\ge\sqrt3/2$, the norm squared of this period is $\asymp y_E$. Its three terms are $\lceil y_E^2\rceil/y_E$, $|\tau_E|^2/y_E$ and $\lceil y_E y_A\rceil/y_A$. The polarization degree is $6P^4\lceil y_E^2\rceil\lceil y_E y_A\rceil$. Thus its cube root divided by the period norm squared is $\gg P^{4/3}y_A^{1/3}\asymp P^{4/3}D^{1/6}$, including when $J$ has arbitrarily large denominator and bounded archimedean absolute value. The dimension-three instance of the same Gaudron–Rémond theorem applies. Its logarithmic term is $O(1+\log(Gh_K)+\log(2y_E))=O(H_J+\log(2Gh_K))$, and $h_F(S_3)\le2h_F(E)+h_F(A)+\log P$. This proves (10). For $D\le P^2$ use R1838, which bounds $H_J\gg P$ without integrality, to absorb the other terms. This proves (11).

There is a useful direct addition to the preceding conclusion on every nontrivial rotation at a second level. Suppose $J$ is **nonintegral** and the original $\ell^2$-image is in a nonsplit normalizer. At a prime $q\mid\operatorname{den}J$ we have $q\ne\ell$ and R2 gives $q\equiv\pm1\bmod\ell$; in particular $q\ge2\ell-1$ since $\ell\pm1$ are even. The true Tate inertia transvection at depth two, after removing the scalar quadratic twist, has coefficient generating $v_q(\operatorname{den}J)\mathbf Z_\ell$. If it were nonzero modulo $\ell^2$, its first nonzero coefficient would be a rank-one nilpotent inside the unramified Cartan as above, an impossibility. Thus
$$
 \log\operatorname{den}J\ \ge\ \ell^2\log(2\ell-1)>
                  \ell(\ell-1)\log\ell.
$$
This contradicts the **exact finite-place** bound (3) of R2020 for any missing nontrivial rotation, so for nonintegral $J$ all those rotations occur for **every** $D$ and $\ell>37$. The same argument holds for the smaller exceptional prime $\ell$ of any pair of distinct genuine exceptional primes $\ell<s$, regardless of whether their Cartan fields coincide: $\ell s$ divides the same positive pole valuation and $q\ge2s-1$. No period comparison or asymptotic constant is used in these two nonintegral statements.

## Excluding the two degenerate original two-division signs

Write $\delta=\operatorname{sgn}(E[2])$, $\varepsilon=\chi_K$ and $\xi=\delta\varepsilon$. Put $k=\mathbf Q(\sqrt{J-1728})$ and $D_2=|\operatorname{disc}k|$, with $D_2=1$ for $k=\mathbf Q$. For every sufficiently large original exceptional prime,
$$
 \operatorname{Gal}(\mathbf Q(E[2])/\mathbf Q)=S_3,
 \qquad k\ne\mathbf Q(i).                                    \tag{12}
$$
In particular both full rational families $J-1728\in\mathbf Q^{\times2}$ and $1728-J\in\mathbf Q^{\times2}$ are excluded. There is no hypothesis on the size of $J$, its denominator, the primes in its numerator with valuation prime to three, or its rational cube class.

Indeed R1318 shows directly that $\delta=1$ or $\delta=\chi_{-4}$ forces $K=\mathbf Q(i)$ (and $p\equiv11\bmod12$). For exactly these two signs R1947 gives $J$ integral and $h(J)\ll p\log^3(2p)$. In the first case $\delta$ is even with odd conductor; in the second it is odd with even conductor. Thus both meet the actual R330-cover row of the R1947 theorem, with a fixed conductor $1$ or $4$. Formula (2) with $D=4$ and $h_K=1$ gives instead $1+h(J)\gg p^2$, a contradiction for large $p$. The three nonzero points of $E[2]$ form a transitive Galois set by the exclusion of a rational $2$-isogeny at any original $p>37$ (Lemos, Theorem 1.1). A transitive subgroup of $S_3$ with nontrivial sign is $S_3$. Previously the estimates in R1325, R1328 and R1332 for the degenerate signs used the size or support of $U=\prod_{q\ge5,\ 3\nmid v_q(J)>0}q$. The cubic difference in R21 for the Gaussian field is retained throughout; (4) kills it over a bounded comparison field. [R1318, particularly §3](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). [R1947, opening theorem](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). [Lemos, Theorem 1.1](https://doi.org/10.1007/s00209-018-2189-8).

There is also a growing-discriminant version with the original prime stripped out. Say a row is available if either $\omega=\delta$ has positive sign with odd conductor or negative sign with even conductor, or $\omega=\xi$ has negative sign with odd conductor or positive sign with even conductor. Use that specified row throughout. Set $D_\omega=\operatorname{cond}(\omega)$, $D_0=D_\omega/p^{\mathbf1_{p\mid D_\omega}}$, and $D_2'=D_2/p^{\mathbf1_{p\mid D_2}}$. Then
$$
    D_2'\gg\frac{p^{2/3}}{(\log(2p))^{10/3}}.                 \tag{13}
$$
More precisely when $D_2'\le p$,
$$
 (1+D_0)\sqrt D\gg \frac{p}{(\log(2D))^2(\log(2p))^3}.       \tag{14}
$$
Indeed $p$ is unramified in the original Cartan field $K$. The two characters $\delta$ and $\delta\varepsilon$ therefore have identical inertia at $p$, and their quadratic conductors have the same $p$-part, equal to $1$ or $p$. At all other odd primes the ramification of $K$ is contained in that of $k$ by R1318. The odd support of $\omega$ outside $p$ is thus contained in the odd support of $D_2'$. Each dyadic conductor factor is at most $8$, and the odd parts of all these quadratic conductors are squarefree. It follows that $D,D_0\le8D_2'$. If $D_2'\le p$, then $D_0\le8p$ and the numerical hypothesis $D_0\le c p^2/\log^4p$ in R1947 holds for all sufficiently large $p$. That theorem gives $J\in\mathbf Z$ and $H_J\ll p(1+D_0)\log^3(2p)$. Apply (2) and rearrange to obtain (14); (13) follows since $D,D_0\le8D_2'$. If $D_2'>p$, (13) holds directly.

In particular for a fixed Cartan field in this range $1+D_0\gg_K p/\log^3(2p)$. For $K=\mathbf Q(i)$ and $p\mid D_2$, an available row therefore gives $D_2\gg p^2/\log^3(2p)$, including when $D_2'>p$ by the trivial bound there. This uses the growing ramification at the original $p$ only after its known absence from $K$; replacing $D_2'$ by $D_2$ before applying the height upper bound would lose that factor. The sign condition cannot be removed just by changing which quadratic character is used. In ranges where R1318 or R1325 already provides a stronger disjoint-field, cube or full four-level estimate, the stronger estimate continues to apply.


## 已核来源及原对象的边界

完整冻结稿 [变化原 Cartan 域的主 CM 格](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md)，6d565bc1f1fd895e60fe149f294645a94f47057a。root 全文核查，使用经典 CM 主定理只构造 H=K(j(O_K))；比较 λ¹²、ψ¹²另以原主理想互反和绝对次数一的真实 Frobenius 自证。所有几何端同态的微分在 K，故 A 的 CM 作用真在 H 定义；该 H 的次数是 2h_K。Hilbert 类域及主理想分裂的作者讲义 Corollary 21.2、Theorem 21.5、§21.4 已亲读；没有另加 H 自身的类数因子。

高层部分再亲读 [R1737 §2](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md) 及 [R1743 (1743.13)、§7](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md)，使用实际有限模块与包含全部主单位的 Lubin–Tate 角色，而非从剩余像大小反推。非整原 J 只在离 p 的 Tate 处另行使用真正幺幂和整 Cartan 饱和性；好超奇异的 p 处比较保留原曲线。两维与三维极化度、原始 P 阶点及 G 个比较域次数损失均已独立核算；[R2063](R2063-two-independent-original-periods-and-arbitrary-rational-height.md) 是其固定有限 CM 表的三维来源。

root 再全文核 [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)、[R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 及 R2020 的原全有理高度二择。二号退化支使用 R1947 实际指定行，原三次差角色由同一至多十二次扩域支付；剥 p 的 D₂′ 只在 p 于 K 未歧且两个原角色具有相同 p 导子后引入。更早只限制真立方/分子支持的结论不代替本条全部有理 J 的两支排除。变化 D、任意过大 h(J) 和没有可用行的二挠符号仍留在 open；原素数探针保持 DONE。
