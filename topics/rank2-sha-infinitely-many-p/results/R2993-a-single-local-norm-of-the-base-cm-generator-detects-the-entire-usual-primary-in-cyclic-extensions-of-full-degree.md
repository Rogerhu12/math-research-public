# R2993 — A single local norm of the base CM generator detects the entire usual primary in cyclic extensions of full degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-local-norm-of-the-base-cm-generator-detects-the-entire-usual-primary-in-cyclic-extensions-of-full-degree.md)。以下保留全部证明正文。

# A single local norm of the base CM generator detects the entire usual primary in cyclic extensions of full degree

Keep the [two integral formal maps](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md) $f_A,f_C$ and the same split primes for $E_1$ and the coefficient $225$ target. Thus $L_b=\mathbf Q_p(P_b)$ is the full connected division extension at $\pi^b$ and $\pi$ is the arithmetic Frobenius generator at the chosen prime. In particular $\pi$ is a uniformizer of the **base** $\mathbf Q_p$, of valuation $\varphi(p^b)$ in integer units of $L_b$. Use the actual formal group $\mathcal F=\widehat E_1$ and the points
$$
          Q_{D,b}=f_D(P_b),\qquad
          M_{D,b}=L_b\big([\pi^b]^{-1}Q_{D,b}\big),\qquad D=A,C .
$$
One root suffices here. The two extensions over $L_b$ are cyclic of order dividing $p^b$. Write $o_{D,b}$ for the order of $\pi$ modulo $\operatorname N_{M_{D,b}/L_b}M_{D,b}^{\times}$ in $L_b^\times$. Then for every $b\ge1$,
$$
         o_{C,b}=p^b,\qquad
         o_{A,b}=p^{(b-t_p)_+},\qquad
               t_p=v_p\big((U_A/U_C)'(0)\big).                           \tag{1}
$$
Furthermore $[M_{A,b}:L_b]=p^b$ for **every** $b\ge3$ at all sufficiently large primes in the specified family, regardless of finiteness. In particular non-normhood of $\pi$ at any one of these full-degree layers is equivalent, with the existential quantifier on the layer, to finiteness of the whole usual $p$-primary of $E_{225}/\mathbf Q$.

## Kummer evaluation is primitive and kills the torsion

Write $L=L_b$ and $\mathcal T=\mathcal F[\pi^b]$, a constant cyclic group of order $p^b$ over $L$. Kummer theory and local reciprocity give an isomorphism
$$
   \mathcal F(\mathfrak m_L)/[\pi^b]\mathcal F(\mathfrak m_L)
                \ \xrightarrow{\ \sim\ }\
     \operatorname{Hom}_{\rm cont}(L^\times,\mathcal T).                 \tag{2}
$$
Indeed the map takes a point $Q$ to $a\mapsto\operatorname{rec}_L(a)W-W$ in formal group notation with $[\pi^b]W=Q$. Such division points over an algebraic extension exist in the open disk by the finite flat division series (or by ordinary connected division). They differ by $\mathcal T$, so their field is abelian over $L$, and injectivity follows by local reciprocity. For surjectivity compare orders. The formal group has $\mathbf Z_p$-rank $[L:\mathbf Q_p]$ by its deep logarithm and torsion exactly $\mathcal T$ by the connected division degrees. On the other side $L$ does not contain $\mu_p$. To see this, the Galois character on connected torsion is the cyclotomic character divided by the unramified étale character, whose Frobenius is $\bar\pi$ on the ordinary $p$-adic slot. Its reduction is nontrivial: $\bar\pi\equiv1\bmod\pi$ would force $\pi+\bar\pi=1$ by the Hasse bound, contrary to the fixed congruence on the generators. Since $L$ is totally ramified the unramified character remains nontrivial there, and the connected character on $\mathcal T$ becomes trivial. Thus the pro-$p$ completion of $L^\times$ is free of rank $[L:\mathbf Q_p]+1$, giving the same cardinality on both sides of (2).

Evaluation at $\pi$ in (2) surjects onto $\mathcal T$. In fact $\pi$ is primitive in the pro-$p$ completion. Otherwise it is a $p$th power in $L$ by the local multiplicative decomposition. But $X^p-\pi$ is Eisenstein over $\mathbf Q_p$, and the field of a root cannot contain $\mu_p$ by its degree, hence is not Galois. It cannot be contained in the abelian field $L$. This proves primitivity, even though the valuation of $\pi$ in $L$ can have large $p$-divisibility.

The evaluation kills all formal torsion in $L$. A $\pi^b$-division of such torsion lies in the connected $\pi^{2b}$-division field. On that field the restriction of $\operatorname{rec}_L(\pi)$ acts by base reciprocity of $\operatorname N_{L/\mathbf Q_p}\pi=\pi^{[L:\mathbf Q_p]}$, hence trivially. Indeed $[\pi](t)\equiv t^p\bmod\pi$, $[\pi]'(0)=\pi$, so this is the Lubin–Tate tower for the specific base uniformizer $\pi$. These uses of local reciprocity, its norm compatibility and the uniformizer normalization are as in [Milne, Class Field Theory, Chapter I](https://www.jmilne.org/math/CourseNotes/CFTc.pdf).

## The exact character quotient

Write $\partial_\pi$ for the evaluation just constructed. Reciprocity is equivariant under $\operatorname{Gal}(L/\mathbf Q_p)$ and the argument $\pi$ is fixed by this group. Therefore $\partial_\pi$ is equivariant with values in the tautological $\mathcal T$. It factors through the logarithm by the torsion assertion. In particular it factors further through the tame projector $e$ and kills $s-\gamma$ for $sP_b=[\gamma]P_b$ as in the two-map calculation. We obtain a surjection
$$
                \mathcal L_b/(s-\gamma)\mathcal L_b\to\mathcal T .
$$
The source is cyclic of order $p^b$ on the reference logarithm by that calculation. Thus this map is an isomorphism, and even the relative value of the two Kummer symbols is determined:
$$
            \partial_\pi Q_{A,b}=
                [(U_A/U_C)'(0)]\,\partial_\pi Q_{C,b}.
$$
The order of the symbol is exactly the order of the corresponding local reciprocity element on the indicated division field by its faithful action by translations. The norm theorem gives (1).

## No drop in the degree at high layers

Write $\lambda_p$ for the original unary Weierstrass degree. On the strong ray $U_A/U_C$ has content zero and $\lambda_p\le(1/2+o(1))p(p-1)$ by the [true quotient comparison](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md), the [signed physical identity](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md) and the [conductor-$p^3$ endpoint estimate](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md). Thus for $b\ge3$ the series $(U_A/U_C)(T)/T$ has first residual degree $\lambda_p-1<p^{b-1}$. In the group ring modulo $p$, $s/\gamma-1$ is $s-1$ with exact nilpotence index $p^{b-1}$. The target logarithm is therefore nonzero modulo $p\mathcal L_b$ by the free reference basis. In particular $p^{b-1}Q_{A,b}$ cannot belong to $[\pi^b]\mathcal F(\mathfrak m_L)$, since its projected logarithm would then imply $x_{A,b}\in p\mathcal L_b$. Its class before multiplication has order $p^b$ in (2), so the division extension has full degree.

The norm test separates a particular base element from the degree of the field. Showing failure of this norm at infinitely many different base primes is still required.
