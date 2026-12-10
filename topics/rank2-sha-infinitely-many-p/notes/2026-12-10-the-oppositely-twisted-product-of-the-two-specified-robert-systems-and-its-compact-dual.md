# The oppositely twisted product of the two specified Robert systems and its compact dual

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $s=91$, and take a split nonanomalous marked prime $p>7$, $p\nmid s$, as in [the original marked cup](2026-12-10-the-marked-ideal-norm-and-the-opposite-selmer-group-of-the-prime-unit-extension.md). Write $\mathfrak p=(\pi)$, $\pi\bar\pi=p$, $v_0=\pi/\bar\pi$, $T=T_{\mathfrak p}E$, $W=T^{-1}$ and $\bar T=W(1)$. Set $\Sigma=\{\infty,\mathfrak p,\bar{\mathfrak p}\}$ and $S=\Sigma\cup\{w:w\mid30\}$. Use Tate-modified cohomology at infinity. Let $G=\Gamma_c\times\Gamma_d$ be the Galois group of the compositum of the $\mathbf Z_p$-extensions of $K$, $R=\mathbf Z_p[[G]]$, $I$ its augmentation ideal, and $B_m$ its subfield with group $G_m=G/p^mG$. Use $R^-$ and $R^+$ for the inverse and direct universal Galois actions, respectively.

The two systems are the $p$-only Robert units $\mathbf a\in H^1(G_{K,\Sigma},R^-(1))$ and the full old marked elliptic units with the inverse Tate character. Lift the latter as follows. Put $L_n=K(E[p^n])$, and write $u_n$ for the product of $\theta_s$ on the original 648 points $A+\Omega/p^n$, where the old orbit is transported by the inverse of $[p^n]$ in $E[90]$. Let $w_n$ be the chosen compatible basis of $W(-1)/p^n$. At $B_m$ the compatible reductions for $n\ge m+1$ are
$$
 e_{m,n}=\operatorname{Cor}_{L_n/B_m}([u_n]\otimes w_n)
 \in H^1(G_{B_m,S},W/p^n).
$$
Here $B_m\subseteq L_n$ by the CM ray description. For fixed $m$, the norm relation for $u_n$ and compatibility of $w_n$ identify the reductions. Indeed after reducing the twist at the next level modulo $p^n$ it descends to $L_n$ and the projection formula applies. Corestriction on the $B_m$ is transitive. Shapiro therefore gives $\mathbf e\in H^1(G_{K,S},R^-\otimes W)$ with augmentation $b\eta_K$, where $b$ retains the actual integral smoothing and index in the marked class. Set $\mathbf e^+=\iota_*\mathbf e$ for the coefficient involution $\iota([g])=[g^{-1}]$. Its coefficient is $R^+\otimes W$. The construction of both systems and the finite marked symbols are given in [the anticyclotomic Robert calculation](2026-12-10-the-anticyclotomic-derivative-of-a-specified-robert-system-in-the-original-prime-unit-cup.md).

Multiplication $R^-\widehat\otimes_{\mathbf Z_p}R^+\to R$ is equivariant for the trivial Galois action on the target. Inflate the first factor to $S$, multiply the two coefficients, and denote the resulting ordered cup by
$$
 \mathscr C=\mathbf a\cup\mathbf e^+
 \in H^2(G_{K,S},\bar T)\widehat\otimes_{\mathbf Z_p}R.
$$
The equality of this target with the cohomology for the trivial $R$-factor follows from flat change of scalars on the perfect complex. There is an integral finite-group formula
$$
 \mathscr C_m=\sum_{r\in G_m}[r]\,
   \operatorname{Cor}_{B_m/K}(a_m\cup r e_m).                         \tag{1}
$$
In fact the tensor of the two permutation modules at level $m$ is the disjoint union of the regular orbits $\{(h,k):hk=r\}$. The stabilizer is $G_{B_m}$. Shapiro at $(1,r)$ restricts the first class to $a_m$ in that coordinate and takes $r e_m$ in the second. In this orbit multiplication to $[r]$ is the ordinary augmentation of an induced module and thus gives corestriction. This argument computes each coefficient before applying any specialization. In particular (1) involves no division by $p^{2m}$. Every finite character now specializes opposite characters on the two inputs and the same $\bar T$ on the output.

Use $t_c,t_d$ for the chosen generator increments and $L_c,L_d$ for the two local reciprocity coordinates of $\bar\pi$ at $\mathfrak p$. In the previous [two-variable integral generation theorem](2026-12-10-the-specified-two-variable-robert-unit-generates-the-integral-cohomology-line.md), $\mathbf a$ has zero augmentation, a unique coefficient lift to $I R^-(1)$ and an explicit reduction modulo $I^2$. Thus $\mathscr C$ has zero augmentation and
$$
 \mathscr C\bmod I^2
 =-\frac{b(s^2-1)}6\left\{
       L_c([p]\cup\eta_K)t_c+
       L_d([v_0]\cup\eta_K)t_d\right\}.                              \tag{2}
$$
Here (2) lies in $H^2(G_{K,S},\bar T)\otimes I/I^2$ itself. This follows directly by multiplying the lift of $\mathbf a$ by $\mathbf e^+$ and reducing. Dependence on the derivative of the second unit drops out because the first factor has augmentation zero.

## A faithful test on the compact cohomology of the Tate coefficient

Write $X=H_c^1(G_{K,S},T)$. In these hypotheses each original finite place has $H^0(K_w,T)=0$, and the modified infinite group is zero. The compact class is therefore uniquely determined by its image in $H^1(G_{K,S},T)$, with image the kernel of localization at all the places of $S$. For $x\in X$ define
$$
 d_S(x)=\mathbf e^+\cup x\in H_c^2(G_{K,S},R^+),\qquad
 d_\Sigma(x)=j_!d_S(x)\in H_c^2(G_{K,\Sigma},R^+),
$$
where $j$ is the open immersion obtained by inverting the additional old primes. Extension by zero on compact cohomology applies here after the evaluation $W\otimes T=\mathbf Z_p$ has removed their ramification.

In the minimal integral model for $R\Gamma(G_{K,\Sigma},R^-(1))$ the only differential is a row $(A,B):R^2\to R$ in degrees one and two. The elements $A,B$ have no common height-one divisor and $\mathbf a=u(B,-A)$ for $u\in R^\times$, with the ordering of that model. The derived global duality over $R$ makes the compact complex with the opposite action the transpose dual shifted by $-3$. Consequently the pairing with $\mathbf a$ is exactly the injection
$$
 H_c^2(G_{K,\Sigma},R^+)=R^2/R(A,B)^{\mathrm{tr}}
  \ \lhook\joinrel\longrightarrow R,\qquad
        (x_1,x_2)\longmapsto u(Bx_1-Ax_2).                           \tag{3}
$$
With the displayed convention its image is $(A,B)$. Injectivity uses the absence of a common factor in the factorial ring $R$, including at height one above $p$. This is duality for the full integral complexes. [Lim and Sharifi, Theorem 4.5.1](https://ems.press/content/serial-article-files/26190?nt=1).

Associativity of cup and the projection formula for the open immersion identify the pairing of $\mathscr C$ with $x$ with the value of (3) on $d_\Sigma(x)$. Hence
$$
 \langle\mathscr C,x\rangle=0
 \quad\Longleftrightarrow\quad d_\Sigma(x)=0
 \quad\Longleftrightarrow\quad d_S(x)\text{ is }R\text{-torsion}.     \tag{4}
$$
For the last assertion, the localization sequence shows that $\ker j_!$ is an image of the sum of the groups $H^1(k_w,R^+)$ for the removed old places. In each group the element $[\mathrm{Fr}_w]-1$ is zero as an operator. This is a nonzero element of $R$, since the image of the positive integer $Nw>1$ in the cyclotomic pro-$p$ quotient is nontrivial. Thus every member of the kernel is torsion, and conversely the target is torsion-free by (3). The first condition in (4) is also equivalent to the vanishing of its scalar specialization at every finite character of $G$. Indeed the specializations recover the coefficients over a characteristic-zero splitting field at each finite level, and $R$ is the inverse limit of the integral group rings. This last argument is applied to the scalar in $R$.

At the base, $[v_0]\cup\eta_K$ gives one functional on the fully strict group after duality. To descend it to the corresponding quotient in a usual Selmer group one must impose the appropriate local framings and annihilate its Mordell–Weil submodule. Formula (4) describes the common kernel of the entire two-variable set of evaluations on the strict group. A bound on the dimension of the strict group or of its additional Tate–Shafarevich directions would require a bound on that kernel and on the image of $x\mapsto d_\Sigma(x)$. The single $R$-rank of the ideal in (3) gives no such bound on a $\mathbf Q_p$-linear image in $R[1/p]$.
