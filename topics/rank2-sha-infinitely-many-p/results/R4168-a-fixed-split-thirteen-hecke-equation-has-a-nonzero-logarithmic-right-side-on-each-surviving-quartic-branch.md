# R4168 — A fixed split thirteen Hecke equation has a nonzero logarithmic right side on each surviving quartic branch

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-split-thirteen-hecke-equation-has-a-nonzero-logarithmic-right-side-on-each-surviving-quartic-branch.md)。以下保留全部证明正文。

# A fixed split thirteen Hecke equation has a nonzero logarithmic right side on each surviving quartic branch

Use the four actual $F_{19}$ branches $B_J(T)$ of [the primitive quartic period](../notes/2026-12-14-two-primitive-quartic-central-periods-survive-on-the-actual-fermat-nineteen-test-at-sixteen.md), indexed by the order-four quotient of the norm-$16$ sphere at the auxiliary prime two. Use the self-dual test $K_T(z)=\mathbf1_{\mathbf Z_p^\times}(z)(1+T)^{\ell_p(z)}$, with $\ell_p=\log_p/\log_p(1+p)$. The same formulas hold using $z/3$. Put
$$
       a=1+4\omega,\quad Na=13,\quad
       m=\ell_p(a/\bar a),\quad \epsilon=\xi_{19}(a_+/a_-).
$$
Orient translation by $a$ as $J\mapsto J+1$ on the four-element torsor. At the marked embedding $\omega=7\bmod19$, the ratio is $10/7=15$ modulo $19$. It is a noncube, so $\epsilon+\epsilon^{-1}=-1$. The number $m$ is nonzero for every retained $p\ne13$, since $a/\bar a$ has a nonzero ideal valuation at a prime over thirteen and hence is not a root of unity.

For the twelve nonhorizontal lines $B$ of $\mathbf P^1(\mathbf F_{13})$ choose generators $t_B$ of norm thirteen and define the actual branch $D_{B,J}$ by the integral with quaternion $g_{J M_2(t_B)^{-1}} t_B$. Here a representative of the sixteen-line label is first fixed in the full sphere, $M_2$ denotes reduction on the integral matrix order modulo $16$, and the index on $g$ is the resulting full row line. The sum of all twelve terms is independent of the representative of $J$. Then
$$
 a_{13}(f)B_J(T)=
       \epsilon(1+T)^m B_{J-1}(T)+
       \epsilon^{-1}(1+T)^{-m} B_{J+1}(T)
                   +\sum_{B\ {\rm nonhorizontal}}D_{B,J}(T).             \tag{1}
$$
In particular differentiation gives
$$
 \begin{split}
 a_{13}(f) B_J'(0)-\epsilon B'_{J-1}(0)-
      \epsilon^{-1}B'_{J+1}(0)-\sum_B D'_{B,J}(0)
                          &=-m\, B_{J-1}(0)\ne0.                        \tag{2}
 \end{split}
$$
The nonzero term comes from the two physical horizontal paths and persists in the self-dual coordinate $z$.

Indeed, for any of the fixed old functions in the linked work the spherical thirteen operator acts by $a_{13}(f)$ on the norm-positive component. To see this, interchange the norm-thirteen representative with each norm-nineteen generator in the defining finite function. At each transformed line the three old class counts are the exact Eisenstein count plus $a_{13}(f)$ times the selected indicator, by the [three-colour theta formula](../notes/2026-12-14-the-full-four-shell-projector-is-an-exact-three-colour-ordinary-edge-measure-for-both-rank-two-fermat-cubics.md). The common term sums to zero against the nontrivial projective cubic weight. The same computation with $t_L$ and its parent gives the operator on the actual bounded edge measures.

Applying it with the fixed norm-sixteen quaternion $g_J$ gives the sum over all left norm-thirteen neighbors $t g_J$. Refactor as $g' t_B$ on the integral order. The right row at thirteen is $B=J_{13}(t)M_{13}(g_J)$, and as $t$ varies these are all fourteen lines exactly once. The row of $g'$ at two is the original line acted on by $M_2(t_B)^{-1}$. The two horizontal choices are $t_B=a,\bar a$. Their old actions multiply the native finite function by $\epsilon,\epsilon^{-1}$, since $a,\bar a$ reduce into the Eisenstein units at $3$ and act diagonally on the row at $19$. Their study actions scale the coordinate by $a/\bar a$ and its inverse, with no change of the unit domain. Their actions at two are opposite generators of the order-four quotient. This proves (1) on every finite group ring and hence as series. In (2) the known masses satisfy $B_{J+1}(0)=-B_{J-1}(0)$ and each is nonzero by the cited norm-sixteen computation.

Finally, adding the equations for $J$ and $J+2$ recovers the original, auxiliary-unramified coordinate through $B_J+B_{J+2}=B_*/2$. On this sum the two nonzero right sides in (2) cancel exactly. In particular (2) imposes a nonhomogeneous relation on actual branch derivatives without proving nonvanishing of $B_*'(0)$. The latter is the derivative controlling the original rank-two curve.
