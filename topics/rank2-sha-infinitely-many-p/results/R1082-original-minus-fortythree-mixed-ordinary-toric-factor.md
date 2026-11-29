# R1082：原−43全mixed普通比较

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 真43 Eichler的两个端点迹都保两项，同号由(43/p)=1与ρ(−1)=1支付；原全q/p箭头及质量给unit×S1Θq，S1已在原Frob3为单位。只剩左完整二阶及原primitive局部log的实际比较，未声称非零。

[全箭头](R1082-faithful-quaternion-arrows-and-split-toric-element.md)、[原四点与右单位](R1082-original-minus-fortythree-four-point-certificate.md)、[有理Petersson度数](R1082-ordinary-petersson-and-common-diamond-degree.md)。

Use the curve $E=389{\rm a}1$, $D=389$, and the original Marannino data with $K=\mathbf Q(\delta)$, $\delta^2=-43$. Take $p$ from the simultaneous Frobenius-three unit result. In particular $p=3\bmod8$, $(-43/p)=-1$, $(D/p)=-1$, and $E$ is ordinary. The high-weight theta character is now $\psi((a))=a^j$, $j=(p+1)/2$ even. Its finite conductor is one and the two theta forms before adding $q$ have level $43$ and nebentypus $\chi_{-43}$. Their product has trivial nebentypus. Take a split $q=\mathfrak q\bar{\mathfrak q}$, $v_p(q-1)=1$, prime to $43Dp$, and the primitive opposite $q$-ray weights $\rho(a_1/b_2)$ as in the earlier ordered mixed-arrows calculation. Work in $A=k[\varpi]/\varpi^{p-1}$, $\varpi=\zeta_p-1$. The original mixed degeneracy applies $d^{-1}$ after substituting $Dz$ on its first leg, with no dilation on the second leg.

Use $B=K+KJ$, $J^2=-D$, $x=b+aJ$. Write $\Lambda_v$ for the lattices of the root maximal order used in the four-point certificate. The element-sum weight is $1/4$ since $\mathcal O_K^\times=\{\pm1\}$. Away from $43$, the original lattice $\mathcal O_K+\mathcal O_KJ$ is maximal. There are no exclusions at $43$ in either theta series. At $43$ choose $j_{43}^2=-D$, $j_{43}=16\bmod43$ and represent $J=j_{43}\,{\rm conj}$. In the basis $(1,\delta)$ the operator $x$ has matrix
$$
 \begin{pmatrix}b_0+j_{43}a_0&-43(b_1-j_{43}a_1)\\
 b_1+j_{43}a_1& b_0-j_{43}a_0\end{pmatrix},
 \quad a=a_0+a_1\delta,\quad b=b_0+b_1\delta .
$$
Thus the original determinant lattice there, with all $a,b$ retained, is precisely the Eichler lattice preserving $\Lambda=\mathcal O_{K,43}$ and $L=\delta\Lambda$, of index $43$ in $\operatorname{End}\Lambda$.

For clarity take the weight-two normalized slash and the finite local determinant Weil representation with conductor-$\mathbf Z_{43}$ additive character. The first trace is computed on unimodular determinant lattices as follows. For $\ell=43$, let $M=\bigl(\begin{smallmatrix}O&\ell O\\O&O\end{smallmatrix}\bigr)$ and $M^\vee=\bigl(\begin{smallmatrix}O&O\\\ell^{-1}O&O\end{smallmatrix}\bigr)$. The Fourier term contributes $\ell^{-1}1_{M^\vee}$ and summation over upper translations contributes $\ell 1_{\det\in O}$. In $M^\vee$ the integral determinant condition is the union of its integral lattice and the lattice preserving $L$, intersecting in $M$. Addition of the identity coset therefore gives exactly
$$
 1_{\operatorname{Hom}(\Lambda,\Lambda)}+
 1_{\operatorname{Hom}(L,L)} .
$$
At the second endpoint normalized $W_{43}$ gives $M^\vee$ with $43\det$; the same argument uses its new dual $\ell^{-1}M$. The two resulting bold lattices are $\operatorname{Hom}(L,\Lambda)$ and $\operatorname{Hom}(\Lambda,\ell^{-1}L)$, now with quadratic form $\ell\det$. Scaling by $\ell$ identifies the latter with $\operatorname{Hom}(\Lambda,L)$ with $\det/\ell$. These are the degree-normalized forms on the two crossed vertex pairs. There is no scalar from a ramified character at $43$: the local input is the characteristic function of the displayed integral order and the split determinant has Weil index one. The prime-to-$p$ trace at weight $p+1$ can alternatively be computed after multiplying the weight-two form by the Hasse invariant. For the second normalized slash the determinant correction is $\ell^{(p-1)/2}$ or its inverse according to slash convention. It equals $(43/p)=+1$. The first trace uses determinant-one representatives and incurs no such factor.

At $q$ and $p$ one can retain the physical coordinates independently. Here are all surviving terms. At $q$ the second column of $x$ is $(-Da_1,b_2)^t$. Dividing its two nonzero residues gives $\rho(-D)^{-1}\rho(t)$. For each $t\in\mathbf F_q^\times$ the incidence lattice $M_t$ consists of the arrows taking $\Lambda_q$ to $\Lambda_q$ and the line lattice of $e_2$ into the line lattice of $(t:1)$. On a zero column the full sum of $\rho(t)$ is zero in characteristic zero. Taking the two $q$-traces as above gives the full union of two endpoints or crossed endpoints; the term independent of $t$ always vanishes. The surviving left vertex is $v_t$, the $q$-neighbor of the global root on line $(t:1)$. Right horizontal translation at $q$ has genus value $(q/p)=+1$.

At $p$, take $j_0\in\mathcal O_{K,p}^{\times}$ with $Nj_0=-D$. For a primitive $x$ of norm divisible by $p$ let $\mathbf F_p z$ be its kernel for the representation $x(z)=bz+aj_0\bar z$. The full $p$-weight is
$$
 \frac{a^jb^j}{DNa}=\frac{(-1)^j j_0^j}{D}(Nz/p).
$$
In the shell at depth $e$, attach $\operatorname{Hom}(p^{-e}L_{p^e},\Lambda_p)$ with form $\operatorname{nrd}/p^e$ to each primitive line. A primitive arrow of norm divisible by $p^e$ has a unique kernel line. For $p\mid x$ and $e=1$, the complete signed sum is zero; for $e>1$, each lower admissible line has $p$ lifts of the same sign. Thus the shell really is the right sphere of the original ordinary projection over $A$, before any characteristic projector at $q$. Denote its signed $\phi$-sum by $S_e$. The $p$-tree relation gives $S_2=a_p(E)S_1$ and $S_e=a_p(E)S_{e-1}-pS_{e-2}$ for $e\ge3$, so the ordinary projection yields $a_p(E)^{-1}S_1$ modulo $p$. By the original Frobenius-three unit result and CST, $S_1$ is a $p$-unit on this positive density set. It contains every element of $\operatorname{Pic}(\mathbf Z+p\mathcal O_K)$ once.

The $43$-shift of either vertex is the global principal ideal $(\delta)$ with units everywhere else. Transport via the global element $\delta$ multiplies the left $q$-character by $\rho(\delta/\bar\delta)=\rho(-1)=1$, including the inverse convention. It multiplies the right signed $p$-sphere by $(N\delta/p)=(43/p)=+1$. The two terms of each actual trace at $43$ therefore give the same contribution. The fixed-level $f_E$ theta kernel on two maximal vertices has scalar $2\phi(v)\phi(w)/\langle\phi,\phi\rangle$ on $f_E$, where the function pairing weighs $w_i^{-1}$; its $n=1$ term is $2w_i\delta_{ij}$. Taking the true $q$ and $43$ traces before fixed-level Hecke projection, the final scalar for either ordered pair of endpoint traces, on the first mixed frame, is
$$
 \frac14\,\frac{(-1)^j j_0^j}{D}\,\rho(-D)^{-1}
 \frac{4}{a_p(E)\langle\phi,\phi\rangle}\,
 S_1\Theta_q(\rho),\qquad
 \Theta_q(\rho)=\sum_{t\in\mathbf F_q^\times}\rho(t)\phi(v_t).
$$
The $\frac14$ is the ideal-element mass. In the factor $4$ the two factors of $2$ come from the full $43$ trace and the Brandt kernel respectively. The entire prefactor, including $S_1$, is a unit outside a fixed finite set along the stated ray. This formula measures the modular-form side at its explicit mod-$p$ coefficient precision.

The root value $\phi(v_0)$ vanishes by the trivial-character CST formula, and its two horizontal $q$-neighbors are principal. Consequently $\Theta_q(1)=(a_q(E)-2)\phi(v_0)=0$ over $\mathbf Z$. Conjugation by $J$ sends $t$ to $-D/t$ and acts on the eigenvector by $a_D=+1$, giving $\Theta_q(\rho)=\rho(-D)\Theta_q(\rho^{-1})$. The real normalization has even faithful valuation, with first possible term
$$
 [\varpi^2]\,\rho(-D)^{-1/2}\Theta_q(\rho)
      =\tfrac12\sum_t\operatorname{ind}_q(t)^2\phi(v_t)\pmod p .
$$
Thus the $p$-unit on the right really belongs to the original $K=-43$ comparison; the independent nonzero/precision questions concern the actual left split-prime period and the primitive local log for the target Euler-system class. No characteristic-zero norm at the prime $q$ has been divided by $p$ in these finite traces.

Sources: the earlier mixed-quaternion-arrow calculation for the full incidence test, the companion four-point certificate for the right unit, [Cai–Shu–Tian, Theorem 1.2](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) for the genuine genus period, and [Marannino, Setting 3.7, Remark 3.18 and Theorem 5.2](https://link.springer.com/article/10.1007/s40687-026-00651-w) for the original source and rational log comparison.
