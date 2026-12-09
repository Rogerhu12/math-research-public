# Local saturation of the neighboring units and the type character on all ordinary units

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM with a full nonsplit residual normalizer at $p>37$, an attained Cartan level, and nonquadratic potentially supersingular own-prime type of defect $e=3,4,6$. Let $F$ be the projective residual field, $W$ the anti-Cartan module, and $\ell_\tau$ the actual local functional of the [virtual-unit criterion](R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth.md). Use the notation of [the cross-ratio computation](R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants.md), hence $N=p^2-1,\ s=1/N,\ \pi^N=p,\ M=\mathbf Q_{p^2}(\pi)$. Write $\nu$ for the local Cartan depth and $\nu+\theta$ for the valuation of the small coefficient in the good short model, where $\theta\in\{1/3,2/3,1/2\}$. The local depth is finite since $E$ is non-CM.

For integral $j(E)$, put $U_W=e_W(\mathcal O_F^\times\otimes\mathbf Z_p)$ and let $S_W$ be generated over $\mathbf Z_p[\operatorname{Gal}(F/\mathbf Q)]$ by the $W$-projections of the ratios of neighboring discriminants (equivalently, of central norms of marked cross-ratios). Then

$$
        S_W=p^a U_W,\qquad 0\le a\le\nu-1.

$$
At $\nu=1$ there is equality of the two integral $\mathbf Z_p$-lattices. **At every finite $\nu$, the type character kills every ordinary global unit of $F$.** In particular its value on the virtual-unit group with no shallow places factors canonically through the actual $\mathrm{Cl}(F)[p]$, and only its $W$-part can contribute. The proof uses a locally nondivisible unit after dividing by the full geometric power $p^{\nu-1}$; vanishing on an arbitrary unsaturated sublattice would not imply the assertion.

## A nonzero initial coefficient on every original local type

In the integral odd good parameter $w=x^{-1/2}$ the normalized logarithmic differential is $(1+aw^4+bw^6)^{-1/2}dw$. Delete the small coefficient $A$ to obtain the good CM model, writing $A=a$ for $e=3,6$ and $A=b$ for $e=4$. Denote the retained unit by $c_0$. In the first case the derivative in the deleted coefficient is

$$
  -\tfrac12\int w^4(1+c_0w^6)^{-3/2}\,dw;

$$
in the second it is $-\tfrac12\int w^6(1+c_0w^4)^{-3/2}\,dw$. The coefficient of $w^p/p$ is nonzero modulo $p$: it is $-\tfrac12\binom{-3/2}{k}c_0^k$ with $k=(p-5)/6$ or $k=(p-7)/4$, respectively. These are integers since $e\mid p+1$; the product of odd integers through $2k+1$ and the factorial denominator are prime to $p$.

Identify the good CM Lubin–Tate coordinate with $Z$, so $P_0$ labeled by $z\in\mathbf F_{p^2}^\times$ has $Z=[z]\pi$ and $w=H(Z)$, with integral invertible $H$. Write $P$ for the close $E[p]$-point. After removing $p^{\nu-1}$, the leading term of its relative displacement $(w(P)-w(P_0))/w(P_0)$ has valuation $\theta+(p-1)/N$ and residue a **fixed nonzero scalar times $z^{p-1}$**. Indeed the $w^p/p$ term just computed is the unique term at that valuation before the loss of $1/N$ in dividing by $w$. Terms of degree less than $p$ have integral denominator. For $p^2\mid n$ the linear derivative has degrees $5\bmod6$ or $7\bmod4$, so $n=p^2$ cannot occur. For $n\ge2p^2$ with $v_p(n)=2$, $n/N-v_p(n)>0$, and for $v_p(n)\ge3$ the bound $n\ge p^{v_p(n)}$ suffices. Terms quadratic in $A$ or higher have valuation at least $2(\nu+\theta)+n/N-v_p(n)$. They are strictly deeper even after division by $p^{\nu-1}$. The change $w=H(Z)$ has unit linear coefficient. Formal addition to $P_0$ multiplies the linear displacement by a unit series with constant independent of $z$. These are the actual matched $p$-points, using the logarithm disk argument of the cited computation. All comparisons here of leading residues are made after one common choice of leading scale.

The $x$-coordinate displacement divided by $x(P_0)$ has the same leading weight with an extra factor $-2$. Accordingly the leading coefficient in the relative logarithm of $x(P)-x(Q)$ at labels $u,v$, up to one common nonzero factor, is

$$
      G(u,v)=\frac{u^{-2}\chi(u)-v^{-2}\chi(v)}{u^{-2}-v^{-2}},
      \qquad \chi(z)=z^{p-1}.

$$
Choose $t\in\mathbf F_p^\times\setminus\{\pm1\}$ and $z\notin\mathbf F_p$ with $z^2\ne-1$. For the cross-ratio with pairs $(1,z),(t,tz)$ in the numerator and $(1,t),(z,tz)$ below, the initial coefficient is proportional to

$$
         2G(1,z)-1-\chi(z)=\frac{(1+z^{-2})(1-\chi(z))}{1-z^{-2}}\ne0 .

$$
Upon simultaneously rotating all labels by $r$, the leading term is multiplied by $\chi(r)$. Thus the rational Cartan projector retaining $\chi,\chi^{-1}$ preserves it. The CM value projects to zero by its geometric $\mu_e$-symmetry. Norming the projected class by the scalar subgroup multiplies by a $p$-unit. For the resulting geometric $W$-unit the valuation of its logarithm in the good completion is therefore **exactly**

$$
                            \nu-1+\frac{j_0}{N},\qquad
                 j_0=\theta N+p-1 .                                    \tag{1}

$$
All other projected geometric units have valuation at least (1).

The faithful rotation component of the integral permutation module on the $p+1$ lines has rank one over $\mathbf Z_{p^2}$: the rotations act regularly modulo scalars and the two $p$-conjugate characters of $W$ are distinct. Equation (8) of the cited cross-ratio calculation is an actual identity up to roots of unity after the twelfth power of the scalar norm. Its explicit line vector has nonzero reduction on this component. Nakayama on the permutation module thus gives integral generation on its entire $W$-summand before evaluating the neighbors, and consequently on its image. This justifies the assertion about every projected neighbor, including the assertion prior to reducing modulo $p$. Center and twelfth powers introduce only $p$-units.

The canonical local $p^{\nu-1}$-root is defined on the projected principal unit via logarithm and exponential, because $j_0/N>1/(p-1)$. It commutes with descent to the actual projective completion. For the explicit tuple this root is **not** a local $p$-th power. In $M$ a $p$-th power principal unit at discrete depth less than $Np/(p-1)$ has depth divisible by $p$ (binomial expansion, including the threshold case in the source unit). But $j_0<Np/(p-1)$ and $j_0\not\equiv0\bmod p$: modulo $p$ it is $-1-\theta$, with rational denominator prime to $p$ and numerator of absolute value at most five after clearing that denominator. This remains a nonpower in the projective completion since it is already a nonpower after extending to $M$.

## The normalized units still have zero type value

We show this for the full canonical $p^{\nu-1}$-root of each projected unit, including all conjugates. When $\nu=1$ the preceding cross-ratio theorem applies directly. For $\nu>1$, keep the CM model and the tame short-equation scaling and divide the deleted coefficient $A$ by $p^{\nu-1}$. It gives another local short equation with the same closed fibre, tame descent and marked residual representation; the good $p$-point matching gives the same CM labeling for both models, even before twisting the equations back. Its small coefficient has valuation $1+\theta$. The resulting local curve has depth exactly one by R1743 and is of the same prescribed type. Its nonzero first anti-Cartan character therefore spans the original $\ell_\tau$ upon restriction to $M$, by the one-dimensional type-tangent theorem. No global lift of this depth-one comparison model is required.

If $\theta\ge1/2$, every normalized logarithm has valuation $\ge\theta+(p-1)/N>1-\theta-(p-1)/N$. This exceeds the break (3) of the comparison model. For $\theta=1/3$, let $B_\theta=1-\theta-(p-1)/N$. In the proof of (4)–(5) of the cross-ratio calculation, the normalized log of the curve of depth $\nu$, modulo terms of valuation $>B_\theta$, is the **same linear-in-$A/p^\nu$ term** as the log of the depth-one comparison curve. Explicitly, terms of first degree in $A$ divide exactly by $p^{\nu-1}$. Terms of degree at least two in the integrated small coefficient have valuation at least $2(\nu+\theta)+n/N-v_p(n)-(\nu-1)>1$ after normalization. Replacing a displacement by its linear term, and replacing a relative ratio by its logarithm, has normalized error of valuation at least $2(\nu-1+\theta+(p-1)/N)-(\nu-1)>B_\theta$; the undivided good invariant differential has unit constant term. The corresponding estimate before dividing by the one parameter of valuation $1/N$ follows from the displacement valuation $\nu-1+\theta+p/N$. Thus the good-label substitution and $W$-projection in (5) apply with the same $G$ and $A/p^\nu$. The depth-one computation (6)–(7) kills this very term. This proves vanishing of the normalized geometric units in all cases.

## Descent to the ordinary class group

At an integral $J$, the cross-ratios are units away from $p$: after potential good reduction at $q\ne p$, the nonzero $p$-points stay distinct on the Kummer line up to sign, so the cross-ratio is a unit. At $p$ equation (2) of the cited computation and uniform valuations of pairwise differences give units as well. This applies to all translates. For the neighbors themselves, take good minimal models for the isogeny over a further finite local extension. At a place above $p$ every one of the $p-1$ nonzero kernel parameters has valuation $1/N$, by the CM matching (1) of the cross-ratio calculation. The reduced degree-$p$ isogeny has connected kernel of rank $p$ on the supersingular fibre. Its formal series thus has Weierstrass degree $p$; comparing the derivative at zero with the product of its nonzero kernel parameters gives $v(d\varphi)=(p-1)/N$ for the minimal invariant differentials. Normalizing the quotient differential by pullback to the source therefore gives the same discriminant valuation $12(p-1)/N$ for every neighbor. All their ratios are units, also when descent inertia has index three and has several orbits on the lines. At any other prime of potential good reduction the degree is invertible in the residue field and the derivative on good minimal models is a unit. The ordinary unit $W$-part over $F$ is a free rank-one $\mathbf Z_{p^2}$-module through the rotations. Indeed Dirichlet's place representation is induced from complex conjugation with the trivial summand removed, and $W$ has a one-dimensional fixed space under complex conjugation. The $W$-summand has no root-of-unity torsion. On this block the integral normalizer algebra is $M_2(\mathbf Z_p)$: rotation multiplication gives $\mathbf Z_{p^2}$, and multiplication operators together with those times Frobenius give all endomorphisms after reduction modulo $p$, hence integrally by Nakayama. In particular a nonzero equivariant localization on the irreducible rational $W$-summand is injective there, without a general Leopoldt hypothesis. Hence its nonzero geometric submodule has the form $p^aU_W$. By (1) the local $p$-divisibility of the explicit test unit is exactly $\nu-1$, giving $a\le \nu-1$. For every unit of $U_W$ its $p^a$-power belongs to $S_W$; its localization modulo $p$-th powers is obtained by taking at most $a$ divisions of that geometric unit. The preceding calculations kill even the full $\nu-1$ divisions. The completion of $F$ has ramification index dividing $p+1$ (its tame rotation inertia is a subgroup of the group of order $p+1$), hence does not contain $\mu_p$. There is therefore no local $p$-torsion ambiguity in these divisions. By equivariance the other unit isotypic components have zero value as well.

For $V_\varnothing$ of the virtual-unit criterion, the canonical exact sequence is

$$
 0\longrightarrow\mathcal O_F^\times/\mathcal O_F^{\times p}
 \longrightarrow V_\varnothing
 \longrightarrow \mathrm{Cl}(F)[p]\longrightarrow0,\qquad
 [x]\longmapsto [\operatorname{div}(x)/p].

$$
Thus the canonical induced functional on $\mathrm{Cl}(F)[p]$ is computed from an actual ideal $\mathfrak a$ with $\mathfrak a^p=(x)$ by $\ell_\tau(\operatorname{loc}_p x)$, after removing local $p$-multiples of valuations as usual. It is independent of the generator and representative. Ordinary units alone cannot supply a nonzero value even when the geometric subgroup has positive $p$-index. A nonzero class-group component is necessary but no nonzero value on that component is asserted. The integral hypothesis is used in the global saturation argument; for an unrestricted true pole the local computation (1) still holds, but an arbitrary neighboring ratio need not be an ordinary unit. No uniform exceptional-prime bound is obtained here.