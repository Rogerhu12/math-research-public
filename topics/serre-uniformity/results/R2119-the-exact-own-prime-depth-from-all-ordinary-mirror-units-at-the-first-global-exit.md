# The exact own-prime depth from all ordinary mirror units at the first global exit

Status: **Proved**.

Assume integral $J$, full residual nonsplit normalizer $\Gamma$, $p>37$, and nonquadratic own-prime type of defect three, four or six. Let $L=\mathbf Q(E[p])$, $F=\mathbf Q(\mathbf P E[p])$, $W$ be the anti-Cartan plane and $V=W^\vee(1)$. On the full marked Cartan $k^\times$ for $k=\mathbf F_{p^2}$, the lifted $V$ has the two angular characters $r^2,r^{2p}$; write $e_V$ for its integral central projector. Let $h$ be the global attained Cartan depth and $\nu$ the local depth. Put
$$
 U_V=e_V(\mathcal O_L^\times\otimes\mathbf Z_p),\qquad
 d_V(L)=\max\{b\ge0:\operatorname{loc}_p U_V
                \subseteq p^b\textstyle\bigoplus_{w\mid p}
                         (\mathcal O_{L_w}^\times)^\wedge_p\}.
$$
The local module is completed multiplicatively at $p$, written additively. In particular $p^b$ means taking $p^b$-th powers. The definition uses all the $p$-places of the same marked $L$.

At the first global exit $h=1$ one has the exact identity
$$
                              \nu=1+d_V(L).                           \tag{1}
$$
All three nonquadratic types and all their allowed depths are included. When $b=\nu-1>0$, the ordinary class group of $L(\mu_{p^b})$ has a quotient $(\mathbf Z/p^b)^2$ obtained by adjoining roots of the actual ordinary units of $L$ in $U_V$. All primes above $p$ split there and the residual conjugation type of the quotient is $W$. In particular, multiplicity of $W$ in $\mathrm{Cl}(F)[p]$ is positive already if $b>0$. When $h$ is arbitrary, let $\mathcal S_V$ be the integral sublattice generated in $U_V$ by the projected Siegel values $g_{A/p}^{12p}$ of R1735. This sublattice is nonzero, and with $\mathcal S_V=p^\alpha U_V$ one has the more general formula
$$
                \alpha+d_V(L)=\nu-1,\qquad
                \alpha=0\ (h=1),\quad \alpha\ge1\ (h>1).            \tag{2}
$$
All the arithmetic definitions in (1) concern the field, its full residual marking and ordinary units. In particular the denominator of a regulator ratio or a chosen one-dimensional local direction is not needed.

## A single integral copy before specialization

Work in the point-label module $P=\mathbf Z_p[(k^\times)/\{\pm1\}]$. We label Siegel values as functions of a nonzero marked point, transporting columns or rows consistently with the represented torsion point as in R1735 §§1–2. In $P$ write $[u]_{\rm lab}$ for the basis element for $\{\pm u\}$. The two Cartan eigenlines of $e_V P$ form one copy of $V$, since the Cartan acts regularly modulo the signs on the labels, and the geometric Frobenius involution exchanges the two lines. Over $\mathbf Z_{p^2}$ the Fourier coordinates are integral with unit denominators. In particular $e_V P$ has rank two over $\mathbf Z_p$, its reduction is absolutely simple for $\Gamma$.

For each genuine cross-ratio of four distinct Kummer points, pair the labels with signs $\delta$ as numerator and denominator and form
$$
 B_U=\sum_{\text{pairs }(u,v)}\delta
                 ([u+v]_{\rm lab}+[u-v]_{\rm lab}).
$$
The map $G:P\to$ completed values, $[u]_{\rm lab}\mapsto g_{u/p}^{12p}$, satisfies
$$
                            12p\,U=G(B_U) .                          \tag{3}
$$
Here the group law for values is written additively. Indeed the sigma addition formula expresses $x(P)-x(Q)$ as the product of the two sigma factors of $P\pm Q$ divided by the squared singleton factors, with a common sign and lattice normalization. In the Klein definition multiplying $\sigma(z)$ by $\exp(-\eta(z)z/2)$ preserves this identity since the real-linear quasiperiod extension makes $\eta(z)z$ a quadratic form. Passing from Klein forms to $g$ multiplies every factor by the same $\eta(\tau)^2$, so the four differences in the cross-ratio cancel those constants; the singleton factors also cancel. The $12p$-th powers remove all integral label-change multipliers. This is an identity of level functions, hence survives specialization. See D. Kubert, *The logarithm of the Siegel function*, Compositio Math. **37** (1978), p. 321, (1.1), [primary paper](https://www.numdam.org/article/CM_1978__37_3_321_0.pdf), and the label translation formula in [R1735](R1735-original-Siegel-Kato-integral-unit-index-and-first-Cartan-exit.md).

One has
$$
  e_V B_U\in p\,e_VP\ \text{for every tuple},\qquad
  \langle e_V B_U/p: U\text{ any tuple}\rangle_{\mathbf Z_p}=e_VP. \tag{4}
$$
For the coordinate of angular index two this says the sum of the Teichmüller squares of the signed pair sums and differences belongs to $p\mathcal O_{K_0}$, with at least one exact valuation one. Divisibility follows from the parallelogram identity in $k$ and the singleton cancellations. To see sharpness use Teichmüller lifts $\langle u\rangle$ and put $A=\langle u\rangle^p,\ B=\langle v\rangle^p$. In the unramified coefficient ring
$$
 \langle u\pm v\rangle^2\equiv(A\pm B)^{2p}\pmod {p^2};
$$
raising any lift of $(u\pm v)^p$ to the $p$-th power gives the same answer modulo $p^2$ as the Teichmüller lift. The interior even binomial coefficients $\binom{2p}{a}$, $0<a<2p$, are divisible by $p$ because $a\ne p$. The pure endpoints cancel. After dividing by $p$ and reducing one obtains a polynomial in the four variables $u^p,v^p,r^p,s^p$ of degree at most $2p$ in each variable. Its mixed monomial $(u^p)^{2p-2}(v^p)^2$ has coefficient $2\binom{2p}{2}/p=2(2p-1)\ne0\bmod p$, contributed by the unique $(u,v)$ pair. Multiplying by the four variables and the twelve signed differences ensures a permitted tuple and leaves degree $<p^2$ in every variable. Evaluation over $k$ therefore supplies a nonzero value. The second angular coordinate is the unramified conjugate. Translates span the reduction by absolute irreducibility, giving (4) by Nakayama.

These assertions use the Fourier coordinate **on the basis labels** (its scalar factor is $1$ or a fixed unit, according to projector normalization). Thus evaluating $G$ after (4) and cancelling exactly one $p$ in (3) shows that the projected cross-ratios generate precisely $\mathcal S_V$. There is no remaining $p$ factor in this identity. Globally $e_V$ removes roots of unity: the only possible $p$-primary torsion is $\mu_p$, with one-dimensional determinant character. For the corresponding local assertion at a single local model, use the permutation of all translated tuples, equivalently the induced target from its actual decomposition group $D$ to $\Gamma$. The local $p$-power torsion is again $\mu_p$ in the tame comparison field; $\operatorname{Hom}_D(V,\mu_p)=0$ since $W$ has no trivial constituent on the local rotations. Frobenius reciprocity removes this torsion in the projected induced array. Thus the cancellation is valid also for the local model alone, including local index three. It does not require every global relabeling to act as an automorphism at one fixed place.

## The global primitive image at h=1

The global $G$ just used maps the $V$-block into the ordinary units for integral $J$. This follows immediately from (3)–(4) and the ordinary-unit property of the true cross-ratios. Alternatively each $g_{A/p}^{12p}$ is a unit away from $p$ on integral $J$, and the permutation module of valuations at $p$ has no $V$-component: the same local inertia contains central scalars with nontrivial square. This also deals with three $p$-places. Dirichlet's theorem gives one $V$ in the free global units, since complex conjugation fixes a single line. The integral ordinary block $U_V$ is thus a rank-two lattice with absolutely irreducible reduction and no $p$-torsion.

We recall the specialization-independent transformation in R1735 §§2–4. The $12$-th powers $g_{A/p}^{12}$ live at full level $p^2$. Over the field of the residual marking the Kummer action of a matrix $1+pB$ on these roots of $g_{A/p}^{12p}$ is the quadratic form in $A$ obtained from the alternating Weil pairing of $A$ and $BA$, with a common nonzero scalar in $\mathbf F_p$ and the fixed Weil-pairing convention. Scalar $B$ contributes zero. Projection to the two Cartan angles $2,2p$ eliminates the Cartan $B$ part (whose form is a multiple of the norm); it detects exactly the anti-Cartan part of $B$. Indeed writing $B(x)=b x^p$ gives a nonzero pair of conjugate square forms when $b\ne0$. The map from the anti-Cartan plane into those forms is an isomorphism. This is the explicit congruence action proved at level $p^2$, with the determinant and transpose fixed there. It applies also over a local characteristic-zero field containing the marked $p$-points, as it is an identity before specialization of the level functions.

At $h=1$ the first exit has nonzero anti-Cartan restriction to $G_L$: inflation from $\Gamma$ cannot give a nonzero class since $p\nmid|\Gamma|$. The image of that restriction is a nonzero $\Gamma$-submodule of $W$, hence the whole plane. The preceding Kummer action therefore gives both independent mod-$p$ classes in the global ordinary $V$-block. It follows that $\mathcal S_V=U_V$. When $h>1$ every $B$ in the marked residual kernel is in the residual Cartan algebra, so the same law gives $\mathcal S_V\subseteq p U_V$. Both arguments use the fixed optimal marking, and the actual first exit rather than a nonzero coboundary from a change of lift.

## Transport from the local depth-one comparison

Use the working disk and angular convention of [the all-depth bound](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md). Put $N=p^2-1$, $M=\mathbf Q_{p^2}(\pi)$, $\pi^N=p$, $\theta=1/3,2/3$ or $1/2$. The actual small good coefficient is $T$, $v(T)=\nu+\theta$, with the retained coefficient and twisting identification fixed. Put $T_1=p^{1-\nu}T$, so $v(T_1)=1+\theta$. This is a true local model over $\mathbf Q_p$ with the same defect and residual marking, obtained by scaling the deleted coefficient in the original compatible short equation by $p^{1-\nu}$ before the same tame good change of variables. Its reduced $c_4,c_6$ valuations retain the same minimal additive type: the retained coefficient is fixed, the deleted coefficient still lies in the local table, and the unit in the good discriminant stays a unit. The exact local-depth criterion of the type calculation gives local Cartan depth one here, for both cubic orientations and for Gaussian. The working-disk marking transports this model and the original to the same marked good center. This is a local comparison, with no global rationality or global-image hypothesis on the new model.

At depth one on this local model the mod-$p^2$ anti-Cartan Kummer action above is nonzero even after removing the mod-$p$ marking. Otherwise the local exit would be inflated from the prime-to-$p$ residual decomposition group and cohomologically zero, allowing a change of lift into the Cartan normalizer modulo $p^2$, contrary to depth one. Extending to the comparison field $M$ preserves any such nonzero elementary $p$-class since the extra degree is prime to $p$. Consequently some projected cross-ratio of this local model is a nonpower in the chosen local field after passing to $M$, by (3)–(4). At least one chosen tuple suffices; one may relabel a nonzero component of the induced array to make it the selected place.

For each tuple let $Y_j(T)$ be the angular projection of $\log(U(T)/U(0))$, $j=2,2p$. The center constants are killed multiplicatively in the projected completed units by the $\mu_6$ or $\mu_4$ label action; both indices are nontrivial on this subgroup. The normalized units on the actual disk belong to the exponential neighborhood, by the multiplicative bounds of the all-depth theorem. Their coefficients $c_{j,n}=[T^n]Y_j$ belong to $K_0\pi^j$ and satisfy
$$
                 v(c_{j,n})\ge S-nD_0,\quad
                 S=(p+1)/N,\qquad D_0=1+2/N .                     \tag{5}
$$
On cubic disks the $2p$-terms have $n=1\bmod3$ and the $2$-terms $n=2\bmod3$; on Gaussian disks both have $n$ odd. The pure angular congruence in (5) gives
$$
 v(c_{2p,1})\ge-1+2p/N,\quad v(c_{2,1})\ge 2/N,\quad
 v(c_{2,2})\ge-1+2/N .
$$
For the last inequality use $p-3>2$. Put $t_1=1+\theta$. A cubic $j=2$ quadratic term at $T_1$ has valuation at least $1+2\theta+2/N>p/(p-1)$; the Gaussian $j=2$ linear term has valuation at least $1+\theta+2/N>p/(p-1)$. In both types all remaining terms other than $j=2p,n=1$ are deeper than $p/(p-1)$: for cubic $n\ge4$ use $S+4(1/3-2/N)>p/(p-1)$ and for Gaussian $n\ge3$ use $S+3(1/2-2/N)>p/(p-1)$. These estimates increase with $n$ and apply termwise to convergent series.

Accordingly for every projected tuple its evaluated logarithm $Y=Y_2+Y_{2p}$ satisfies
$$
 p^{1-\nu}Y(T)\equiv Y(T_1)\equiv c_{2p,1}T_1
                    \pmod{\{x\in M:v(x)>p/(p-1)\}}.                \tag{6}
$$
In the first comparison the term of degree $n$ acquires a factor $p^{(n-1)(\nu-1)}$, which does not affect the linear term or lower any other valuation. For each tuple the three expressions in (6) are deeper than $1/(p-1)$. The normalized local root is therefore given by exponentiation, and the error in (6) is a local $p$-th power after exponentiation. Some $Y(T_1)$ represents a nonpower by the preceding Kummer calculation. For this tuple $v(c_{2p,1})=-1+2p/N$ since its next possible value is at least $2p/N$, which would make (6) a power. The normalized grade is exactly $\theta N+2p$; it is nonzero modulo $p$ and below $Np/(p-1)$. Thus the normalized geometric plane is genuinely nonzero modulo $p$ in the type direction attached to the depth-one reference. None of the argument requires a common valuation of distinct original $p$-places.

Every projected tuple at the original curve is locally divisible by $p^{\nu-1}$, at every $p$-place by transported labels, and some tuple fails divisibility by $p^\nu$ at the selected place. These statements descend from $M$ to each original completion because norm and restriction compose to its prime-to-$p$ degree, or by applying exponential to the original logarithm. There is no torsion ambiguity in the $V$-part of the array, and all normalized units on the actual disk are inside the exponential neighborhood. By (3)–(4) these conclusions apply to $\mathcal S_V$. In particular $\mathcal S_V$ is nonzero. The integral $\Gamma$-image on $U_V$ contains $M_2(\mathbf Z_p)$: this holds after reduction by absolute irreducibility and then by Nakayama. Its stable nonzero sublattice is therefore $p^\alpha U_V$ for some $\alpha\ge0$. Subtracting the exact local depths now gives (2), hence (1). Finite local $p$-power tests on a unit basis compute $d_V(L)$ successively and terminate by the nonpower just proved.

## Ordinary class consequences

When $b=d_V(L)>0$, two independent global unit directions in $U_V$ modulo $p$ become local $p^b$-th powers at every place above $p$. Over $L_b=L(\mu_{p^b})$ the units supply a free Kummer quotient $(\mathbf Z/p^b)^2$. Indeed the level-one Kummer extension of the two directions over $L$ has absolutely irreducible type $V^\vee(1)=W$. It cannot intersect the cyclic extension $L_b/L$ nontrivially: an intersection is $\Gamma$-stable, hence would be the full elementary rank-two extension. In particular no primitive unit direction becomes a $p$-th power over $L_b$. Independence at every higher exponent follows by cancelling the common $p$-power of a relation and absorbing the resulting roots of unity over $L_b$ as in [the ordinary mirror theorem](R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md). Actual global unit products modulo $p^b$ represent the two integral projected directions. Local divisibility gives total splitting above $p$ and the unit radicals are unramified away from $p$, giving the ordinary class quotient. At level one the class quotient of $L$ already has type $W$; its scalar invariants identify with the $W$-part of the ordinary class group of $F$ by prime-to-$p$ norm and restriction. Thus at $h=1$ the exact $b=\nu-1$ enters the class quotient with no unknown unit index. This does not give an absolute bound on the size of $p$ for changing fields.
