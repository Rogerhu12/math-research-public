# R2531 — Two residue maps at one fixed good prime read every original ordinary derivative and its mixed height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-residue-maps-at-one-fixed-good-prime-read-every-original-ordinary-derivative-and-its-mixed-height.md)。以下保留全部证明正文。

# Two residue maps at one fixed good prime read every original ordinary derivative and its mixed height

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $F$ be the fixed old good-reduction field of the [angular point towers](../notes/2026-12-12-one-exterior-prime-reads-the-genuine-ordinary-central-derivative-to-every-prescribed-precision.md), enlarged by its fixed normal closure if necessary. Fix **one** good rational prime $q$ completely split in $F$ and a degree-one place above it. There are two residue maps at prolongations of this place to $\overline F$, agreeing on $F^{\mathrm{ab}}$ with values in the same $\overline{\mathbf F}_q$, with the following property. At every sufficiently large strong ordinary $r=\alpha\rho$ and every precision $N\ge1$, the two reductions of actual division points read
$$
        D_r=I_C'(0)/I_V(0),\qquad
        s_r=L(\log_r\Gamma)/\log_r(1+r)                                 \tag{1}
$$
to precision $r^N$. The second quantity uses the [fixed semiabelian point](../notes/2026-12-12-a-fixed-semiabelian-point-for-the-original-ordinary-mixed-cm-height-and-an-effective-uniform-valuation-bound.md). Both residue maps and $q$ are fixed across all $r,N$; their construction requires no values of either scalar in (1). For each individual reading the geometric reductions in the formulas below belong to the explicit finite field
$$
                           \mathbf F_{q^{(r-1)r^{2N}}}.                  \tag{2}
$$

## One product of lifts at the study places

For the torus probe use $T_{r,q}=(1,1+rq)$ in the two toric coordinates of $J$. Its nonconstant coordinate is a $q$-unit for every $r$. At the marked study place it is a primitive principal unit for $r\ne q$, and
$$
 u_{r,q}=\frac{\log_r(1+rq)}{\log_r(1+r)}\in\mathbf Z_r^\times,\qquad
                    s_{r,q}=s_r/u_{r,q}.
$$
The conjugate component of the local compact completion of $J$ is a single torus line, so $\kappa_\Gamma=s_{r,q}\kappa_{T_{r,q}}$ there. For each $r$ take one element $a_r$ of the closed local commutator at its marked study place, fixing the full $\rho$-adic torsion of $J$, such that on the angular dual-number specialization and the toric Kummer classes its evaluations satisfy
$$
 z_C(a_r)=\epsilon D_r z_V(a_r),\qquad z_V(a_r)\text{ a unit},\qquad
 \kappa_\Gamma(a_r)=s_{r,q}\kappa_{T_{r,q}}(a_r),\qquad
                     \kappa_{T_{r,q}}(a_r)\text{ primitive}.            \tag{3}
$$
The construction of [the local two-character reader](../notes/2026-12-12-a-single-exterior-prime-reads-the-height-normalized-original-ordinary-derivative-with-an-effective-precision-budget.md) applies with this probe. In its weight-zero part the nontrivial unramified residual character and the Artin image of the prescribed principal unit in an unramified extension give a primitive reference. The tame weight-one projector kills both angular evaluations and preserves the primitive Kummer evaluation of $1+rq$, which is not an $r$th power locally. The further Frobenius difference kills both upper torsion entries and acts on the latter Kummer value by the unit $\Psi_\alpha(g)(\Psi_\rho(g)-1)$. All finite-depth choices can be made from these local data without evaluating the two sections or $\Gamma$. More explicitly, fix the local inputs as in that construction, take the weight-one projectors and the Frobenius correction at successive depths, and take a cluster point of the resulting elements in the local profinite group. Each finite-depth property, including the residue units, persists at larger depths, proving (3).

Let $e_r\in\widehat{\mathbf Z}$ be one in $\mathbf Z_r$ and zero in all other components. For each sufficiently large strong prime form $a_r^{e_r}$ by continuous exponentiation in its procyclic closure. This is a pro-$r$ element and belongs to $H=G_{F^{\mathrm{ab}}}$. In increasing order of $r$ the product
$$
                                  h=\prod_r a_r^{e_r}                    \tag{4}
$$
converges in the actual absolute Galois group. In every finite quotient only primes dividing the group order can contribute. For each specific $r$ the joint angular, semiabelian torsion and point representation of $H$ is pro-$r$, as in [the fixed adelic comparison](../notes/2026-12-12-one-fixed-adelic-commutator-is-visible-on-the-actual-mordell-weil-bocksteins-and-invisible-to-every-ordinary-angular-point.md). All factors of (4) except the $r$-factor act trivially there. That factor has exactly the image of $a_r$. In particular $h$ fixes the actual CM orbit fields, all ordinary elliptic torsion and all required $\rho$-adic torsion of $J$, and (3) holds with this one $h$ at every $r$.

Choose a residue map $i$ at the fixed place, and take $j=i\circ h$. These maps have the same restriction to $F^{\mathrm{ab}}$. Agreement on all roots of unity of order prime to $q$ identifies their residual algebraic closures, so the differences below have one common meaning. The choices consist of local Galois lifts and places; the rational prime $q$ by itself does not single out the second residue map.

## Finite geometric readings

For an actual elliptic orbit point $Y$ fixed by $h$, choose any $R$ with $[\alpha^N]R=Y$. Properness gives both reductions. Since $h$ fixes the torsion, the value
$$
                     d_N(Y)=j(R)-i(R)=i(hR-R)\in E_1[\alpha^N]
                                                                          \tag{5}
$$
is independent of the division point. On sums of points with integral completed coefficients use linearity, using representatives modulo $\alpha^N$ on the actual finite group. Changing a representative by a multiple of $\alpha^N$ changes (5) by zero since $h$ fixes the original orbit. An identical formula using $[\rho^N]$ defines $d_N^J$ on $\Gamma,T_{r,q}$; these points are integral at $q$, and their divisions extend over an unramified extension because the good semiabelian torsion and their division torsors are finite étale at $q$.

Use the actual stabilized tame point $Y_{S,N+1}$ for $S=C,V$, with its original old coefficient, tame projector, label rotation and lower return. In the notation $\ell(a)=\log(a^{r-1})/\log(1+r)$ of the angular point theorem, let $a_\delta$ represent the wild label $\delta$ for the cyclic group of order $r^N$. In the common cyclic group $E_1[\alpha^N]$ form
$$
 \begin{split}
 t_{S,0}&=\sum_\delta a_\delta^{-1}d_N(\delta Y_{S,N+1}),\\
 t_{S,1}&=-\sum_\delta\ell(a_\delta)a_\delta^{-1}d_N(\delta Y_{S,N+1}).
 \end{split}
$$
Finite Shapiro on an element fixing the orbit and torsion gives these two coefficients of $z_S(h)$: the inverse group element of $\delta$ specializes to $a_\delta^{-1}(1-\ell(a_\delta)\epsilon)$. Thus
$$
 t_{V,0}\text{ generates},\qquad t_{C,0}=0,\qquad
 t_{C,1}=[D_r]t_{V,0},\qquad
             d_N^J(\Gamma)=[s_{r,q}]d_N^J(T_{r,q}),                    \tag{6}
$$
where the last reference has order $r^N$. Recover $s_r$ by multiplication by the known unit $u_{r,q}$. These comparisons are differences of two divisions above the same reduced point. For large $r$ the much smaller group $E_1(\mathbf F_q)$ has order prime to $r$.

To verify (2), set $M=(r-1)r^N$. The Frobenius at $q$ to power $M$ fixes the full CM torsion of level $r^{N+1}$, because over $F$ its two split characters have values in $(\mathbf Z/r^{N+1})^\times$. This fixes the genuine orbit and its torsion at all levels used. Its action on the divisions of each elliptic orbit point is then a translation of exponent dividing $r^N$, killed by the further power $r^N$. For $J[\rho^N]$ and the divisions of one of the indicated points, the affine action has three layers: the toric torsion line of character cyclotomic, the pair of elliptic Tate lines, and the trivial coordinate of the division torsor. On each diagonal block Frobenius to power $M$ is the identity. Hence on the affine representation it is $1+B$ over $\mathbf Z/r^N$ with $B^3=0$. The two coefficients $r^N$ and $\binom{r^N}{2}$ vanish in that ring since $r$ is odd. Its $r^N$th power is the identity, proving the stated common residue degree for all the actual divisions. Fixed old denominators prime to $r$ are represented by integral scalars at the level under consideration. The argument bounds the degree needed after the two places are specified.

## A relative Frobenius at the same fixed rational prime

Let $g$ be an arithmetic Frobenius at $i$. Then $g_2=h^{-1}gh$ gives one at $j$, and the relative element $g_2g^{-1}$ also reads (6), with common unit multipliers for all sufficiently large $r$. In fact for an affine cocycle $z$ whose coefficient representation is trivial on $h$, the equality
$$
                  z(h^{-1}ghg^{-1})=(\rho_z(g)-1)z(h)
$$
holds when the coefficient action on $h$ is the identity. The angular multiplier is $\Psi_\rho(g)(1-\ell(\vartheta(g))\epsilon)-1$. Its constant term is a unit outside the finitely many divisors of $N_{K/\mathbf Q}(\pi_q-1)$, where $\pi_q$ is the CM Frobenius of $E_1$ at this fixed old place, of norm $q$. On the toric line of both semiabelian readings the multiplier is $q-1$, again a unit outside fixed primes. These finite representations are unramified at $q$ thanks to the adjusted probe and good reduction, so the images at either chosen place do not depend on the inertia lift. This expresses the relative reading by two Frobenius elements over one rational prime, even though both have the same image on every abelian extension of $F$.

Finally $2v_r(D_r/s_r)=\log_r|\Sha(A/\mathbf Q)[r^\infty]|$, with the infinite-value convention. For precision $n$ on this quotient one may use $N=n+\lceil C r^{12}(1+\log r)^7\rceil$ by the uniform height bound. The base characteristic of (2) stays fixed. The two prolongations in (4) carry arithmetic information not supplied by the common reduction of the original undivided points, and the argument gives no infinitude of nonzero numerator readings.
