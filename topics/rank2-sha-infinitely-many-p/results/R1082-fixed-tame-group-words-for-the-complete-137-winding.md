# Fixed tame group words for the marked 137 winding, including the central cusp correction

**会话核验：2026-11-30。** 直接计算[原完整 Betti 判据](R1082-fixed-137-cusps-and-the-third-from-top-betti-test.md)，保全实际局部化的同一个 cocycle。根核 centered subgroup、136 个真矩阵词、完整抛物校正及 Bernoulli 固定因子；未以该因子本身代替全读数。

Set $q=137$, $\Gamma=\Gamma_0(32)/\{\pm1\}$ and $\chi(a)=(a\mid q)$. Use the complete modular symbol and the positive proper, positive Betti residual test in (38)–(41). All sufficiently large study primes have $\chi(p)=1$. The following formula replaces the long words at level $32p^3$ by a fixed list of $q-1$ words in $\Gamma$. Both the cohomology class and its good Hecke component remain those of (41).

Present the three-step path at its first middle vertex, using $z\mapsto pz$. The subgroup of $\Gamma$ is now
$$
 \Gamma^c=\{\gamma\in\Gamma:\ b(\gamma)\equiv0\bmod p,\ 
                                    c(\gamma)\equiv0\bmod p^2\}.
$$
Indeed this is the conjugate of $\Gamma_0(32p^3)$ by $\operatorname{diag}(p,1)$. Write $x_0$ for the standard left coset in $\Gamma^c\backslash\Gamma$. The induced coefficient functions have left action $(g v)(x)=v(xg)$. The scalar values at $x_0$ on restriction to $\Gamma^c$ implement Shapiro in degree one.

In the centered presentation take the space $V_{22}$ of coefficient functions of degree at most two in each of the affine end coordinates above the oriented middle edge. The affine changes preserve this rectangle and reversal exchanges its two coordinates. Its localized proper positive-sign cohomology agrees with that of total degree at most four used in (41). Indeed the latter filtration contains the rectangle, and every graded term in its quotient has unequal degrees $i,j$ with $|i-j|\le4$; all such terms vanish in the given localization by (25)–(26). In particular one can represent the exact test class $N_0^{p-4}m$ by a $V_{22}$-valued group cocycle $C$ in the unextended residue field. Let
$$
       T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
       L=\begin{pmatrix}1&0\\32&1\end{pmatrix}.
$$
They generate the stabilizers of $\infty$ and 0 respectively, up to sign and inversion. The cocycle can be chosen with $C(L)=0$ and then $C(T)=(T-1)v_\infty$ for some $v_\infty\in V_{22}$.

Here are two details about this normalization. At each of the two cusps parabolicity gives a coboundary on the stabilizer before passage to the full path permutation space. One can check this on $V_{22}$ by the usual two-degeneracy boundary action: for $\ell\equiv1\bmod 32p^3$ the two cusps over each cusp at level prime to $\ell$ have respective ramification degrees $1,\ell$ in the first projection and $\ell,1$ in the second. Off $\ell$ the two diagonal transport matrices specialize to the identity on the determinant and on the full finite-level frame, up to stabilizer translation, which acts trivially on the unipotent coinvariant calculating $H^1$ of a cusp circle. Thus $T_\ell$ on boundary cohomology is $1+\ell$, also for its subrepresentation $V_{22}$. There is an $\ell$ in this progression with $a_\ell(E_1)\ne2\bmod p$: the norm-one Teichmüller subgroup of the Gaussian CM supersingular inertia fixes $\mu_{p^3}$ by the determinant, fixes the $32$nd roots of unity by their being unramified at $p$, and contains $u$ with $u+u^{-1}\ne2\bmod p$. Apply Chebotarev. The localized cusp restrictions are therefore zero. Subtracting one ordinary coboundary normalizes $C(L)=0$ without changing the relative-path sum, which is an absolute cycle. The remaining vector $v_\infty$ need not vanish.

For $1\le\beta<q$ choose once and for all integers $A_\beta,c_\beta$ such that $qA_\beta-32\beta c_\beta=1$ and put
$$
             \gamma_\beta=
             \begin{pmatrix}A_\beta&\beta\\32c_\beta&q\end{pmatrix}.
$$
The following flags are actual points in the centered path fiber:
$$
 x_\beta=x_0 T^{k_\beta},\qquad k_\beta\equiv-\beta/q\bmod p.
$$
The definition is independent of the integer lift because $T^p\in\Gamma^c$. They share the middle edge and fixed last end, and the first affine-end coordinate is $r=k_\beta$ in the translation chart with $x_0$ at $r=0$. Then, with $C(g)$ evaluated on the path from a base cusp to its $g$-translate,
$$
 \langle N_0^{p-4}m,w_{137}\rangle
  =-\chi(p)\sum_{\beta=1}^{q-1}\chi(\beta)
       \{C(\gamma_\beta)(x_\beta)+v_\infty(x_\beta)-v_\infty(x_0)\}
       \quad\bmod p.                                   \tag{43}
$$

To prove (43), the centered path originally beginning at $a/q$ begins at $pa/q$. Put $\beta\equiv pa\bmod q$, $1\le\beta<q$, and $k=(pa-\beta)/q$. For any $n\equiv-c_\beta/q\bmod p^2$ the word $g=T^k\gamma_\beta L^n$ has upper-right entry $pa$, lower-right entry $q$, and lower-left entry $32(c_\beta+qn)$. Thus $g\in\Gamma^c$ and $g(0)=pa/q$. In particular all the marked cusps represent the same cusp as 0. Since $\sum_a\chi(a)=0$, the initial sum of paths is the negative of the sum of actual loops $0\longrightarrow g(0)$ with those coefficients. Its value is $-\sum_a\chi(a)C(g)(x_0)$. Normalization at 0 removes the entire factor $L^n$, including its profinite choice of exponent. The other parabolic yields
$$
 C(T^k)(x_0)=v_\infty(x_0T^k)-v_\infty(x_0).
$$
The right translate of $C(\gamma_\beta)$ evaluates at this same flag, and $\chi(a)=\chi(p)\chi(\beta)$. This proves (43). The matrices $\gamma_\beta$ can be changed by any right multiple of $L$, which does not affect any term. A change of cocycle representative preserving $C(L)=0$ has no effect on the loop evaluations: each true word $g$ fixes $x_0$.

In particular the entire displayed parabolic correction inside the sum in (43) is
$$
        \frac{[r^2]v_\infty(x_0T^r)}{q^2}
                      \sum_{\beta=1}^{q-1}\chi(\beta)\beta^2 .
$$
The restriction is a genuine quadratic polynomial by the rectangular coefficient bound. The constant term disappears by zero total mass, and the linear sum is zero since pairing $\beta$ with $q-\beta$ and using $\chi(-1)=1$ gives $2\sum\beta\chi(\beta)=q\sum\chi(\beta)$. The displayed fixed integer in the quadratic term is nonzero: it equals $-2qL(-1,\chi)$ by the quadratic generalized Bernoulli formula, and the primitive even-character functional equation relates this nontrivial value to $L(2,\chi)\ne0$. Consequently it is a unit at all sufficiently large $p$. The coefficient of $v_\infty$ and the complete $C(\gamma_\beta)$ sum still depend on the same localized cohomology class. A nonzero fixed Bernoulli factor alone does not determine (41).
