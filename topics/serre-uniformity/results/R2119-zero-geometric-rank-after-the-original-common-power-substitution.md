# R2119 supplement. Zero geometric rank after the original common-power substitution

**Status: proved.** Put $A_c:y^2=x^3+c^2$ for $c\ne0$. For either $m(t)=2t(t+1)$ or $m(t)=2t(t-1)$, and for every $P=p^h$ with $p>37$ prime and $h\ge1$,
$$
\operatorname{rank} A_{m(x^P)^2}(\overline{\mathbf Q}(x))=0.
$$
The statement concerns the actual opposite Mordell target in [the original double-depth descent](R2119-a-specific-Mordell-curve-from-the-original-double-depth-character.md). It gives no upper bound on the rank of an individual rational specialization. The following proof includes the identification of the matched targets and the entire geometric argument; no assertion about specializations is used.

Source: the corrected complete note [the original cubic quotient and Mordell curve](../notes/2026-12-08-the-cubic-quotient-of-the-diagonal-character-and-a-mordell-curve-at-every-original-pole.md), commit70eeb50de0e4150ad624739a4b91f16ffb394d9a/blobad53e594a638cde0dc105b0c95bbc7087478d4ec, fully read and checked by root. In particular the CM-center argument below uses the equality $\operatorname{End}_L H^1=L$, rather than an unjustified field-intersection assertion.

## The matched negative-square inputs

In the notation of R2112 take coprime positive $u,v$ prime to six with $u\ne v$, and put $U=u+v$, $V=u-v$, $S=UV$. Suppose that the oriented class $b$ is one of $U/V$ and $V/U$, and that $J=-432 S^2/(uv)^2$. In the rational cube-class group, $[J^{-1}]=[4(uv)^2UV]$. Thus the two specified targets from the original descent are exactly
$$
  A_{(2uvU)^2},\qquad A_{(2uvV)^2}.                               \tag{A}
$$
These are statements about the side selected by the actual $b$. On writing $t=u/v$, the corresponding class is $m(t)^2$ where $m(t)=2t(t+1)$ or $2t(t-1)$.

There is no nontorsion section of either curve $A_{m(t)^2}$ even over $\overline{\mathbf Q}(t)$. Trivializing the cubic twist uses the cover $z^3=2t(t\pm1)$. Its smooth projective model is $C:Y^2=X^3+4$ via $X=2z$, $Y=2(2t\pm1)$, sending the branch at infinity to the origin. The deck transformation $z\mapsto\zeta_3 z$ is $[\zeta_3]$ on $C$. A section of the target, on this cover and after undoing the cubic twist, gives a morphism $\phi:C\to A_1$ satisfying $\phi([\zeta_3]P)=[\zeta_3^{-1}]\phi(P)$. After subtracting the constant $\phi(0)$ this is a homomorphism of elliptic curves. Its differential at zero would intertwine two distinct cube roots of unity in characteristic zero and hence is zero. Thus the homomorphism vanishes, and the constant is fixed by $\zeta_3$, hence is three-torsion. This proof rules out a section as a source of (A); it does not bound rank after specialization.

## The actual common-power substitution on the matched curve

R2112's [common-power section theorem](R2112-common-power-sections-over-the-original-division-towers.md) determines the sections on the original two-point source. Here the target is the opposite Mordell twist in (A). For every $P=p^h$ with $p>37$,
$$
            \operatorname{rank} A_{m(x^P)^2}
                      \big(\overline{\mathbf Q}(x)\big)=0.       \tag{B}
$$
This addresses the actual substitution $u/v=x^P$. As before, (B) puts no upper bound on the rank of an individual number-field specialization.

For $d=p^j\mid P$ write $C_d$ for the smooth projective model of $z^3=2x^d(x^d\pm1)$. Its deck transformations in the original affine equation are $\mu_d$ on $x$ and $\mu_3$ on $z$. Its cubic cover of the $x$-line has $d$ simple finite roots, and at both zero and infinity the branch exponent modulo three is the same $a\in\{1,2\}$ congruent to $d$. In particular its genus is $d$. For $j\ge1$ quotient by the order-$p$ subgroup acting on $x$ gives $C_{d/p}$. The new summand of $H^1(C_d,\mathbf Q)$, the complement to this quotient under the character idempotent, has dimension $2\varphi(d)$. Only primitive $\mu_d$-characters occur there and the $\mu_3$-action is nontrivial, since the whole $\mu_3$-quotient has genus zero. The joint rational group algebra on the new summand is therefore the field $L=\mathbf Q(\zeta_{3d})$ acting with rank one. Its idempotent also defines the corresponding abelian subvariety $B$ of the Jacobian up to isogeny.

If $A_1$ were an isogeny factor of $B$ over $\overline{\mathbf Q}$, its isotypic part would be stable under $L$. The rank-one $L$-module has no proper nonzero $L$-submodule, so $B$ would be isogenous to $A_1^{\,e}$, $e=\varphi(d)$. The action on $H^1(B,\mathbf Q)$ is faithful. This is a one-dimensional $L$-vector space, so its $L$-linear endomorphisms are precisely $L$. The center $M$ of $\operatorname{End}^0(B)=\operatorname{Mat}_e(M)$ commutes with $L$ and hence lies in this same copy of $L$. Since a field has only two primitive cube roots of unity, the deck cube root and its inverse are precisely the two roots in this center. The deck transformation would act with only one eigenvalue on $H^{1,0}(B)$.

In fact both eigenvalues occur. One may compute their multiplicities on $C_d$ by using the normalized affine equation $w^3=x^a(x^d\pm1)$ after a constant scaling. Put $n=a+d$, $3\nmid n$. Holomorphic differentials with deck character $\zeta_3^{-1}$ are the $x^i\,dx/w$ with $i\ge0$ and $3i+4\le n$. Those with character $\zeta_3^{-2}$ are the $x^i\,dx/w^2$ with $i\ge0$, $i\ge1$ if $a=2$, and $3i+4\le2n$. These inequalities follow from the order of each differential at the totally ramified points over zero and infinity, while at the other branch points the numerators are regular and $dx$ has order two. Conversely writing an eigenform as a rational function of $x$ times $dx/w^k$ shows it cannot have a denominator away from infinity, including at a simple branch point. The two multiplicities, in this order, are $((d-1)/3,(2d+1)/3)$ for $d\equiv1\bmod3$ and $((d+1)/3,(2d-1)/3)$ for $d\equiv2\bmod3$. In each slot subtracting the corresponding multiplicity for $d/p$ gives a strictly positive integer: the smaller possible difference is at least $(d-2d/p-2)/3>0$ for $p>37$. The quotient pullback preserves the actual deck action, so these are the multiplicities on the new summand. Thus $B$ has no $A_1$-factor. The remaining $d=1$ quotient is exactly the curve already considered above, whose available holomorphic eigenvalue is opposite to that required by $A_{m^2}$. Subtracting the constant image at infinity from a putative section gives a Jacobian homomorphism and proves (B).
