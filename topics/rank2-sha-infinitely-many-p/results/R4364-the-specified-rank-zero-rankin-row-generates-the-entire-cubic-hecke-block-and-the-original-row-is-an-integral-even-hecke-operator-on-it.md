# R4364 — The specified rank-zero Rankin row generates the entire cubic Hecke block and the original row is an integral even Hecke operator on it

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-specified-rank-zero-rankin-row-generates-the-entire-cubic-hecke-block-and-the-original-row-is-an-integral-even-hecke-operator-on-it.md)。以下保留全部证明正文。

# The specified rank-zero Rankin row generates the entire cubic Hecke block and the original row is an integral even Hecke operator on it

Use either cubic weight $r=i(p+1)/3$ at the inert primes of the [primitive reference theorem](../notes/2026-12-14-the-two-cubic-hecke-congruence-lengths-equal-their-integral-adjoint-cm-values-and-every-specified-rank-zero-reference-is-primitive.md). Fix an active old prime $q=19$ or $37$. Let $H_\nu,H_\eta$ be the two rows $p^rW_\alpha$ of the [actual Rankin trace](../notes/2026-12-14-the-primitive-depth-two-rankin-trace-of-the-actual-rubin-high-angle-and-its-unit-companion-has-a-single-integral-outer-norm-shell.md), after the common normalized trace to minimal level $27$ and projection to the entire $g=\theta(D^r)$ block. This is the integral local-block projection. The trace index from the two fixed old levels is a $p$-unit. Use the coefficient ring $O$ and the primitive integral Fourier lattice $S$. Write
$$
            T=O[X]/(F(X)),\qquad F(X)=XQ_g(X),\qquad X=T_p .
$$
This is the [single-operator presentation](../notes/2026-12-14-the-single-hecke-operator-at-the-study-prime-generates-the-entire-integral-eigenvalue-order-at-both-cubic-fermat-weights.md) and $F$ is monic and separable in characteristic zero. The full field-valued eigenforms in this reduced block are indexed by the roots $x$ of $F$, with $a_p(f_x)=x$, $a_1(f_x)=1$.

The map $t\mapsto tH_\eta$ is an isomorphism from $T$ to $S$. In particular there is a unique element $P_q\in T$ with
$$
                        H_\nu=P_q H_\eta .
$$
It belongs to $O[X^2]\subset T$. If $H=\sum_x\lambda_x(H) f_x$ on a common splitting field, then for every $x$
$$
 v_p(\lambda_x(H_\eta))=-v_p(F'(x)),\qquad
 \frac{\lambda_x(H_\nu)}{\lambda_x(H_\eta)}
 =P_q(x)
 =\frac{D_{f_x,h_\nu}(r)}{D_{f_x,h_\eta}(r)}.                    \tag{1}
$$
Use the original conjugate first argument of the Rankin integral on both sides: $D_{f,h}(s)=\sum_{n\ge1}\overline{a_n(f)}a_n(h)n^{-s}$ by analytic continuation. The forms $h_\alpha=\theta(D^{r-1}\bar\alpha\kappa_p^i)$ have the true supercuspidal component at $p$ used in the trace. All the actual central values $L(r,\bar f_x\otimes h_\eta)$ are nonzero, including those on the non-CM branches; equivalently one may use the contragredient of the unitary normalization in the first argument. The valuation of $P_q(0)$ is precisely that of the specified original Rubin reading, by the [good-level comparison](../notes/2026-12-14-the-actual-inert-rubin-quotient-is-one-common-old-betti-functional-on-two-entirely-good-level-hecke-rows-at-every-precision.md).

## Integral Fourier duality on the full orbit

Under $H\mapsto[t\mapsto a_1(tH)]$ the lattice $S$ is $T^\vee=\operatorname{Hom}_O(T,O)$, as in the [minimal-level Fourier pairing](../notes/2026-12-14-the-first-nonzero-reference-digit-is-the-full-cubic-hecke-congruence-length-minus-one-integral-adjoint-cm-jet.md). Let $e$ read the coefficient of $X^{h-1}$ in the unique representative of degree less than $h=\deg F$. The pairing $(a,b)\mapsto e(ab)$ is perfect: on $1,X,\ldots,X^{h-1}$ its antidiagonal entries are one and the entries on the side of smaller total degree vanish. Thus write $H=B_H e$ with unique $B_H\in T$. Since $XQ_g=0$, the primitive CM functional $Q_g(0)\lambda_0$ sends $H$ to
$$
                        e(Q_g B_H)=B_H(0).
$$
The previous reference theorem gives $B_{H_\eta}(0)\in O^\times$. The algebra is local, with residue map given by $X\mapsto0$, hence $B_{H_\eta}$ is a unit in $T$. This proves the asserted integral generator statement and $P_q=B_{H_\nu}/B_{H_\eta}$.

For a root $x$ the spectral idempotent is $F(X)/((X-x)F'(x))$. Multiplying by $B_H$ and reading the leading coefficient gives $\lambda_x(H)=B_H(x)/F'(x)$, since $a_1(f_x)=1$. A $T$-unit evaluates to a unit in the valuation ring of every branch. This proves the exact first formula in (1), with all pairwise differences of $T_p$ eigenvalues included. Unfolding at level $Np^2$ works for each $f_x$: the first form is pulled up from level $27$ and the trace of $h_\alpha$ from $Np^2$ to $Np$ vanishes. All other factors of this identity, including the Petersson norm of $f_x$ and the normalized old trace, agree for the two rows. This gives the ratio in (1). The scalar between the Rankin Dirichlet series and the primitive Rankin $L$-value is finite and nonzero at the center. At common good primes its denominator is the Dirichlet factor at $1$ for the nontrivial character $\epsilon_K$, since the two nebentypes multiply to $\epsilon_K$. At the finitely many omitted primes the tempered central Satake factors have absolute parameters at most the inverse square root of the norm after central normalization. In particular no zero or pole of a removed factor affects the nonvanishing conclusion.

## The involution from the same imaginary quadratic field

Twisting $f_x$ by $\epsilon_K$ preserves its full minimal level and block. At $3$ the non-scalar, irreducible residual inertial type of $g$ excludes monodromy on every branch. The finite prime-to-$p$ inertial image on the simultaneous block was checked in the primitive reference theorem. Finite prime-to-$p$ inertia then has its semisimple characteristic-zero character determined by its reduction: its eigenvalues are the unique prime-to-$p$ roots lifting the residual eigenvalues. The global residual twist is isomorphic to the original residual representation because it is induced from $K$. The same argument applied to the twist shows its $3$-inertial type agrees with the one at $g$ and the conductor is again $27$. There is no other change to the tame level. At $p$ the twisting character is unramified with value $-1$, so this bijection sends $x$ to $-x$. The unique self-twist in the block is the root zero and its eigenform is $g$, by the single-operator presentation.

For $3\nmid n$ the coefficients of $h_\alpha$ vanish if $\epsilon_K(n)=-1$, by induction from $K$ or simply because an inert prime in an ideal norm has even exponent. At multiples of $3$, the first newform in the normalized trace has zero coefficient, on both branches. Thus $D_{f_x,h_\alpha}(s)=D_{f_{-x},h_\alpha}(s)$ term by term in the common half-plane and by continuation at $r$. The quotient in (1) gives $P_q(x)=P_q(-x)$ at every root. This equality holds in the integral reduced algebra. The substitution $X\mapsto-X$ preserves $F$ up to sign; averaging any integral polynomial representative with its image and dividing by $2$ gives the even representative.

In particular the actual non-CM branch satisfies
$$
      P_q(x)-P_q(0)\in x^2 O_{L_x},\qquad L_x=\operatorname{Frac}(O)(x).
$$
The known rank-two input already forces $v_p(P_q(0))\ge2$, so none of these ratios is a unit in its branch valuation ring. At a nonzero root where the actual ratio has valuation below $2v_p(x)$ it gives the exact valuation of the original ratio. The interval $2\le v_p(P_q(x))<\min(4,2v_p(x))$ would therefore exclude extra original corank. The generator theorem and the quadratic accuracy give no guarantee that a non-CM branch exists at a specified prime, or that a branch in this interval occurs.
