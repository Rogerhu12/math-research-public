# A mixed period height bound and the original level-six orbit for a varying Cartan field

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

Set $H=K(j(\mathcal O_K))$, with the embedding in $\mathbf C$ coming from the principal complex lattice $\mathcal O_K$. The main theorem of complex multiplication makes $H$ the Hilbert class field, normal over $\mathbf Q$, of degree $2h_K$. Take any elliptic curve $A/H$ of that $j$-invariant. Choose its action of $\mathcal O_K$ to induce the structural inclusion of $K$ in $H$ on the tangent space. All its geometric endomorphisms are defined over $H$: in characteristic zero their differentials distinguish them, and those differentials are in $K$. The prime $p$ is inert in $K$ by R5, so $A[p]$ has rank one over $\mathcal O_K/p=\mathbf F_{p^2}$. Denote its character by $\psi$. [Main theorem of complex multiplication and the maximal-order class field](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/resources/mit18_783_f25_lec21_pdf/).

Orient the identification of the original Cartan with $\mathbf F_{p^2}^\times$ as follows. By R21 Theorem A the twelfth power of its true linear character $\lambda$ on $G_K$ is unramified away from $p$. For the arithmetic convention at all finite primes it sends the reciprocity image of a $p$-adic unit $u$ to $\bar u^{-12}$ or $\bar u^{-12p}$ (bars here mean reduction). Interchanging the two Cartan identifications makes the first formula hold with the residue identification just chosen for $A$. For a principal prime ideal $\mathfrak q=(a)$ of $K$ away from $p$, principal idèle reciprocity therefore gives
$$
 \lambda^{12}(\mathrm{Frob}_{\mathfrak q})=(a\bmod p)^{12}. \tag{3}
$$
Replacing $a$ by a unit multiple preserves this formula. In particular (3) requires no bound on the class group, on $a$ or on its local conductor. [R21 Theorem A](../results/R21-twelfth-power-signature-and-cm-twists.md).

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

Apply Gaudron–Rémond Theorem 1.3 with the entire abelian surface as $S_\omega$, hence with field of definition $H'$ itself. In dimension two it bounds $(\deg_L S)^{1/2}$ by an absolute constant times $[H':\mathbf Q]\|\omega\|^2\max\{1,h_F(S),\log([H':\mathbf Q]\|\omega\|^2)\}$. The stable isogeny inequality gives $h_F(S)\le h_F(E)+h_F(A)+\log p$. The elementary upper comparison $h_F(E)\le h(J)/12+2.38$ is recorded in R1838. For $A$ all the conjugates of $j(\mathcal O_K)$ have reduced periods with imaginary part at most $\sqrt D/2$, by the reduced ideal forms of discriminant $-D$. Their absolute logarithmic size is $O(1+\sqrt D)$; this algebraic integer has no finite denominator. Hence $h_F(A)\ll1+\sqrt D$. Together with $[H':\mathbf Q]\le24h_K$ and (5), these facts prove (1). [Gaudron–Rémond, Théorème des périodes et degrés minimaux d'isogénies, Théorème 1.3](https://ems.press/content/serial-article-files/43351#page=4). [R1838, §1](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md).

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
Here $\sum_{d\mid N}\varphi(d)=N$ and each missing $\varphi(d)\le d$; the elementary divisor bound $\tau(N)=N^{o(1)}$ absorbs $2^{\omega(N)}$. This is a simultaneous bound for the orbit of the specified original curve. The same conclusion applies under the fixed archimedean proportion above. The arbitrary-denominator bound from (1) by itself retains both $H_\infty$ and $H_J$. [R2049, §§2–4](../results/R2049-complex-period-characters-and-nearly-full-rank-in-the-integral-j-case.md).

For arbitrary unbounded $D$ or height this does not bound all exceptional primes. Its dependence on $D$ comes from the absolute degree of the comparison and the principal CM period; R2009 has a different, height-independent discriminant estimate and R1838 treats the self-product of the original elliptic curve. The fixed-CM special case of the mixed period argument also applies to the more restrictive cubic level diagrams, where independent upper height bounds have additional consequences.