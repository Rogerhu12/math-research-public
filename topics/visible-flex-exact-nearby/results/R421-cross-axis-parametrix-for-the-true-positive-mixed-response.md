# R421. A cross-axis parametrix for the true positive mixed-curvature response

For the actual positive disk of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md), the explicit inverse multiplier (3) approximates the circular row of a genuine Jacobi variation with an error gaining $2/3$ of an angular derivative in the input norms of (4). It is valid on smooth receiving arcs even where the background physical shear vanishes. The global parameter direction supplies the regular interior solution by [R418](R418-differentiating-the-complete-positive-root-primitive-chart.md). The result also controls transmission from another row sharing the same complete background shear, without identifying its circular curvature with that of this disk.

## The lower-order Codazzi cancellation

Use $y$ increasing inwards and $x=\theta$ on the rim, set $b=a_y/a$, $v=B/C$, and let $c=\delta C,\ W=\delta B-vc$ be the actual material variations. Assume the same common-box global and local smoothness hypotheses as in [R420](R420-positive-airy-calderon-symbol-on-the-genuine-physical-jacobi-space.md). All estimates below may use compactly nested subarcs of this receiving region. The principal part of R420(3) is unchanged. In its second physical equation the complete zero-order coefficient multiplying $c$ is actually proportional to $K$. Indeed
$$
 v_y=v v_\theta/a-K C_\theta/(a C^3)-bv(1+v^2+K/C^2)
$$
by subtracting $v C_y$ from $B_y$ and dividing by $C$. Substituting $\delta A=2vW+(v^2-K/C^2)c$ in the two linearized Codazzi equations gives
$$
 (\partial_y-v a^{-1}\partial_\theta)W
 =-\frac K{aC^2}c_\theta+
 K\left({3C_\theta\over a C^3}+{2bv\over C^2}\right)c
 +\left({2v_\theta\over a}-2b(1+v^2)\right)W.                    \tag{1}
$$
For example the circular zeroth-order coefficient before replacing $v_y$ is $(v v_\theta+2K C_\theta/C^3)/a-bv(1+v^2-K/C^2)-v_y$. The cancellation follows even if $v=0$.

After the base flow and angular normalization of R420, the second equation for $w$ is $w_y=-yG c_\xi+y l_c c+l_w w$ with smooth coefficients. The rescaling $w=g(x)W$ is independent of $y$ on a base flow line. In the radial/angular cutoff calculation of R420(8)–(10), the source called $H$ is now a sum of an undifferentiated smooth multiple of $w$, $y$ times smooth multiples of $c$ (also when a derivative hits the angular cutoff), and terms supported in a strictly positive compact band. The interior terms have every fixed order controlled by $\operatorname{osc}\phi$. With the norm $M_s$ of R420, the $w$ terms have $L_y^2 H^{s+2/3}_\xi$ norm $O(M_s)$ by its energy (6), so the Airy integral gains another $1/3$ to order $s+1$. For the $y c$ terms the $c$ factor is $O(M_s)$ in $L_y^2 H^{s+1/3}_\xi$ and $\|y a_n(y)\|_2\le C |n|^{-1}$ in its notation. All other Wronskian terms there already reach $s+1$ or better. The physical coordinate pullback error gains $4/3$. Therefore, with $\chi,\chi_1,\chi_2$ as in R420, $D=-i\partial_\theta$, $M=i\operatorname{sgn}(D)|D|^{-1/3}$ and $d=d_Aa_*^{1/3}\kappa^{1/3} C_0^{-2/3}$,
$$
 \|\chi(W_0-d M(\chi_1 c_0))\|_{H^{s+1}}
 \le C_s\big(\|\chi_2 c_0\|_{H^s}+\operatorname{osc}\phi\big).   \tag{2}
$$
Here $a_*=a(0)$, $\kappa=K_y(0)>0$, $C_0=C[Q]>0$, $d_A=-\operatorname{Ai}'(0)/\operatorname{Ai}(0)>0$, and $\phi=\delta Q$. Bounds for the finite low frequencies are the same weak bounds as in R420. This improves the remainder exponent for the actual physical Cauchy relation before solving for the mixed response.

## The nonisotropic mixed datum

There is an explicit angular inverse symbol for the genuine map with prescribed mixed datum $b_1=\delta B=\phi'/a_*^2$. On a smooth arc in physical angle, use the root value $v=v_0$ and the positive $d$ from (2). Set for large $|n|$
$$
 p(x,n)=v(x)+i d(x)\operatorname{sgn}(n)|n|^{-1/3},\qquad
 q(x,n)=1/p(x,n).
                                                                    \tag{3}
$$
Use a smooth high-frequency cutoff in $q$ and extend the coefficients smoothly (positively for $d$) if needed. Let $\operatorname{Op}(q)f(x)=\sum_n e^{inx}q(x,n)\widehat f(n)$ in the physical angular circle convention. Suppose on a slightly larger arc the mixed datum has a decomposition $b_1=v f+g$. Then for smooth nested cutoffs $\chi,\chi_1,\chi_2$ compactly supported in the receiving arc, each later cutoff equal to one on a neighborhood of the support of its predecessor,
$$
 \begin{split}
 M_s'&=\|\chi_2 f\|_{H^s}+\|\chi_2 g\|_{H^{s+1/3}}
                             +\operatorname{osc}\phi,\\
 \|\chi c_0\|_{H^s}+\|\chi v(c_0-f)\|_{H^{s+1/3}}&\le C_s M_s',\\
 \|\chi[c_0-\operatorname{Op}(q)(\chi_1 b_1)]\|_{H^{s+2/3}}
                                                        &\le C_s M_s'.
                                                                    \tag{4}
 \end{split}
$$
We state (4) for smooth local data and every $s\ge0$. It applies with $f=0$ to an arbitrary prescribed smooth mixed variation. In particular, for $b_1$ in $H^{s+1/3}$ alone the explicit inverse can lose $1/3$ of a derivative and its approximation error gains $1/3$ of a derivative. In the combined $(f,g)$ norms the error gains $2/3$ over the order of $f$. All these graphs concern disks supplied by the complete mixed chart.

For the first inequality on the rows, apply the two half-axis tests of R420 to $\psi(c_0-f)$. Subtracting $\operatorname{Op}(p)(\psi f)$ from R420(12) gives prescribed right side $\psi g-dM(\psi f)$ and the same error controlled by the wider $H^{s-1/3}$ norm of $c_0$ and $\operatorname{osc}\phi$. The first two terms are controlled in $H^{s+1/3}$ by the displayed norms of $f,g$. Commutators between the cutoffs and $M$ cost order $-4/3$ by the kernel proof of R420. Low modes of $\psi f$ cost its localized $H^s$ norm. The half-axis estimate gives the bound on $\psi c_0$ up to the wider norm of order $s-1/3$. Iterate on nested arcs starting at $-2$, using only lower norms of the same $f,g$, and then reconstruct $v(c_0-f)$ from the equation as in R420(11). This proves the first bound in (4). The global version has no cutoffs in this argument.

For completeness the operator calculus needed for (3) can be seen directly. Extend the symbols smoothly to a real frequency variable away from zero. At large $n$ the lower bound $|p|\ge d_{\min}|n|^{-1/3}$ gives
$$
 |\partial_x^i\partial_n^j q|\le C_{ij}\langle n\rangle^{1/3+i/3-j}.
                                                                    \tag{5}
$$
Indeed in differentiating $p^{-1}$ a pure $x$ derivative of $p$ is bounded, and a derivative of positive frequency order $j'$ on $p$ gives $O(|n|^{-1/3-j'})$ even after angular derivatives. Each such differentiated $p$ is accompanied by another factor $p^{-1}$, proving (5) by the product rule. Smooth low-mode changes give finite-rank smoothing errors. Symbols satisfying (5) with $1/3$ replaced by a general leading order $m$ on the right (retaining the $i/3$ derivative cost) define bounded operators $H^r\to H^{r-m}$ for every real $r$. On an input block of frequency $N$ summation by parts in $n$ bounds its kernel by $C_L N^{1+m}(1+N\,\operatorname{dist}(x,y))^{-L}$; the two Schur integrals give norm $C N^m$. Output frequencies comparable to $N$ can be summed in square mean over dyadic blocks. For noncomparable input/output magnitudes $N,M$ the symbol's $x$-Fourier coefficient at the frequency difference is bounded by $C_L N^{m+L/3}(1+\max(N,M))^{-L}$. Choosing $L$ arbitrarily large makes all those separated blocks rapidly summable even after the number of modes and the two Sobolev weights are paid. This proves the boundedness assertion. The same kernel bounds on individual dyadic shells show smoothness to any fixed order between separated supports, using extra $n$ differences for derivatives.

The product $\operatorname{Op}(q)\operatorname{Op}(p)-I$ has order at most $-2/3$. Indeed its high-frequency symbol after removing $qp=1$ is exactly
$$
 \sum_k e^{ikx}\,[q(x,n+k)-q(x,n)]\,\widehat p(k,n)
$$
with the physical dual frequency lattice understood. The angular Fourier coefficients of $p$ decay to arbitrary order in $k$, uniformly in $n$, also after fixed angular differentiations. For $|k|\le |n|/2$ use the mean-value formula and one frequency derivative of $q$ to bound each difference by $C|k|\langle n\rangle^{-2/3}$. After $i$ angular and $j$ frequency derivatives the bound on the sum is $C_{ij}\langle n\rangle^{-2/3+i/3-j}$ by (5), with polynomial factors of $k$ absorbed by the smooth coefficients. When $|k|>|n|/2$, arbitrary angular decay of $\widehat p(k,n)$ pays every fixed order, including the possible small frequency $n+k$. These are precisely the preceding operator bounds with $m=-2/3$.

Apply this identity with the larger cutoffs to $\operatorname{Op}(p)c_0=b_1-e$ from R420(12), using (2) at order $s$ and the first bound of (4). The error $e$ localized on the needed arc has $H^{s+1}$ norm at most $C_s M_s'$. Applying $\operatorname{Op}(q)$ leaves it in $H^{s+2/3}$. The composition defect gains $2/3$ from the $H^s$ bound on the spatially localized $c_0$. In detail first take $\tilde\chi c_0$ with $\tilde\chi=1$ on a neighborhood of $\operatorname{supp}\chi_1$ and with a further neighborhood inside $\{\chi_2=1\}$. On $\operatorname{supp}\chi_1$ the discrepancy $b_1-\operatorname{Op}(p)(\tilde\chi c_0)$ has precisely the stated bound, using separated kernels as at R420(12). After applying $\chi\operatorname{Op}(q)$, the omitted $(1-\chi_1)\operatorname{Op}(p)(\tilde\chi c_0)$ has separated supports and is bounded by its global negative norm, itself controlled by R420(5) and the root weak bound. This proves the last line of (4).

If a second physical state has the same background mixed row $B_*=B_+=B_-$ on the arc and $C_->0$, write $v_\pm=B_*/C_\pm$. For its perturbation $\delta B_-=v_-\delta C_-+W_-$, prescribing this $\delta B_-$ on the positive side gives exactly the decomposition in (4) with
$$
       f=(C_+/C_-)\,\delta C_-,\qquad g=W_- .
$$
It holds at zeros of $B_*$ as well. On smooth arcs with both circular backgrounds positive this yields a no-loss bound for the positive circular response in $H^s$ from the pair $(\delta C_-,W_-)$ in $H^s\times H^{s+1/3}$ and the full low primitive norm. It requires neither equality of the two background circular rows nor an inverse for the negative evolution. Verifying the negative propagation and the geometric constraints remains necessary to use this estimate for the complete seam.
