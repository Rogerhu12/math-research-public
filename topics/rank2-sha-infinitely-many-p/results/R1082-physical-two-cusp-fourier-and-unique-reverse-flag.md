# The actual primitive Fricke fiber of the divided two-edge theta

**会话核验：2026-11-30。** 接续 [两旗原读者](R1082-two-edge-reader-and-actual-steinberg-tangent.md)、[split 整 marked 投影](R1082-split-two-edge-reader-and-actual-square-hecke-projection.md)。下文直接变换同一个物理 Schwartz 函数，保留整完整系数数组；标准尖点的额外整除尚未假定能跨尖点传递。

Fix the physical Hamilton ternary space and all the original tame transports of (B1)–(B7). In this calculation $x$ denotes a traceless matrix, $Q(x)=\det x$, and at $p$ the unimodular lattice is $\Lambda=M_2(\mathbf Z_p)^0$. Choose $\psi_p$ of conductor $\mathbf Z_p$ with $\psi_p(t/p^2)=\zeta_{p^2}^{\,t}$. Use the Fourier kernel $\psi_p(\operatorname{Tr}(xy))$ and volume one for $\Lambda$; this is the negative of the polar form of $Q$ in the argument of the transform. Put $\zeta_p=\zeta_{p^2}^p$, $\varpi=\zeta_p-1$ and $\xi(u)=\zeta_p^{\,q_p(u)}$ on $\mathbf Z_p^\times$, where $q_p(u)=(u^{p-1}-1)/p\bmod p$. Extend both $\xi$ and the trivial unit character $\mathbf1$ by zero on nonunits. All scalars may be read at the same fixed physical place after adjoining these roots and a square root of $p$. Only valuations of common Weil indices are used. A switch to the opposite additive character must conjugate the Gauss factor in the formulas.

## F1. An absolute source supported on the original cyclic flags

For each actual cyclic line $A\in\mathbf P^1(\mathbf Z/p^2)$ at $z$, choose a primitive vector $v_A$ and put
$$
 c_{v_A}=v_A(-v_{A,2},v_{A,1}),\qquad
 l_A(x)=\det(v_A,xv_A)=\operatorname{Tr}(xc_{v_A}).
$$
Use the chosen integral frame at each edge, or average the finite stabilizer choices as in (A2). Set
$$
 \varphi_{\xi,A}(x)=\mathbf1_\Lambda(x)\,\xi(l_A(x)),\qquad
 \varphi_{\mathbf1,A}(x)=\mathbf1_\Lambda(x)\mathbf1_{\{l_A(x)\in\mathbf Z_p^\times\}} .
$$
Let $F_\xi$ and $F_{\mathbf1}$ be the weight-three-halves classical lattice theta series for these local Schwartz functions, summed with precisely $\iota_A h(z_A)$, $\phi_z^{(p)}$ and the original stabilizer weights over the marked vertices and flags. These series are defined by finite sums even for a given choice of representative frames: no invariance under the entire $p$-compact is assumed for an individual term.

For fixed $z,x$, nonzero terms are exactly the first lines not invariant under $x\bmod p$. On each such first line the full second-fiber sum is $-h(z)$, by $a_p(h)=0$. Consequently $F_{\mathbf1}$ is the old scalar theta with a spherical test counting those lines. Every positive-norm coefficient vanishes as an actual full old toric period by $L(E_{137},1)=0$; the constant term is zero by the unit cutoff. The full original norm twist is required in that assertion. Thus $F_\xi/\varpi$ is integral at the standard cusp, and at every norm its reduction is the *absolute* full sum with $q_p(l_A(x))$, on the allowed lines.

For clarity, the use of that absolute sum in the original reader costs only the already specified coefficient-array projector $\mathcal P$ of (B6). To replace $q_p(l_A(x))$ by $q_p(l_A(x)/l_A(x_0))$ subtract the reference values on the same allowed set. Summing an input-independent function of $A$ on all lines gives a scalar vertex test, and subtracting its value on excluded first fibers gives the Iwahori incidence test of (B4). These two weight-three-halves tests, with the true reference average inside, have only the old scalar/edge directions after the simultaneous away projector and their complete periods are zero. This also explains why a chart rescaling $v_A\mapsto u_A v_A$, which adds $2q_p(u_A)$ times the unit cutoff, cannot be ignored on a bare partial sum. The same argument applies at a nonzero nilpotent initial residue with its one excluded line; at zero residue there is no allowed line. For either of the two original regular squareclasses, once (A2) or (B7) is used with the same sign, the result is
$$
 A_b(\phi)=-\left(\mathcal P\, [q^\bullet](F_\xi/\varpi\bmod\varpi)\right)(b,\phi).
                                                                    \tag{F1}
$$
The projector acts at good primes on the complete norm and its tame unit scalings. In particular the original bad hypothesis gives one further $\varpi$ of coefficient divisibility in this *standard-cusp* array on the prescribed ray. The statements below compute a second cusp without transporting that extra divisibility by assumption.

## F2. Exact local Fourier transform and its two integral scales

For $Y$ integral, the Fourier transform of $\varphi_{\xi,A}$ at $Y/p^2$ is zero unless
$$
               Y\equiv t c_{v_A}\pmod {p^2},\qquad
                           t\in(\mathbf Z/p^2)^\times .
$$
In that case it equals $p^{-1}\zeta_{p^2}\xi^{-1}(t)$. Indeed integration along the kernel of the primitive linear map $l_A$ forces this line, and the remaining one-dimensional Fourier integral is $p^{-2}\xi^{-1}(t)G(\xi)$. Writing $u=[a](1+pk)$, the Gauss sum with the stated character is
$$
 G(\xi)=\sum_{a\in\mathbf F_p^\times}\zeta_{p^2}^{[a]}
                 \sum_{k\in\mathbf F_p}\zeta_p^{(a-1)k}
          =p\,\zeta_{p^2}.
$$
The transform is zero outside $p^{-2}\Lambda$. For $\varphi_{\mathbf1,A}$ it is instead $1-1/p$ on $\Lambda$, $-1/p$ on $(pc_{v_A} t+p^2\Lambda)/p^2$ with $t$ nonzero modulo $p$, and zero elsewhere. These are respectively the primitive and imprimitive additive characters.

In particular the denominator of the quadratic norm on the Fourier support divides $p^2$, although the lattice argument has denominator $p^2$: $Q(c_{v_A})=0$, so $Q(y_0+p^{-2}t c_{v_A})\in p^{-2}\mathbf Z_p$. Upper unipotents with parameter in $\mathbf Z_p$ fix the original functions, and lower unipotents of depth $p^2$ fix them by Fourier transform. On diagonal units the new function has the indicated $\xi$ scaling up to the common quadratic Weil character. This is the local metaplectic level bound used here; it does not identify a particular eigenform with the weight-two trivial-nebentype level-$p^2$ Jacobian.

For the double-cusp comparison choose the local representative
$$
 w_{p^2}=\operatorname{diag}(p^{-1},p)
                     \begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
With the corresponding common Weil index $\epsilon_p$ (a root of unity, including the diagonal quadratic factor), its action is $\epsilon_p p^{3/2}\widehat\varphi(x/p)$. Thus dividing by $\epsilon_p\sqrt p$ gives the two integral dual tests $p\widehat\varphi(x/p)$. On $x=Y/p$ the primitive new test is
$$
      \zeta_{p^2}\xi^{-1}(t)\,\mathbf1_{Y=t c_{v_A}\bmod p^2};
$$
on the trivial test the values are $p-1$ for $Y=0\bmod p^2$ and $-1$ for $Y=pt c_{v_A}\bmod p^2$, $t\in\mathbf F_p^\times$. These last two cases have no primitive norm-$p^2 b$ points for $p\nmid b$, even allowing $Y=pY'$: the first implies $p^2\mid b$, and the second would make $Y'$ nilpotent modulo $p$ with unit determinant. All the displayed cusp operations are at $p$ alone in the adelic model; moving a chosen global cusp representative at a tame place must transport its actual test too.

The local difference $(\varphi_{\xi,A}-\varphi_{\mathbf1,A})/\varpi$ is integral at the original cusp. Even after the above $\sqrt p$ dual scaling, its value at a primitive $Y=t c_{v_A}\bmod p^2$ has valuation $-v_p(\varpi)$ exactly. This shows the one-$\varpi$ cost on the individual normalized Schwartz generators. The full physical coefficient sum has the additional cancellation described next.

## F3. Only a single cyclic line and one true neighbor occur

Suppose $Q(Y)=p^2b$ with $p\nmid b$. A primitive $Y$ defines a rank-one endomorphism modulo $p^2$: one of its entries is a unit and its determinant vanishes there. Since $Y^2=0\bmod p^2$ and both kernel and image are free rank-one direct summands, these two lines coincide. Thus there is exactly one cyclic line $A$ and for its given primitive generator exactly one unit $t\bmod p^2$ such that $Y=t c_{v_A}\bmod p^2$. Imprimitive $Y$ contributes zero to the primitive character test. This is unique on the full ring $\mathbf Z/p^2$, not just after reduction modulo $p$.

Use the reverse single-edge correspondence that recovers $Y=B_e X$ with $Q(X)=b$ from the line of $Y\bmod p$. In the incoming frame, $e$ is the line $b_0=(0,1)$ at $w$ and
$$
 X=\begin{pmatrix}\alpha&\beta\\\gamma&-\alpha\end{pmatrix},
 \quad \beta\in\mathbf Z_p^\times,\qquad
 Y=\begin{pmatrix}p\alpha&\beta\\p^2\gamma&-p\alpha\end{pmatrix}.
$$
At the adjacent vertex $z$ the unique $A$ therefore has generator $(1,-p\alpha/\beta)$ modulo $p^2$. For this normalization $t=\beta$. A different unit multiple $u_A$ of this generator gives $t=\beta/u_A^2$; if the frame has a unit determinant transport use its actual pairing as well. These factors belong in the formula in the chosen coordinates. The path attached to $A$ runs from $z$ back to $w$ and then towards the residual line
$$
                    (1,-\alpha/\beta)=X b_0 .
$$
Accordingly the endpoint in this dual sum is precisely $w_{Xb_0}$, a *single neighbor at the recovered vertex*, at every $X$. The change of lattice is compatible at the tame places: the theta argument there is $Y/p=\gamma_e^{-1}X\gamma_e$. Hence the original tame test of $X$ returns with the genuine reverse-edge transport. There is no replacement by a new norm twist or an average over extra cyclic lifts.

In the compact torus chart the involution $b_0\mapsto X b_0$ has an equally concrete description. The eigenvalues of $X$ are opposites. At a nonsplit place its action on $r=\bar u/u$ is $r\mapsto-r$, and on split nonhorizontal lines it does the same on $r=w/u$. Thus a character $r^j$ acquires the actual factor $(-1)^j$. The set being permuted is all first lines in the first case and all lines but the two eigenlines in the second.

Write $F_\xi^\#$ for the indicated dual theta after dividing by $\epsilon_p\sqrt p\,\zeta_{p^2}$. At $p$-unit $b$ it is the sum of $\xi^{-1}(t_{X,e})$ against the original $h(w_{Xe})$, over $w$, $Q(X)=b$ and the non-eigenlines $e$, with their full $\phi^{(p)}$ and stabilizer pairings. Its constant-in-$\xi$ coefficient vanishes after the full sum: since $X$ permutes the indicated set, the sum of $h(w_{Xe})$ is the old full Hecke trace $0$ at a nonsplit input; in the split case subtract its two actual horizontal neighbors, whose full toric periods are zero. Consequently at these indices the normalized Fricke companion is itself divisible by $\varpi$ and its first quotient is
$$
 \frac{[q^b]F_\xi^\#}{\varpi}\bmod\varpi
   =-\sum_{w,Q(X)=b}\frac{\phi_w^{(p)}(X)}{|\Gamma_w|}
       \sum_{e:\ Xe\ne e}
             \iota_{w\to w_{Xe}} h(w_{Xe})\,q_p(t_{X,e}).
                                                                    \tag{F2}
$$
This preserves all the true norms, markings and transports. At a chosen edge-compatible normalization $t_{X,e}$ is the upper-right entry $\beta$ above, equal to $-l_{b_0}(X)$; at other choices the preceding unit correction must be applied. The standard-cusp extra divisibility in (F1) is a property of the complete projected coefficient array. It has not been promoted to an extra $\varpi$ in the local Schwartz lattice or in (F2). Such a promotion, or an independently controlled integral modular comparison between the two cusp lattices on that eigensystem, is required to deduce that the fixed right-hand side of (F2) vanishes under the bad hypothesis.
