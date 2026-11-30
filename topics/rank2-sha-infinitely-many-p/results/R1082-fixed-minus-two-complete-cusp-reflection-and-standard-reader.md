# Reflection of the opposite cusp and the standard cusp on the fixed split packet

**会话核验：2026-11-30。** 接续[固定负二完整生成元变换](R1082-fixed-minus-two-complete-far-generator-change.md)、[两个真实尖点](R1082-physical-two-cusp-fourier-and-unique-reverse-flag.md)及[完整 U_p 与反边](R1082-full-opposite-cusp-up-zero-with-original-incidence.md)。本稿只用同一实际 L=Q(√−2) scalar 模型、原固定 tame 测试及其指定 good-square 运输；没有外推到新的 2/137 导子或未付射线。

Use the physically twisted scalar model of the fixed $L=\mathbf Q(\sqrt{-2})$ test in the two-packet comparison, with $h$ on $E_{274}$, $\pi_{g_p\otimes\chi_8}$, and the specified integral split functional. Thus $P_I^\tau$ is a unit, $v_\lambda(P_L^\tau)=v_\lambda(t_p)$, and the full scalar old $L$-period is zero since $L(E_{274},1)L(E_{137},1)=0$. All calculations below are on this specific $L$-model. Include its actual $2$-toric type, and, in uncontracted notation, the entire signed $137$ test. A permissible section of the flag frames is fixed on the tame module, or all its required stabilizer transports are averaged. In particular the constructions do not select a separate section for each input $X$. Use the simultaneous good-away projector $\mathcal P$ of the two-edge comparisons. When extracting the primitive $L$ coefficient one first retains its whole good-square array with the indicated tame translates and imprimitive orders. The statement for the good-square orbit concerns the fixed tame tests and their stipulated transports.

At an index $b$ denote the standard-cusp first residue of (K1) by $F(b)$ with its positive Schwartz sign, and the opposite-cusp first residue of (K2), after its fixed Weil unit, by $B(b)$ with its negative Fourier-digit sign. Let
$$
 Q(X)=\det X,\quad [v,w]=\det(v,w),\quad
 l_e(X)=[v_e,Xv_e],\qquad
 q(u)=(u^{p-1}-1)/p\bmod p .
$$
Here $v_e$ is an integral lift of the generator of a first line at the middle vertex $w$. Write $h_e$ for the genuinely transported value $h(w_e)$ of its neighbor. Denote by $\langle\cdot\rangle_b$ the original complete integral sum over all marked $(w,X)$ at norm $b$, with stabilizer masses and the original tame test. Integrals containing an edge function include its tame transport. The hypotheses concerning $\mathcal P$ are exactly the full localized scalar four-dimensional block from the change-of-generators proof. For $p\nmid b$ in the indicated split squareclass define the one-edge sum
$$
 D(b)=\mathcal P\left\langle
           \sum_{e:\,\bar Xe\ne e} h_e q(l_e(X))
                                   \right\rangle_b .
 \tag{1}
$$
Eigenlines and lines on which the determinant vanishes are omitted. Then throughout the indicated good-square array,
$$
 v_\lambda(t_p)\ge2\ \Longrightarrow\
          F(b)=0,\qquad B(b)=D(b)\quad(p\nmid b).
 \tag{2}
$$
The proof of $F(b)=0$ for $p$-unit indices here uses this fixed toric evaluation directly. It makes no change to the uniform ray of (V1). The corresponding nilpotent standard-cusp terms also vanish at $p\mid b$ for the same marked $L$ packet and its prescribed $p$-rescalings.

## Two integral tests on ordered pairs

Write $a,c$ for the distinct eigenlines of $\bar X$ at a $p$-unit norm. Two scalar correspondences on an ordered-pair function $C_w(e,j)$ are
$$
 C\longmapsto\left\langle\sum_{e\ne a,c}C_w(e,\bar Xe)\right\rangle_b,
 \qquad
 C\longmapsto\langle C_w(a,c)+C_w(c,a)\rangle_b .
 \tag{3}
$$
These are compatible with the same good-away Hecke transposition, since a good isogeny carries the entire marked pair, the matrix and both of its eigenlines. As usual scalar rescalings of $X$ by a good unit transport the tame normalization as well. On the actual integral localized scalar module either map has image in $p^{-1}P_L^\tau\mathcal O$ at the primitive packet. Indeed the Gram matrices of the endpoint and midpoint old vectors and the primitive scalar $g_D$ give a coefficient in $p^{-1}\mathcal O$ on $g_D$. Every old contribution to either evaluation is zero before division. The first assertion is the two-edge incidence computation. In the second evaluation the endpoints are the two true horizontal torus translates; their full toric integrals are zero for the same global old representation. The two orientations evaluate $g_D$ at the split functional of the eigenframe itself. Its Weyl sign is $+1$, since the integral primitive functional has invariant nonzero reduction and $p$ is odd. The split functional is the one already used in the comparison, up to a unit, so the second map has the same bound. To extend over good squares apply the actual integral good Hecke correspondences or their distribution for the whole unweighted orders, retaining the original tame factors. These operations have integral coefficients. In particular the bounds apply after transposing a projector on the complete array. No statement about an individually selected representative of a Hecke expansion is needed.

## One edge reflection

For a nonhorizontal line $e$ put $j=\bar Xe$. In the basis $(v_e,v_j)$, the trace-zero matrix has the form
$$
 X=\begin{pmatrix}pA&u\\v&-pA\end{pmatrix},\qquad
 uv=-b-p^2A^2 .
$$
Here $u,v$ are units. It follows that
$$
 l_e(X)l_j(X)\equiv b[v_e,v_j]^2\pmod {p^2}.
 \tag{4}
$$
The permutation $e\mapsto j$ interchanges the two endpoints of each pair, since $X^2=-b$. Formula (F3) gives the opposite-cusp summand $-h_jq(t_{X,e})$ with $t_{X,e}=\kappa(w,e,j)l_e(X)$ where the unit $\kappa$ contains the chosen length-two generator and frame. Using (4) and changing $e$ to $j$ expresses $B-D$ as a first scalar incidence in (3) and $-q(b)$ times the complete old neighbor mass. The first is zero modulo $p$ for $v_\lambda(t_p)\ge2$. The latter vanishes exactly at each norm, including both omitted horizontal translates. This proves the second formula of (2). Changes of the lift of $v_e$ are harmless for this equality: the variation of its log on $j=\bar Xe$ is a scalar function of the ordered pair.

## The original standard cusp

For a true second flag $A$ above $e$ write its generator as $u_A(v_e+p w_A)$ modulo $p^2$. At any allowed $j=\bar Xe$,
$$
 q(l_A(X))-q(l_e(X))=
       2q(u_A)-2[w_A,v_j]/[v_e,v_j]\pmod p .
 \tag{5}
$$
In fact $[v,Xw]=[w,Xv]$ when $\operatorname{tr}X=0$, and the factor relating $Xv_e$ to $v_j\bmod p$ cancels from the ratio. Summing (5) times the actual $h(w_A)$ over the $p$ lifts gives an integral scalar function of $(w,e,j)$, independent of $X$ beyond $j$. Its contribution after projection is the first correspondence (3). The remaining mass on that fiber is $-h(w)$ by $T_p h=0$. Thus only $-h(w)\sum_{e\ne a,c}q(l_e(X))$ remains to be controlled.

Pick a square root $s$ of $-b$ in $\mathbf Z_p^\times$. The sign will make no difference. Define
$$
 J_w(a)=\prod_{e\ne a}[v_a,v_e]\in\mathbf Z_p^\times.
$$
There is an identity for arbitrary choices of all the lifts:
$$
 \sum_{e\ne a,c} q(l_e(X))
 =(p-1)q(2s)+q(J_w(a))+q(J_w(c))
                 -(p+1)q([v_a,v_c])\pmod p .                     \tag{6}
$$
To see it, first replace $X$ by the matrix $X_0$ with the same eigenvalues $\pm s$ and with the chosen integral eigenframe $(v_a,v_c)$. Give the eigenvalue $s$ to the same residual line as for $X$, so $X-X_0=pZ$ and $\det X=\det X_0$. In this eigenframe the residual $Z$ has zero diagonal by the trace and determinant constraints. The quotient $[v_e,Zv_e]/[v_e,X_0v_e]$ for the nonhorizontal directions in that frame has the form $A r+C/r$ as $r$ ranges over $\mathbf F_p^\times$. All its terms sum to zero. This proves that the total digit sum is unchanged. For $X_0$ each $l_e$ is, up to a sign, $2s[v_a,v_e][v_c,v_e]/[v_a,v_c]$. Taking the product over the $p-1$ allowed lines gives (6), since $q(-1)=0$. This step does not identify the two true $p$-adic eigenlines with arbitrary lifts pointwise.

The $q(2s)$ contribution multiplies the old scalar complete period at the given norm, which is zero there even if the scalar $q(2s)$ changes with the norm. The other three terms give a symmetric horizontal pair function in (3), by dividing the sum over its two orderings by the unit $2$. Their complete projected integrals vanish modulo $p$ under the hypothesis of (2). Equations (5)–(6) prove the first formula.

Finally, if $\bar X$ is nonzero nilpotent, all allowed $e$ have $j=l=\ker\bar X$. Summing (5) then gives a scalar Iwahori function of $l$. Writing $X=t c_{v_l}+pZ$, the perturbation in $\sum_{e\ne l}q(l_e(X))$ is the sum of a polynomial of degree at most two on the $p$ normalized lifts $[v_e,v_l]=1$ over $\mathbf F_p$ and vanishes. The multiple $p q(-t)$ vanishes also. It leaves $2q(J_w(l))$, again a scalar Iwahori test. Its projected localization is the two old edge vectors, with unit Gram. Their complete primitive/imprimitive evaluations at these indices vanish exactly or modulo $p$ by the same reverse-edge and division-by-$p$ bijections as in the full $U_p$-series computation. At $\bar X=0$ all cutoffs vanish. This proves the claimed nilpotent assertion with the actual tame scalings. Formula (1) retains its nonconstant one-edge weights $h_e$; (6) evaluates the unweighted sum, and supplies no vanishing statement for (1).
