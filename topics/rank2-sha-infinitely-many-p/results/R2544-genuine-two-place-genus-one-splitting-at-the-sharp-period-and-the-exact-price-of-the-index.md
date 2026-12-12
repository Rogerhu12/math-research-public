# R2544 — Genuine two-place genus-one splitting at the sharp period and the exact price of the index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-genuine-two-place-genus-one-splitting-at-the-sharp-period-and-the-exact-price-of-the-index.md)。以下保留全部证明正文。

# Genuine two-place genus-one splitting at the sharp period and the exact price of the index

Fix either Gaussian rank-two curve $E$, two genuine rational points $P_1,P_2$ and their fixed split torus extension as in [R2540](../notes/2026-12-12-sharp-period-genus-one-splitting-of-an-explicit-two-place-cyclic-algebra-on-every-old-point-candidate.md). Let $p$ be any sufficiently large study prime of either type. Choose a basis of $L=E(\mathbf Q_p)^{\wedge p}\simeq\mathbf Z_p$, and write the two local points as $p^a u_1,p^a u_2$, with $(u_1,u_2)$ primitive. Fix $e\ge1$ and put
$$
                       n=p^e,\qquad k=e+a,\qquad m=p^k,\qquad R=\mathbf Z/m .
$$
Take good rational auxiliaries $\ell$ inert in $\mathbf Q(i)$ with $v_p(\ell+1)=k$. Both at $p$ and at $\ell$ we require the local period to be $m$, and the marked Brauer invariants at $\ell$ to be $(u_1/n,u_2/n)$, opposite at $p$. Require a local point at every other place and global period exactly $m$. An auxiliary is a **candidate** when the marked values at $\ell$ can be achieved by a primitive local character. This uses only reductions of the two rational points. We have enlarged the local order at $\ell$ by the genuine logarithmic index, allowing an unconditional positive supply with the two specified places alone.

Let $S_m=\operatorname{Sel}_m(E/\mathbf Q)$ and define $b=b_m$ by
$$
                     \operatorname{loc}_p S_m=p^b L/mL,\qquad 0\le b\le a.
$$
Among candidates the relative density admitting the required period-$m$ torsor, with its index free, is
$$
                     A_e=\frac{p^{a-b}}{|\Sha(E/\mathbf Q)[m]|}.     \tag{1}
$$
The relative density admitting such a curve of **index also $m$** is
$$
                     B_e=p^{-b}A_e=\frac{p^{a-2b}}{|\Sha(E/\mathbf Q)[m]|}.
                                                                         \tag{2}
$$
In particular $B_e>0$ for every large $p$ and every $e$, regardless of local saturation or elliptic Wieferich divisibility. Every index-$m$ witness has a degree-$m$ closed point and its relative constant Brauer group is exactly the cyclic subgroup of order $n$ supported at $p,\ell$. Thus one obtains genuine splitting curves for the explicit algebra with invariants $\pm1/n$, the two marked rational evaluations prescribed, and no additional place of bad local solubility. Both the global period and index attain the lower bound imposed by the local data.

There is also an exact formula for the least index among period-$m$ witnesses at each successful prime. Conditional on the success measured by (1), take $x$ uniform in $\mathbf Z/p^b$. If $x=0$ the least index is $m$. Otherwise it is
$$
                                m p^{a-v_p(x)} .                        \tag{3}
$$
In particular the conditional probability of the least index $mp^j$ is $(1-1/p)p^{-(a-j)}$ for $a-b<j\le a$. This accounts for all possibilities together with the mass at $m$.

## The candidates and the finite marking

At $\ell$ the $p$-primary point group is cyclic of order $m$, since $a_\ell(E)=0$, $v_p(\ell+1)=k$, and $\ell=-1\bmod p$ excludes full rational $E[p]$ over $\mathbf F_\ell$. Set $W_m=\langle P_1,P_2\rangle\bmod m$, a free rank-two subgroup of $S_m$. Relative to a primitive character at $\ell$, the old row on $W_m$ must be a unit multiple of $p^a(u_1,u_2)$ in $R^2$. There are $\varphi(n)$ such rows, so the candidate density in the indicated linear family is $\varphi(n)/m^2$. After normalizing its old restriction to $p^a(u_1,u_2)$, the possible primitive character is determined up to the group of units congruent to one modulo $n$. At $p$ the characters giving the opposite pair are exactly the corresponding multiples of the primitive character of coefficient $-1/m$. Use the order-$p^{k+e-1}$ cyclotomic layer in $\mathbf Q(\mu_{p^{k+e}})$ with parameter $\ell$ for the two-place cyclic algebra. Frobenius at $\ell$ on this layer has order $n$, and a unit power normalizes the invariants as in R2540.

For any fixed finite $R$-submodule $M$ of global finite cohomology unramified at $\ell$, with all local ramification allowed only at a fixed finite set as $\ell$ varies, Frobenius evaluation paired against a primitive singular character gives a uniform functional on $M$. Here one conditions on the linear conjugacy data in the stated inert family. The marked translation image over the joint linear field is all $\operatorname{Hom}_R(M,E[m])$ by central scalar restriction, the full matrix algebra acting on $E[m]$, and finite $R$-duality, as in [R2476](../notes/2026-12-12-the-exact-independent-distribution-of-original-period-realization-by-whole-quadratic-point-groups.md). The Frobenius cokernel at level $m$ is a free direct summand quotient of rank one. Its projected translation dual is therefore all of $M^\vee$. Conditioning on the linear field through level $k+1$ enforces the exact valuation of $\ell+1$ without reducing that image. The expressions below are unaffected by rescaling choices of generators. Once the old row is fixed and normalized, the row on $M$ is uniform among its $|M|/m^2$ extensions for $M\supset W_m$. Indeed $R$ is self-injective, or one may use perfect character duality on finite abelian groups of exponent dividing $m$.

The local values are attained by a global $m$-torsion Weil–Châtelet class if and only if the characters at $\ell,p$ cancel on $S_m$ by finite Poitou–Tate. The functional at $p$ has image $p^bR$. Keeping its old normalization, its multiples by $1+nR$ give $p^{a-b}$ distinct possibilities. The number of extensions on $S_m$ is $|S_m|/m^2=|\Sha[m]|$ by Kummer theory. This proves (1). The imposed local periods force global period $m$ in every case.

## The local hyperbolic plane and the extra condition on the index

Let $\mathcal K\subset H^1(\mathbf Q_p,E[m])$ be the Kummer line. Local Tate duality and the free cyclic local point and singular modules give a free plane over $R$. Fix a generator $h$ of $\mathcal K$. There is a unique lift $\tau$ of the normalized primitive singular character at $p$ with vanishing degree-$m$ theta obstruction. Existence follows from local period equals index. Changing a finite lift by a multiple of $h$ changes its obstruction by evaluation of the primitive singular character, a bijection on $R$. Since $m$ is odd, the symmetric theta obstruction for $m[O]$ is quadratic and polarizes to the local Weil cup. In suitable value coordinates its form and pairing on $Rh\oplus R\tau$ are
$$
            q(xh+y\tau)=xy,\qquad
            (xh+y\tau,x'h+y'\tau)=xy'+x'y.
$$
One may keep a common unit in these formulas without changing any counts. The Kummer and transverse axes each have zero obstruction. We use the finite pairing, rather than completing a nonprimitive singular class to a basis. See [Clark–Sharif, Section 2](https://msp.org/ant/2010/4-2/ant-v4-n2-p02-p.pdf).

Let $U$ be the finite Selmer group relaxed only at $p$, ordinary everywhere else. Local duality and finite Poitou–Tate give
$$
         |U|=|S_m|p^b,\qquad
     \operatorname{loc}_p U=p^bRh\ \oplus\ p^{k-b}R\tau.            \tag{4}
$$
Indeed the image in the singular quotient annihilates $\operatorname{loc}_p S_m=p^bRh$, hence is $p^{k-b}R\tau$ and has order $p^b$. The intersection with $\mathcal K$ is exactly $\operatorname{loc}_p S_m$. Every global element of $U$ has zero theta obstruction at $p$, since its other localizations are Kummer and global Brauer reciprocity applies. When $b>0$ lift a generator $p^{k-b}\tau$ in the image by $xh+p^{k-b}\tau$. Its zero quadratic value gives $x\in p^bR$, so its first coordinate can be subtracted within the image. This proves the direct sum. For $b=0$ the singular image vanishes.

To prescribe a **full finite** local lift $v\tau+xh$ at $p$ and only a singular character at $\ell$, the correct obstruction marking is $U$ rather than $S_m$: start with zero at $p$ and Kummer everywhere else before relaxing $p,\ell$. Thus the normalized $\ell$-row on $U$ must be the negative of pairing with $v\tau+xh$ up to its allowed old-normalizing unit. The units $v\in1+nR$ account for all possible primitive singular choices at $p$. Absorb the allowed rescaling at $\ell$ into $v$ and $x$. In (4) pairing with $\tau$ has image $p^bR$ and detects the first summand; pairing with $h$ has image $p^{k-b}R$ of order $p^b$, detects the second, and vanishes on $S_m$. Hence for $x=0$ there are $p^{a-b}$ distinct normalized functionals on $U$. The total number of extensions of the old row to $U$ is $|\Sha[m]|p^b$. This yields (2): a global lift with $x=0$ has zero theta obstruction at $p$, zero away from $p,\ell$ by the Kummer conditions, and therefore zero at $\ell$ by reciprocity. Conversely an index-$m$ curve has a finite lift of degree $m$ with zero theta obstruction everywhere, forcing $x=0$. With $x$ free all the additional $p^b$ values occur. This also recovers (1).

For a normalized row on $U$ satisfying the period condition, its coefficient $x$ is determined modulo $p^b$ after setting the relative coefficient of its $\ell$-character to one. These residues are uniform by the preceding independent summands. Other choices of representatives of the primitive $\ell$-character rescale $x$ by a unit. At the place $p$ the degree-$m$ divisor-class obstruction of the resulting curve is $vx/m$ up to a fixed unit, with the opposite invariant at $\ell$. All rational degree-zero divisor obstructions on that curve form the subgroup of order $n$: the two fixed points give a primitive element there, and they generate $E(\mathbf Q)$ at $p$. Consequently the order of the degree-$m$ obstruction modulo this subgroup equals the index divided by $m$. This follows directly by adding integral multiples of an invariant degree-$m$ class and arbitrary rational degree-zero classes in the Picard–Brauer sequence. When $x=0\bmod p^b$ a zero representative is attainable by finite duality. Otherwise its valuation is fixed below $b\le a$, so its order modulo $p^aR$ is $p^{a-v_p(x)}$ for every allowed lift. This proves (3). In the index-$m$ case the same sequence proves the relative Brauer assertion (1) of R2540, and Riemann–Roch yields the single closed point of degree $m$.

## The limit over the genuine local periods

For a fixed $p$, $b_{p^k}$ eventually equals the valuation of the image of the compact Selmer group at $p$. Indeed compare all images modulo $p^{a+1}$, where the possible indices are distinguished. The descending images from higher Selmer levels stabilize to the image of the inverse limit by finiteness, and every $b_{p^k}\le a$. Write $\delta_p=\operatorname{corank}\Sha[p^\infty]$. The finite reduced part has bounded exponent, so for sufficiently large $e$ one has
$$
       \frac{B_{e+1}}{B_e}=\frac{A_{e+1}}{A_e}=p^{-\delta_p}.
$$
In particular the candidate fraction for actual two-place sharp-period, sharp-index curves remains bounded below through all $e$ precisely when the whole usual primary is finite. Positive $\delta_p$ is at least two for these curves, and in that case (2) gives $B_e\le p^{-2e}$ at every depth. No lower bound uniform through depth for infinitely many distinct study primes has been proved.