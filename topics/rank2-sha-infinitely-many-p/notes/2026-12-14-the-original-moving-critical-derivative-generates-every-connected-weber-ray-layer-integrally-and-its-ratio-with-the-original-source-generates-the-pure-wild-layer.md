# The original moving critical derivative generates every connected Weber ray layer integrally and its ratio with the original source generates the pure wild layer

Let $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, and let $G$ be the original conductor-ninety rational function. For every sufficiently large split marked $p$ put $e=p-1$ and use the genuine moving function
$$
                 \Theta_p(Z)=\partial^{p-1}G(Z)/(p-1)! .
$$
For $r\ge1$ take a point $T_r$ of exact annihilator $(\pi^r)$ on the connected axis, put $E_r=e p^{r-1}$ and $h_r=E_r/6$. Then $\Theta_p(T_r)$ generates the entire degree-$h_r$ Weber ray field $K_{(\pi^r)}$ over $K$. At the marked completion it generates the full ring of integers and is a uniformizer. The corresponding global monic minimal polynomial is Eisenstein at $\pi$; its next-to-leading coefficient is exactly
$$
               -\frac16 x_p^{r-1}(x_p-1)L_p,\qquad
       x_p=\pi^p/t(\pi),\qquad L_p=\Theta_p(O).                        \tag{1}
$$
Its constant coefficient has marked valuation exactly one. This is an algebraic minimal polynomial for the original critical value in its trace coefficient. The construction uses no $p$-adic logarithm.

For $r\ge2$ put
$$
        Y_r=\frac1{h_1}\sum_{a\in\mu_{p-1}/\mu_6}
                \left(\Theta_p([a]T_r)/G([a]T_r)+a_p\right),
             \qquad a_p=p+1-\#E(\mathbf F_p).
$$
Here the group is the canonical tame subgroup in $(\mathcal O_K/\pi^r)^\times/\mu_6$. The element $Y_r$ generates the pure degree-$p^{r-1}$ wild subfield, and
$$
                         v_\pi(Y_r)=6/p^{r-1}.                         \tag{2}
$$
In particular when $6m-p^{r-1}n=1$, the element $Y_r^m/\pi^n$ is a uniformizer of that wild completion. Equations (1) and (2) preserve the original field marking; (1) still needs an upper bound on its next-to-leading coefficient to decide the usual primary.

## The Cartier identity on the entire disk

In the residue function field, the invariant derivation satisfies $\partial^p=a_p\partial$. Indeed the $p$th restricted power on the ordinary elliptic Lie algebra is the Hasse invariant, equal to $a_p\bmod p$ for the chosen invariant differential over $\mathbf F_p$. Wilson's congruence shows that the derivative of $\Theta_p+a_pG-G^p$ vanishes, so this function is a $p$th power over the perfect residue field. At each old simple pole the coefficient of its potential order-$p$ pole vanishes: the leading residue in $\Theta_p$ is $(-1)^{p-1}r_P=r_P$ and that in $G^p$ is $r_P^p=r_P$, since the old residues lie in $K$ and $p$ splits. A $p$th power cannot have any of the remaining possible pole orders. The resulting constant is zero by evaluation at $O$, using $G(O)=0$ and the [original first-digit Cartier formula](2026-12-13-the-genuine-first-digit-on-the-whole-old-pole-space-is-an-affine-function-of-the-cm-trace-on-each-frobenius-class.md). Thus on the whole integral formal disk,
$$
                      \Theta_p+a_p G=G^p+\pi J_p,                    \tag{3}
$$
where $J_p$ has integral formal expansion. To lift from the rational-function congruence to this assertion, $G$ is integral and regular on the old-free residue disk at $O$, its invariant derivatives preserve the ring of integral formal series, and $(p-1)!$ is a unit.

Write $t=-x/y$. Six-unit invariance gives $G(t)=g_6t^6+O(t^{12})$, with $g_6$ a marked unit at all sufficiently large $p$ by the [nonzero original sixth derivative](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md). Since $v_\pi(t(T_r))=1/E_r$, equation (3) gives
$$
                  v_\pi(\Theta_p(T_r))=v_\pi(G(T_r))=6/E_r.
$$
Indeed $G(T_r)^p$ and $\pi J_p(T_r)$ both have strictly higher valuation than $a_pG(T_r)$. Both functions are invariant under $\mu_6$, since $6\mid e$. The ray degree $h_r$ follows from class number one and the Weber form of CM reciprocity; equivalently the primitive CM division orbit has size $E_r$ and the sixfold quotient is its Weber orbit. The denominator $h_r$ of the marked valuation already forces degree at least $h_r$ over the marked completion. This proves the global equality of fields, total ramification and the maximal-order assertion. Taking the old $\pi$-kernel distribution of $G$ differentiated $e$ times, and subtracting the previous layer, gives the primitive trace $x_p^{r-1}(x_p-1)L_p$ before dividing by the six labels per Weber orbit. This proves (1).

For example at the first layer the local polynomial representation $\Theta_p(T_1)=P_p(G(T_1))$, $\deg P_p<h_1$, is unique and has integral marked coefficients. This follows because $G(T_1)$ is likewise a uniformizer of the same field. Equation (3) gives $P_p(X)\equiv-a_pX\bmod\pi$ coefficientwise: $G(T_1)^p$ is divisible by $\pi$, and the powers below $h_1$ form an integral basis. In fact the constant coefficient of $P_p$ is divisible by $\pi^2$. Write $P_p=-a_pX+\pi Q_p$; the trace of $G(T_1)$ vanishes by the original distribution and $G(O)=0$. The trace in (1) has valuation at least two by the [rank-two bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md), while each positive power below $h_1$ of the uniformizer has trace divisible by $\pi$. Hence $h_1 Q_p(0)\equiv0\bmod\pi$.

## The tame trace retains the first wild digit

Divide (3) by $G(T_r)$ at a primitive point. The error has valuation at least $1-6/E_r$, whereas $G(T_r)^{p-1}$ has valuation exactly $6/p^{r-1}$, strictly smaller for $r\ge2$ and large $p$. For a tame unit $a$, $t([a]T_r)/t(T_r)$ reduces after normalization to $\bar a$. Therefore $G([a]T_r)^{p-1}/G(T_r)^{p-1}$ reduces to $\bar a^{6(p-1)}=1$. Every term in the average for $Y_r$ has the same nonzero leading residue after division by $G(T_r)^{p-1}$. Its length is a unit, so no cancellation occurs in the normalized average. The wild subgroup degree is $p^{r-1}$ and the exact denominator of the valuation in (2) is $p^{r-1}$. This proves the pure wild field assertion.
