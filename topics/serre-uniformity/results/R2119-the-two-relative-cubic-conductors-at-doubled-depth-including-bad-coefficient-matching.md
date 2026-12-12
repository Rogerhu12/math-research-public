# The two relative cubic conductors at doubled depth including bad coefficient matching

**Theorem (proved).** Let $E/\mathbf Q$ be an actual non-CM pair at $p>37$ of normalizer depth at least $n\ge1$ with $J=j(E)\notin\mathbf Z$. Suppose the binary field has group $S_3$ with quadratic field equal to the actual Cartan field $K$, and two is inert in $K$. Put $D=|\operatorname{disc}K|$. Use
$$
       s_q=v_p(-v_q(J))\quad\text{at true poles},\qquad
       Z=\prod_{q:\,s_q<2n}q,\qquad k=\min(2n-1,\min_q s_q).
$$
Put $U=\prod q$ over $q\nmid6p$ with $v_q(J)>0$ and $3\nmid v_q(J)$. Write $A$ for the projective diagonal character modulo $L=p^{2n}$ of [the true-pole-only theorem, §1](R2119-a-true-pole-only-conductor-at-twice-the-original-depth-with-no-coefficient-prime-exception.md), and $\epsilon_p$ for its local correction relative to the oriented Lubin–Tate character. Let $\lambda_*$ be any faithful character of $T_L$ and set $\lambda_0=\lambda_*^2$. For the two cubic characters $\beta_\pm$ of the binary action over $K$ put
$$
        \theta_\pm=\beta_\pm\lambda_0(A),\qquad
        U_\pm=\prod_{\substack{q\mid U\\\theta_\pm\ {\rm ramified\ over}\ q}}q .
$$
Then $U_+U_-=U$. Use every sign independently for which
$$
     \left.\beta_\pm\lambda_0(A)\right|_{I_2}=1,\qquad
     \left.\beta_\pm\lambda_0(\epsilon_p)\right|_{I_p}=1,            \tag{1}
$$
with inertia in $G_K$ and local characters interpreted by reciprocity. For each such sign,
$$
     1\ll_\varepsilon (D Z U_\pm)^\varepsilon h_K\sqrt D
                  \left(\frac1{p^n}+\frac{Z U_\pm}{p^{2n+k}}\right). \tag{2}
$$
If $D\le p^{(1-\xi)n}$ for fixed $\xi>0$ this gives
$$
                  DZ U_\pm\ge p^{(2n+k)(1-o(1))}                  \tag{3}
$$
as $p^n\to\infty$. In particular when both signs pass (1) and all pole orders are divisible by $p^{2n}$,
$$
                          D^2 U\ge p^{(8n-2)(1-o(1))}.             \tag{4}
$$
At depth one with fixed $K$ this requires $U\ge p^{6-o(1)}$ in that branch. The order at $p$ of a residual cubic quotient of $T_p$ need not be prescribed.

## 1. Which local directions are included

The restriction to potential good inertia away from $p$ of $\lambda_0(A)$ kills the order-two projective part and retains the order-three part, by faithfulness before squaring. This is the same as for a residual projective character of order $(p+1)/2$. At $q\nmid6p$ the calculation of [relative cubic orientations, §3](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) applies: the order-three part occurs exactly on $U$, acts faithfully on the binary lines and cancels for exactly one relative orientation. The cubic inertia remains present on restriction to an index-two subgroup. At true poles the binary inertia is trivial, since the binary sign field is unramified and the Tate action modulo two is a transvection or trivial. The remaining angular inertia has exact order $p^{\max(0,2n-s_q)}$ and conductor exponent one when nontrivial. At three only the cubic part can remain and the ring exponent is at most two as in the same reference. Equivalently every unit in $1+9\mathcal O_{K,3}$ is a cube by the local logarithm on $1+3\mathcal O_{K,3}$, also when the ramification index is two. The prime-to-$2p$ ring conductor $c_\pm$ therefore satisfies
$$
                            Z U_\pm\mid c_\pm\mid 9Z U_\pm.         \tag{5}
$$

At two the two tested factors have order dividing three on inertia. If both are trivial, both signs satisfy the first test; if both are nontrivial exactly one does, by cyclic tame inertia; if precisely one is nontrivial neither does. At $p$ write $d=v_p(\Delta_{\min})$. Since $p$ is unramified in the binary sign field, $d$ is even. By [R294, (294.4)–(294.5)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) and [the exact lifted correction](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md) the linear correction before projecting has order $12/(12,d)$. Its projected square is nontrivial exactly for $d=2,4,8,10$: in those cases reduction is supersingular with $j=0$, hence $p\equiv2\bmod3$ and the order-three part survives projecting modulo scalar units. The binary inertia has order three in precisely those four cases. Indeed the good-reduction inertia at $p$ on prime-to-$p$ Tate modules has order $12/(12,d)$ by the tame scaling of a minimal model. The order-three part survives on $E[2]$ by the pro-two congruence kernel and the sign is trivial. Thus both signs pass the second test for $d=0,6$ and exactly one otherwise. If two places each select one sign, the tests require the same one. No simultaneous compatibility is inferred from the separate order tests alone.

## 2. The family at each successful sign

Take $r=p^k$, $m=p^n$ and $\Xi$ of [the true-pole-only theorem, §1](R2119-a-true-pole-only-conductor-at-twice-the-original-depth-with-no-coefficient-prime-exception.md). This construction uses no hypothesis on two. The map to $T_r/T_r[6]$ is unramified outside $p$ and canonical on $p$-units. In particular (1) makes the local characters of $\theta_\pm(\eta\circ\Xi)$ equal on $p$-units to the primitive characters $\lambda_0\eta$ for **all** characters $\eta$ of this quotient, and makes the dyadic restriction unramified. The actual binary and angular character product is exactly this twisted character. Its square has order divisible by $p^{2n-1}$.

By [the two-orientation Steinberg theorem](R2119-both-actual-binary-orientations-at-a-matched-wild-steinberg-system.md) all their matched central values vanish at level $2L^2$. The Steinberg case of [the inducing-line theorem](R2119-wild-toric-nonvanishing-by-fourier-separation-of-the-inducing-line.md) applies, with conductor (5) and direction kernel of size at most six. This proves (2). The class-number bound and the same small-epsilon argument as in the true-pole-only theorem give (3). Multiplication of (3) for the two signs gives $D^2Z^2U\ge p^{2(2n+k)(1-o(1))}$. When $Z=1$ we have $k=2n-1$, proving (4).
