# A period for the original cusp moments to every precision

Keep the fine curve, fixed functions $y=P(j),Z_t$ and common meromorphic section $h$ of the zero-node formula. At a permitted large prime $p$ and precision $a\ge1$, let $\widetilde D_{i,a}$ be an integral meromorphic approximation to the true tangent modulo $p^a$ with poles of order at most $N_a\ge1$ along the zeros of the fixed Hasse lift $E_{p-1}$. In particular one can use the ordinary harmonic-theta approximation with $N_a=p^{a-1}$; the truncated logarithm approximation improves this to $N_a=O(a)$ uniformly in $p$. Take the maximum of the two bounds if needed. The numerator after multiplication by $E_{p-1}^{N_a}$ is an integral holomorphic form. At the fixed ordinary CM poles of $h$ and at the cusps the approximation agrees with the true section modulo $p^a$ in the specified ordinary frames.

Define $F_{i,m,t}^{(a)}$ by the same complete cusp sum as before, now reduced modulo $p^a$. At a cusp this involves only finitely many coefficients even when there are poles of $Z_ty^m$ there. Thus these moments are attached to the original tangent and compatible under reduction of precision. Write $B_i^{(a)}=M'_{d_i}(0)/b\bmod p^a$. Geometric calculations may be made over a finite unramified extension of the study field containing the chosen residue points; the fixed cusp sum returns the original scalar in its original coefficient ring.

**Jets and the zero node.** The simple zero of the Hasse invariant at each fine supersingular point $s$ gives, by Hensel's lemma, a unique zero $x_s$ of $E_{p-1}$ on its residue disk. A local trivialization of the Hodge line and a local coordinate at $x_s$ identify the functions on its thickening of length $N_a$ modulo $p^a$ with
$$
                   A_s=(\mathcal O'/p^a)[z]/(z^{N_a}).
$$
The value $y_s$ here means the entire jet of $y$, not its value at a single point. It is a unit in $A_s$. Let $\Lambda_{i,s}$ be the $\mathcal O'/p^a$-linear functional obtained by taking the residue at $x_s$ of the given integral meromorphic differential $\operatorname{KS}(h\widetilde D_{i,a})$ times the argument. This is well defined on $A_s$: the pole has order at most $N_a$, so a multiple of $z^{N_a}$ contributes zero. Integrality follows locally by multiplying by $z^{N_a}$, as $E_{p-1}$ differs from $z$ by a unit in the chosen trivialization.

At the fixed CM points the poles of $h$ are simple, the value of $y$ is exactly zero in characteristic zero, and every $Z_t$ is exactly one there. Applying the residue theorem before reducing gives
$$
 F_{i,m,t}^{(a)}
       = -0^m B_i^{(a)}
         -\sum_{s\in S_p}\Lambda_{i,s}\bigl(Z_t y_s^m\bigr)
                                 \quad\pmod {p^a}.                       \tag{1}
$$
In the second term $Z_t$ denotes its jet as well. Formula (1) requires no division by a difference of supersingular $j$-values. Several distinct zeros may have the same $P(j)$ after reduction.

Let $[u]$ be the Teichmüller lift of $u=P(j(s))\in\mathbf F_{p^2}^{\times}$. In $A_s$ one has $y_s-[u]\in(p,z)$, hence
$$
                          (y_s-[u])^{N_a+a-1}=0.                       \tag{2}
$$
Indeed each monomial in the expansion contains either $z^{N_a}$ or $p^a$. Consequently a polynomial vanishing to this order at each of the distinct $[u]$ and with unit constant coefficient acts by its constant coefficient on the term supported at $m=0$ and kills all the other terms in (1), using forward shift in $m$. The product of the corresponding monic linear factors has coefficients in $\mathbf Z_p$ since the set of geometric $u$ is Frobenius-stable. Division by its constant coefficient gives a projector whose value at $m=0$ is precisely $-B_i^{(a)}$ for every $t$. This assertion concerns the resulting ordinary scalar; it does not identify a Jordan normal form over $\mathcal O'/p^a$.

**A single shift independent of the individual supersingular values.** Put
$$
                     L_{p,a}=(p^2-1)\,p^{a-1+\lceil\log_p N_a\rceil}.
$$
The reduction of $y_s^{p^2-1}-1$ in $A_s/pA_s$ belongs to $(z)$. Raising to $p^{\lceil\log_p N_a\rceil}$ in characteristic $p$ therefore gives $y_s^{(p^2-1)p^{\lceil\log_p N_a\rceil}}\equiv1\bmod pA_s$. In any commutative $\mathbf Z_p$-algebra $(1+p^jv)^p\equiv1\bmod p^{j+1}$ for $j\ge1$. Iterating gives $y_s^{L_{p,a}}=1$ in $A_s$. It follows from (1) that, for every $t$,
$$
 \begin{split}
    F_{i,m+L_{p,a},t}^{(a)}&=F_{i,m,t}^{(a)}\quad(m\ge1),\\
    F_{i,L_{p,a},t}^{(a)}-F_{i,0,t}^{(a)}&=B_i^{(a)} .
 \end{split}                                                            \tag{3}
$$
Thus equality at the starting index tests divisibility of the original derivative by $p^a$. The full family of these equalities for a fixed $p$ is equivalent to exact vanishing in $\mathbf Z_p$. The period in (3) is an explicit common multiple, without any claim of minimality. The integer-coefficient short projector using the mod-$p$ supersingular polynomial gives smaller indices for computation. Neither construction supplies one nonzero integer with the required divisibility at different study primes.
