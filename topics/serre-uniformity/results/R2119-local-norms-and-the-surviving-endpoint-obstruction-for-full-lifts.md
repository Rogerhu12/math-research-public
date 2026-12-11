# Local norms and the surviving endpoint obstruction for full lifts

Use the hypotheses and notation of [the dihedral vanishing theorem](R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction.md) at $i\ge2$ and assume the index condition of [the lifts away from the exceptional prime](R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths.md). Here $H=H_i$, $F=F_{\mu,i}$, $U=F/\mu\bar S_{i-1}$ and $L$ is the subspace with full Selmer lifts at level $i$. Denote the terminal group by
$$
                 G=\operatorname{Gal}(H_i/H_{i-1})\simeq \mathfrak{sl}_2(\mathbf F_p).
$$
Let $\mathfrak a$ be its augmentation ideal over $\mathbf F_p$, and identify
$$
       \mathfrak a^2/\mathfrak a^3=\operatorname{Sym}^2 G
$$
by $g-1\mapsto g$ in degree one. For $i\ge3$ let $\mathcal J$ be the inverse image in $\mathfrak a^2$ of the quadratic forms on $G^\vee$ vanishing on the nilpotent cone for the trace identification. For $i=2$ take $\mathcal J=\mathfrak a^4$.

For each $v\mid p$ write $K_v=H_{i,v}$. Its terminal local group is all of $G$ by the noncyclic tower. Let $B_f(K_v)$ be the projected local Kummer subgroup with coefficients $B=\mu_p$ and put
$$
        \mathcal B=\bigoplus_{v\mid p} B_f(K_v),\qquad
        \mathcal B_{\rm sub}=\sum_{\substack{P\subset G\\|P|=p}}
                    \ \bigoplus_{v\mid p}
                           \operatorname{res}_{K_v/K_v^P} B_f(K_v^P) .
$$
Use projection to the indicated auxiliary types for the global spaces as before. Let $Z_p^*$ denote the image of $\operatorname{loc}_p\mathcal S_B$ in
$$
                    \mathcal B/
            \big(\operatorname{loc}_p F+\mathcal B_{\rm sub}
                                      +\mathcal J\mathcal B\big).            \tag{1}
$$

**Theorem.** The global obstruction of the dihedral vanishing theorem gives an equivariant injection
$$
                                 U/L\hookrightarrow (Z_p^*)^\vee.         \tag{2}
$$
Thus in (2) and (6) of that theorem $\dim Z$ can be replaced by $\dim Z_p^*$. In particular full Selmer lifts exist over $H_i$ for all of $F$ whenever the quotient image in (1) is zero. This statement allows independent lower-field local contributions at each place, without requiring global descent of the test classes. For $i\ge3$ the group algebra acting on (1) has quotient by $\mathcal J$ of dimension nine.

## 1. A choice of lifts with zero corestriction

Write $A=p^{i-2}$, $\sigma=\tau^A$, $\delta=\sigma-1$, and set $b=p-3$ for $i\ge3$, $b=p-4$ for $i=2$. A nonroot finite multiplicative row is a sum of classes $\delta^b h_x$ where $h_x$ is a row of zero sum on one initial subtree. Indeed at $i\ge3$ the leading numerical digit in the multiplicative theorem is $p-2$ before subtracting $A$, and its remaining integer is at least two even after allowance for the earlier row. At $i=2$ the first possible power of $T$ is $p-3$. Thus one can factor off $\delta^b$ while leaving a positive power of $T$.

Take the lifts $\widehat h_x$ of §1 of the theorem on lifts away from the exceptional prime. We use
$$
                                  Y_x=\delta^b\widehat h_x.
$$
They are finite away from $p$ by the argument of §§3–4 there: one can first use $\delta^3$ and then apply the remaining differences. For $g\in G$ write $c_x(g)=\ell_x(g)/\ell_x(J)$, identifying the group element with its leading matrix. The two actions of $g$ and $\sigma^{c_x(g)}$ agree on all the leaves of the subtree. Therefore
$$
                     (g-\sigma^{c_x(g)})\widehat h_x\in B_i,               \tag{3}
$$
by the additive-kernel argument for those lifts. On $B_i$, every $g-1$ increases the $T$-order by at least $A$, since on each subtree it is a difference of powers of $\tau^A$. In particular
$$
          \mathfrak a^{p-1} B_i\subset B_{i-1},\qquad
          \mathfrak a^p B_i=0 .
$$
The first inclusion uses the child-sum identity: the last translation invariants are the parent derivatives. These are Kummer over $H_i$.

For $g\ne1$ the norm operator $N_g=\sum_{u=0}^{p-1}g^u=(g-1)^{p-1}$ kills $Y_x$. To verify this replace successively each occurrence of $g-1$ by $\sigma^{c_x(g)}-1$. Each discarded term lies by (3) in $\mathfrak a^{b+p-2} B_i=0$, and the remaining term contains $\delta^{b+p-1}=0$ or is zero if $c_x(g)=0$. The root lift is also killed by $N_g$ since it is invariant.

In fact the corestriction itself to $H_i^{\langle g\rangle}$ vanishes. Its restriction back is zero by the norm calculation, and this restriction kernel in full residual cohomology is inflated from $\langle g\rangle$ on $M^{G_{H_i}}=C$. It has trivial auxiliary action whereas all the lifts come from the specified nontrivial sibling types. The calculation can be taken on each sibling map before evaluating the input. At each place over $p$ the decomposition group contains $\langle g\rangle$, so localization of this identity gives
$$
                  \operatorname{cor}_{K_v/K_v^{\langle g\rangle}}
                                        (Y_x)_v=0 .                        \tag{4}
$$
The assertion uses a single local corestriction, because there is exactly one place above the corresponding place in the fixed field.

## 2. Terminal operators on the local obstruction

Modulo the global full Selmer space the action on $Y_x$ factors through the cyclic quotient $g\mapsto c_x(g)$ by (3). Indeed,
$$
                   \delta^b B_i\subset\delta^2 B_i\subset\bar S_{i-1}
$$
by (4) of the higher rank alternative when $i\ge3$, and by the identical difference calculation in (4) of [the global second-level theorem](R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level.md) when $i=2$. Thus the difference in (3) applied to $Y_x$ is actually Kummer. On this quotient $\delta^{p-b}$ kills $Y_x$ by $\delta^p=0$.

For $i\ge3$ the resulting action of $\mathfrak a^2$ is therefore determined by evaluation of its quadratic symbol on $c_x$. The functional $g\mapsto\det(P_x,gP_x)$ corresponds to a nilpotent matrix under the trace pairing, so every element of $\mathcal J$ kills the image of $Y_x$. At $i=2$ use $p-b=4$ directly. The statement is also true for the root. In particular it holds in every local cohomology group modulo the full Kummer condition, and the ideal is preserved by group-ring inversion.

To check the dimension assertion, the group algebra of this elementary abelian group is a truncated polynomial ring in three generators with each $p$-th power zero. The nonzero nilpotent lines are parametrized in suitable coordinates by $(X^2,XY,Y^2)$ on the projective line. A quadratic form vanishing on them restricts to a binary quartic with more than four distinct zeros. Hence it is identically zero on the parametrization. The kernel of that substitution is one-dimensional since the six quadratic monomials map onto the five quartic monomials. The quotient dimension is therefore $1+3+5=9$. The nilpotent cone is conjugation invariant, so the ideal used in (1) is also stable under the full projective action.

## 3. Localization of the alternating pairing

For the first argument $f\in F$ in (4) of [the dihedral vanishing theorem](R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction.md), take the global cocycle lift $Y$ just constructed by summing the $Y_x$ and the old root lift. Its differential vanishes. Use $Y$ itself as the local Selmer lift away from $p$, possible by the index hypothesis. The pairing with a second argument $z\in\mathcal S_B$ then reduces to
$$
                 \sum_{v\mid p}\operatorname{inv}_v
                        \langle Y_v\cup Z_v\rangle_M,                     \tag{5}
$$
where $Z_v$ is any full local Kummer lift of $z_v$ and the alternating coefficient pairing has $\langle C,B\rangle$ equal to the evaluation. Indeed subtracting a local Selmer lift of $f_v$ from $Y_v$ gives the additive error in the obstruction formula, and the two local Kummer lifts pair to zero. Formula (5) depends only on $z_v$ in the second argument since $f_v$ is multiplicatively finite.

It vanishes on $\mathcal B_{\rm sub}$ by choosing the restrictions of full local Kummer lifts downstairs and using (4) and the projection formula. It vanishes on $\mathcal J\mathcal B$ by lifting before applying the ideal, moving the group-ring elements across the local pairing by inversion and using §2 and isotropy. Finally it vanishes on $\operatorname{loc}_p F$ by the dihedral vanishing theorem. The pairing therefore factors through (1) on the right, without increasing its left kernel since (5) still computes the original pairing on every global second argument. This proves (2).
