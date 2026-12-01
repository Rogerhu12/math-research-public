# A fixed-weight torsion Fourier sum bounds the order of the original arithmetic zero by the cyclotomic degree

**已证明。** 对固定 $E_{137}$ 的每个充分大惰素数，令 $e_p$ 为原完整椭圆单位在真正权一算术点的 Mellin 零阶，$N=p^2-1$。则
$$
 e_p\le\bigl(\tfrac34+O_E(1/\log p)\bigr)\varphi(N)
     \le\bigl(\tfrac14+O_E(1/\log p)\bigr)p^2.
$$
对每个固定 $\epsilon>0$，还有一组正 Dirichlet 密度的惰素数满足 $e_p<\epsilon p^2$。证明在同一闭权盘的 $U=2/N$ 对原函数取值，所得三次固定权的完整加权扭值不为零。其复共轭可由三次绝对收敛格和同时界住，分点域在研究素数处的全分歧降低了范数代价。没有把单位群的不同 tame 特征判为具有相同的 $p$ 进估价。

### A value on the original arithmetic disk

Put $I=\mathbf Q(i)$, $\Phi=I_p$, $\mathcal O=\mathbf Z_{p^2}$, and use the same $g$, $b=d\log g/\omega_E$, and invariant derivation $D$ as in [the original arithmetic Mellin calculation](R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md). In what follows $d=137$ is the twist, and the auxiliary angular exponent is two. Write $B=D^2b$, a fixed rational function over $I$. All its poles are at the fixed nonzero prime-to-$p$ marks of $\operatorname{div}(g)$, of order at most three.

Take a generator $P$ of $E[p]$ over $\mathcal O/p$ and identify $k=\mathcal O/p$ through the original CM action. Write $\vartheta(a)=[a]^2$ for $a\in k^\times$. The square brackets are Teichmüller lifts in the fixed embedding at $p$, and are global algebraic roots of unity of order dividing $m=N/2$. Define
$$
 S_p=\sum_{a\in k^\times}\vartheta(a) B([a]P).                 \tag{1}
$$
The points in (1) depend only on $a\bmod p$; in their argument $[a]P$ can equally be evaluated by any Gaussian integer representative of $a$. In particular
$$
 S_p\in F=I(E[p],\mu_m).
$$

Let $\mu$ be the Schneider--Teitelbaum additive distribution of the **unprojected** $b$ and let $\Omega_{\rm LT}$ be the Lubin--Tate Fourier period. In an invariant logarithm coordinate the Fourier transform of $\Omega_{\rm LT}^2x^2\mu$ is $B$. This follows by twice differentiating the analytic character kernel. Projection of $b$ to its scalar tame component averages the pushforwards of $\mu$ under multiplication by the Teichmüller group. Thus on every test function invariant under that group the unprojected distribution agrees with the one used to define $M_g$.

Write $\lambda_P$ for the nontrivial additive character of $k$ given by the Fourier point $P$. Its value at the point $[a]P$ on argument $x$ is $\lambda_P(ax\bmod p)$. Put $G_\vartheta=\sum_{a\ne0}\vartheta(a)\lambda_P(a)$. Changing variables in this finite sum gives zero on $p\mathcal O$ and $\vartheta(x)^{-1}G_\vartheta$ on $\mathcal O^\times$. The ordinary product with the inverse-character Gauss sum is $\vartheta(-1)p^2$, so $G_\vartheta\ne0$ and $v_p(G_\vartheta)\ge0$. Since $x^2\vartheta(x)^{-1}=\langle x\rangle^2$ and $2/N\in\mathbf Z_p$, we obtain the exact identity on the original closed disk
$$
 S_p=\Omega_{\rm LT}^{\,2}G_\vartheta\, M_g(2/N).             \tag{2}
$$
It uses the primitive unit support and the same weight-one tame projection as the derivative at $U=0$. The period has positive valuation $p/N$, by [Schneider–Teitelbaum, Lemma 3.4(b)](https://arxiv.org/pdf/math/0102012); the same Fourier character parametrization identifies the nonzero first-division points with the nontrivial additive characters used here.

### Nonvanishing with the complete markings

Write $\Omega=\Omega_d^+$, let $f$ be the original Gaussian conductor generator, and let $n_0$ be the fixed rational smoothing integer prime to $p$ and congruent to $1$ modulo the conductor. In the complex uniformization, $E_3(z)=\sum_{\lambda\in\Omega\mathbf Z[i]}(z+\lambda)^{-3}$ converges absolutely. For $\operatorname{div}(g)=\sum n_T[T]$ one has
$$
 B(z)=2\sum_T n_T E_3(z-T).
$$
Indeed the logarithmic derivative is a sum of completed zeta functions at $z-T$ up to a constant, and the second holomorphic derivative kills the completion. Use the complete ray-class indexing of [the original fixed Gaussian divisor](R1082-one-fixed-rational-torsion-divisor-and-one-elliptic-logarithm-read-the-supersingular-critical-quotient.md). In an embedding into $\mathbf C$, let $\vartheta_{\mathbf C}$ denote the chosen embedding of the roots of unity and write $P=\Omega\beta/p$ for a Gaussian integer $\beta$ prime to $p$. The translates of the basic Robert factor are indexed by primary residues $\alpha\bmod f$ coprime to $f$, at $T_\alpha=\Omega\gamma_\alpha\alpha/f$, where $\gamma_\alpha=(N\alpha/137)$. In the basic positive term $E_3(aP+T_\alpha)$ the change $a\mapsto\gamma_\alpha a$ removes the sign from the argument at the price of the factor $\gamma_\alpha$, because $\vartheta_{\mathbf C}$ is even. The odd quotient doubles the answer, and the full smoothing gives the nonzero factor
$$
 n_0^2-n_0^3\,\vartheta_{\mathbf C}(n_0)^{-1}.
$$
Here we used $\sum_{R\in E[n_0]}E_3(z+R)=n_0^3 E_3(n_0z)$, $n_0T_\alpha=T_\alpha$ and reindexing of the $p$-torsion generator. Its two terms have absolute values $n_0^2,n_0^3$.

To verify the nonvanishing of the remaining sum, the linear forms in the denominators after clearing the denominator $pf$ in period-one coordinates have numerators
$$
 \xi=p\alpha+f\beta a+pf\lambda,\qquad \lambda\in\mathbf Z[i].
$$
Equivalently the original complex arguments are $\Omega\xi/(pf)$. Since $-p$ is primary, $-\xi$ is primary. By the Chinese remainder theorem, as $\alpha,a,\lambda$ vary, $\eta=-\xi$ ranges once through all primary Gaussian integers prime to $pf$. Indeed $\eta\equiv-p\alpha\bmod f$ and $\eta\equiv-f\beta a\bmod p$. The dyadic primary marking and the full $137$ packet are thereby both retained. One has $\gamma_\alpha=(N\eta/137)$ and $\vartheta_{\mathbf C}(a)=\vartheta_{\mathbf C}(-f\beta)^{-1}\vartheta_{\mathbf C}(\eta)$. Therefore, up to nonzero constant factors already accounted for, the sum is
$$
 \sum_{\substack{\eta\ {\rm primary}\\(\eta,pf)=1}}
       \frac{(N\eta/137)\vartheta_{\mathbf C}(\eta)}{\eta^3}.
$$
This is an Euler product with its displayed excluded primes. Primary generators multiply, the coefficient is multiplicative, and absolute convergence follows from $\sum_{\mathfrak a} (N\mathfrak a)^{-3/2}<\infty$. Every Euler factor is nonzero. In particular $S_p\ne0$ in its actual global field.

### The archimedean and local degrees

There is one positive integer $A$, independent of the study prime, such that every $A\,B([a]P)$ is an algebraic integer. Here is a model justification that includes the bad primes. Outside a fixed finite set the curve has a good proper model, $B$ has no vertical poles, and its horizontal pole sections are among a fixed collection of nonzero torsion points killed by an integer $M$. At a residue prime $\ell\ne p$ the $p$-component of $[a]P$ retains exact order $p$, whereas the reduction of any pole is killed by $M$ with $p\nmid M$. At $\ell=p$ the supersingular reduction sends $[a]P$ to the identity and all nonzero labels retain their orders. Thus no evaluated section meets the horizontal pole locus. At each of the finitely many exceptional primes we can pass to a fixed finite local extension with good reduction (the curve has potentially good reduction everywhere), containing all fixed labels. Clear the vertical pole orders of $B$ there by one fixed power of the rational residue prime. The same argument with the preserved $p$-component applies. Properness and regularity off the polar divisor then prove the integrality assertion. It follows that $A S_p$ is an algebraic integer.

In any complex embedding the values of the coefficient character in (1) have absolute value one. The fixed rational function $B$ has the lattice representation above in the conjugate period frame, with finitely many choices for its marked data. For each fixed pole $T$, the complete $p$-grid gives
$$
 \sum_{W\in E[p]}\sum_{\lambda\in\Omega\mathbf Z[i]}
                  |W-T+\lambda|^{-3}
 =p^3\sum_{\lambda\in\Omega\mathbf Z[i]}|-pT+\lambda|^{-3}
 \ll_E p^3 .
$$
Multiplication by the varying prime keeps $pT$ in a fixed finite collection of nonzero marks. This proves $|\sigma(A S_p)|\le C_Ep^3$ for every embedding, for the actual fixed choice of smoothing.

The CM image over $I$ on $E[p]$ has order exactly $N$ by the full local Lubin--Tate inertia image and the global CM-line action. In the completion $I(E[p])_{\mathfrak p}/I_p$ the extension is totally ramified of degree $N$. Since $8\mid N$, one has $4\mid m$, so **$I\subset\mathbf Q(\mu_m)$**. For the chosen prime $\mathfrak P$ of $F$ over $p$,
$$
 [F:\mathbf Q]\le N\varphi(m),\qquad [F_{\mathfrak P}:\mathbf Q_p]\ge 2N.
$$
For any nonzero algebraic integer $Y\in F$, the absolute norm receives a contribution $[F_{\mathfrak P}:\mathbf Q_p]\,v_p(Y)$ to its $p$-valuation from this one prime; the other primes contribute nonnegative terms. Apply this to $Y=A S_p$, excluding divisors of $A$. The archimedean bound gives
$$
 v_p(S_p)\le\frac{\varphi(m)}2
              \left(3+\frac{\log C_E}{\log p}\right).
                                                                 \tag{3}
$$
In particular no Galois-invariance of the valuation under changes of the embedding of $\mu_m$ is needed.

### The true order and a positive-density consequence

From [the normalized distribution coefficient estimate](R1082-a-single-fixed-hecke-weight-carries-the-whole-integral-selmer-bounds-at-all-of-its-supersingular-arithmetic-primes.md), if $pM_g(U)=\sum_{j\ge e_p}c_j U^j$ then $v_p(c_j)\ge (p-2)j/(p-1)-1$. Apply this to the unit $U=2/N$ and use (2), (3). Since $v_p(G_\vartheta),v_p(\Omega_{\rm LT})\ge0$,
$$
 e_p\le\frac{p-1}{p-2}\bigl(v_p(pM_g(2/N))+1\bigr)
 \le\bigl(\tfrac34+O_E(1/\log p)\bigr)\varphi(N).
$$
Here $\varphi(m)=\varphi(N)/2$ since $4\mid N$. For $p>3$, $6\mid N$, proving the claimed uniform bound by $p^2/4+O_E(p^2/\log p)$.

Finally, choose a squarefree product $L$ of odd primes so large that $\tfrac34\prod_{\ell\mid 2L}(1-1/\ell)<\epsilon$. Every prime $p\equiv-1\bmod 4L$ is inert, and $2L\mid N$. The strict inequality absorbs the error for large $p$, and Dirichlet's theorem gives positive Dirichlet density for this progression. This proves the stated frequency result, including $\liminf e_p/p^2=0$. It does not yet bring the true order down to two on an infinite set.

A quantitative subsequence follows from Linnik's theorem. For $y\to\infty$ put $L_y=4\prod_{3\le\ell\le y}\ell$, the product being over primes, and choose the least prime $p_y\equiv-1\bmod L_y$. We have $L_y-1\le p_y\ll L_y^A$ for an absolute $A$ by [the least-prime-in-a-progression theorem](https://www.impan.pl/shop/en/publication/transaction/download/product/83078). Thus $\log\log p_y=\log y+O(1)$ by the prime number theorem. All primes $\ell\le y$ divide $p_y^2-1$. Mertens' product theorem and (3) give the unconditional quantitative refinement
$$
 \liminf_{\substack{p\to\infty\\p\equiv3\bmod4}}
 \frac{e_p\log\log p}{p^2}\ \le\ \frac{3e^{-\gamma}}4.
$$
