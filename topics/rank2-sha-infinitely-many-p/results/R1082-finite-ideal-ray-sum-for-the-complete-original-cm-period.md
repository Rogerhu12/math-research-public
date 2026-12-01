# A finite ideal sum for the original primary CM period

**已证明。** 固定实二次域 $\mathbf Q(\sqrt{35})$ 后，可在同一辅助素数上把原单位根读数写成有限素理想和。给定任意有限集合，包含所有坏约化素数，可以预先使其理想权和全体单位权为零，同时保留原分母本原。其余项是真实的良约化水平交数。这样，原模 $p$ 等式没有未定的单位倍数、垂直修正或无穷处修正。分子相应的整和仍待证明在无限多个研究素数非零。

Keep the two actual elements $\alpha_*,\alpha_-\in F^\times$ of norm one from [the common real quadratic Hecke kernel](R1082-two-real-quadratic-primary-hecke-kernel-values.md), where $F=\mathbf Q(\sqrt{35})$. Write $\chi_F=\chi_{-20}\eta$, $L=\mathbf Q(\sqrt{-5},\sqrt{-7})$, $Z=S_{\mathbf Z}(1+W)(\beta_*-\beta_*^{-1})D_5$, $D_*=2(A-B)$ and $D_1=ND_-$. In this notation $\alpha_*=H_q(D_*)$, $\alpha_-=H_q(D_1)$, and
$$
                \operatorname{div}H_q=(T_q-p^{2j}R_q)Z
$$
on the smooth characteristic-zero modular curve over $L$. Both inputs carry the exact degree-zero convention. Fix a sufficiently large study prime $p$ in the stated subray, taking $p$ prime to the fixed class number $h=h_F$. Choose any finite set $\mathcal S$ of rational primes containing $2,p,5,7,11,137$. The auxiliary prime $q$ will avoid this set.

### Choosing a ray character which kills all fixed costs

In $F^\times$ choose finitely many generators of its unit group and, for every split prime of $\mathcal S$, choose $\pi_{\mathfrak l}$ with $(\pi_{\mathfrak l})=\mathfrak l^h$ at one of its two places. For every resulting element $x$ prescribe that $x/\bar x$ be a $p$th power in $\mathbf F_{q^2}^\times$. This list may be enlarged by any preassigned finite list of norm-one elements. These conditions are compatible with all the simultaneous homothety and Kummer prescriptions in the linked theorem, including the primitive denominator.

Here are the field checks. Over the field of the quadratic signs and $\mu_p$, adjoin $p$th roots of the chosen norm-one elements. Its translation group is a submodule of copies of $\mu_p\otimes\chi_F$: a conjugation on $F$ inverts each generator before taking the Kummer character. Nontrivial dependencies among the generators need no independence assumption. Inertia at $5$ and $7$ acts on this translation group by the sign pair $(-,-)$, since $\mu_p$ is unramified there. On any extra full Jacobian torsion kernel it acts trivially by conjugation: those torsion fields are unramified there and the quadratic sign factors are abelian and disjoint from them. On every point translation in the previous construction the sign pairs are $(-,+)$ or $(+,-)$. The two inertia elements can be chosen independently on the abelian sign field and trivially on the torsion. Thus the $(-,-)$ summand cannot occur as a common translation quotient with those fields. More formally, first pass to the common base consisting of the sign field and full torsion: this loses none of the $(-,-)$ Kummer extension beyond the original base since the extra kernel has trivial conjugation by both inertia elements. Then its intersection with the marked affine extension is trivial over this base, by the two commuting involution projectors on the abelian translation quotients. This also covers adjoining fixed cyclotomic $32$-structure. The base Frobenius acts as an involution on the signs and $\mu_p$, so choose its prime-to-$p$ lift to the extra $p$-division field; its square is one there. Fiber products with the earlier affine and higher torsion elements and Chebotarev give the claimed extra power-residue conditions at the same positive-density set of $q$ for fixed $p,j,\mathcal S$. No condition is imposed on the unknown marked numerator.

Recall $q$ is inert in $F$ and $q=-1\bmod p$. Fix a nonzero additive discrete logarithm $\ell:\mathbf F_{q^2}^\times\to\mathbf F_p$. It is zero on $\mathbf F_q^\times$, and $\ell(\bar x)=-\ell(x)$ on residues of elements of $F$; thus the prescribed conditions make $\ell(x)=0$ on all the chosen units and prime generators. For fractional ideals $\mathfrak a$ of $F$ prime to $q$ define
$$
        \lambda_q(\mathfrak a)=h^{-1}\ell(x\bmod q),
                   \qquad (x)=\mathfrak a^h .
$$
This is independent of the choice of $x$, defines a homomorphism and satisfies $\lambda_q((u))=\ell(u\bmod q)$ for all $q$-units $u\in F^\times$. It is a character of the finite ray class group with no infinite-place condition. It kills all prime ideals above $\mathcal S$ and every nonsplit rational prime away from $q$, since conjugation negates the character and fixes such an ideal. In particular unit, class-group and signature ambiguities have been treated in the same physical residue quotient.

### The two finite sums

For $C=D_*$ or $D_1$ and a prime $\mathfrak r$ of $F$ outside $\mathcal S\cup\{q\}$, put
$$
 I_q(C;\mathfrak r)=\frac12
     \sum_{w\mid\mathfrak r} f(w/\mathfrak r)
      \big(\overline{T_q Z},\,\overline C\big)_w
                         \quad\text{in }\mathbf F_p .        \tag{1}
$$
Here $w$ runs through the primes of $L$, $f(w/\mathfrak r)$ is the residue degree, and each intersection is the whole finite horizontal local intersection number on the smooth proper integral modular curve over $\mathcal O_{L,w}$. The horizontal bars in (1) mean closures of the indicated signed divisor cycles. Each nonsplit closed point in a fiber is counted with its residue degree in the intersection pushforward. One can equivalently normalize each actual horizontal Hecke branch first and take its local lengths times residue degrees. There is no division by a branch ramification index. Good reduction at these $w$ and the noncuspidal marked support are essential here.

Indeed the vertical part of $\operatorname{div}(H_q)$ on a smooth geometrically connected fiber is a multiple of the whole fiber; it pairs to zero with $C$ by degree zero. The valuation formula for rational-function evaluations, applied to every signed component, gives
$$
 \operatorname{ord}_w H_q(C)
 =(\overline{T_q Z},\overline C)_w
             -p^{2j}(\overline{R_q Z},\overline C)_w .
$$
The distinct characteristic-zero CM fields guarantee proper horizontal intersections also for every term of $R_q$. Since $H_q(C)=\alpha_C\in F^\times$, the identity $2\operatorname{ord}_{\mathfrak r}\alpha_C=\sum_{w\mid\mathfrak r}f(w/\mathfrak r)\operatorname{ord}_w\alpha_C$ proves (1) gives its exact residue modulo $p$. At the auxiliary prime $\alpha_C$ is a unit by the good-fiber support proof in the common-kernel result: $T_qZ$ specializes there as $(q+1)Z$, and $q$ can avoid collisions for all fixed support indices of $R_q$. At primes in $\mathcal S$ no good-model formula is asserted or needed because their ideal character is zero.

Define the two genuinely finite sums
$$
         B_q(C)=\sum_{\substack{\mathfrak r\nmid q\\
                         \mathfrak r\not\mid\mathcal S}}
                    \lambda_q(\mathfrak r)\,I_q(C;\mathfrak r).
$$
A prime can occur only at an actual specialization meeting in the indicated finite horizontal cycles. Summing (1) and applying $\lambda_q$ to the principal ideal of $\alpha_C$ proves $B_q(C)=\ell(\bar\alpha_C)$. Consequently (2) of the linked physical kernel yields
$$
               B_q(D_1)\ne0,\qquad
               B_q(D_*)=4H'(0)\,B_q(D_1)\quad\bmod p .     \tag{2}
$$
The logarithm is arbitrary up to a common nonzero scalar. In particular the primitive lower sum forces at least one genuine split ideal outside any preassigned $\mathcal S$, with a nonzero weighted horizontal contribution. The new assertion concerns this original finite residue invariant. It does not remove the archimedean part of an unrelated Néron–Tate height.

To relate the two sums to integral marked central edges, write $Z_{\rm base}=(1+W)(\beta_*-\beta^{-1}_*)D_5$, so $Z=S_{\mathbf Z}Z_{\rm base}$. At all places in (1) the flag correspondences are finite étale on the marked supports, and are self-adjoint. For $D_1=ND_-$ the projection formula and the exact residual coefficient identity $N S_{\mathbf Z}=-\Pi^*\Pi_*\bmod p$ turn its full intersection into
$$
             -\big(\overline{T_q\Pi_* Z_{\rm base}},
                               \overline{\Pi_*D_-}\big)_w\pmod p
$$
on the true central-edge modular curve. All $q$-neighbors and all signed $-55$ and $-7$ classes are included. For $D_*$ the [complete outer-edge intersection formula](R1082-full-outer-flag-intersection-commutator-digit.md) retains the commutator digit $-\operatorname{Nrd}([a,b'])/(4p\,\operatorname{Trd}(ab')^2)$ on each actual middle encounter; the genuine fixed degree $16$ transport in $\beta^{\pm1}$ is included. Primes dividing the CM discriminants or the markings are already in $\mathcal S$, and $r\ne q$. Thus away from $\mathcal S\cup\{q\}$ a nonzero encounter comes from a supersingular unramified canonical-lift pair, with the actual middle intersection lengths of that formula. Formula (2) is a criterion involving finite ideals and the two original packets, with a unit denominator. It does not prove that the particular upper sum is nonzero for infinitely many study primes.
