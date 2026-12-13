# Continuity beyond the largest individual Burgess cutoff and a strict simultaneous prime bound

Let $G$ be the Galois group of a multiquadratic extension of $\mathbf Q$ of fixed rank $m\ge3$, and fix any nonidentity $g\in G$. Use primitive quadratic characters, write $d_\chi$ for their conductors and put
$$
        H=\prod_{\chi(g)=-1}d_\chi,\qquad
        R_\chi=\frac{L(1,\chi)}{L(1+1/\log H,\chi)}
                        \quad(\chi\ne1).
$$

**Theorem (proved).** For any $\epsilon>0$ there exists $\delta=\delta(m,\epsilon)>0$ such that if $H$ is sufficiently large and
$$
              R_\chi\ge\epsilon\qquad(1\ne\chi,\ \chi(g)=1),        \tag{1}
$$
then
$$
     \sum_{\substack{H^\delta<q<H^{1/4-\delta}\\
               q\ {\rm unramified},\ \operatorname{Frob}_q=g}}
                             \frac1q\ge\delta .                    \tag{2}
$$
No lower bound is needed for the normalized values at the characters negative on $g$. The exponent before the strict saving is the product of the individual Burgess cutoffs. The key point is that the limiting convolutions already have continuous densities beyond the **largest** individual cutoff, even though individual factors may be distributions.

At an odd prime ramified in the compositum the inertia image has order two. If its generator is $g$, only the negative list pays, and otherwise both lists pay $2^{m-2}$ times. At two the loss is bounded in terms of $m$. Consequently
$$
   \prod_{\chi(g)=1}d_\chi\ll_m H,\qquad
   d_\chi\ll_m H^{1/2^{m-2}}\quad(\chi\ne1).                       \tag{3}
$$

## 1. Individual distributions

Assume (2) fails along a sequence with $H\to\infty$ and $\delta$ decreasing to zero. Put $Y=\log H$ and identify the abstract groups and distinguished elements along a subsequence. Extract simultaneous limits $b_\chi=\lim(\log d_\chi)/(4Y)$ and
$$
              F_\chi(s)=\lim\frac{L(1+s/Y,\chi)}{L(1+1/Y,\chi)}
$$
as in [the negative-coset theorem, §1](R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md). Thus $F_1(s)=1/s$, the others are entire and by (1) those in the positive list have $F_\chi(0)\ge\epsilon$ for $\chi\ne1$. The signed prime measures with coefficients $\chi(q)\log q/(qY)$ at $(\log q)/Y$ have simultaneous limits $\sigma_\chi(t)\,dt$, $|\sigma_\chi|\le1$, and
$$
                   -F_\chi'(s)/F_\chi(s)
                      =\int_0^\infty e^{-st}\sigma_\chi(t)\,dt       \tag{4}
$$
for $\Re s>0$. Indeed the same Euler product calculation is locally uniform there. We can delete all ramified primes in the compositum in these measure limits by (3).

Write $f_\chi$ for the inverse Fourier transform of $F_\chi(1+ix)$ using $e^{itx}$ in inversion. Thus $f_1=e^{-t}1_{t\ge0}dt$ and $f_\chi$ is supported on $[0,b_\chi]$ for $\chi\ne1$. This is precisely the Burgess partial summation in [the negligible-mass lemma, §1](R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md), which there proves support before imposing a prime gap. For $b_\chi=0$ it follows also by periodicity. Fourier inversion for compact smooth tests uses the uniform polynomial bound on the normalized ratios.

Let $A(s),B(s)$ be the products of $F_\chi$ in the lists positive and negative on $g$, respectively. The sum of the $\sigma_\chi$ in the first list is nonnegative by orthogonality, so $|A(1+ix)|\le1$ by (4) and normalization. The difference between the two sums is $2^m$ times the prime density for $g$ in the logarithmic measure. Thus
$$
       \Delta(dt)=\frac{e^{-t}}t
               \sum_\chi \chi(g)\sigma_\chi(t)\,dt
$$
is a nonnegative finite measure supported in $[1/4,\infty)$ by the counterexample hypothesis. Integrating (4) from $1$ to $1+ix$ gives
$$
           B(1+ix)=A(1+ix)
                    \exp\left(-\int(e^{-ixt}-1)\,d\Delta(t)\right).
$$
In particular $B$ is bounded on the same line. Writing $\mu_A,\mu_B$ for the inverse transforms of these two products, we have
$$
              \mu_B=\exp(\|\Delta\|)\mu_A
                                  \quad\text{on }(-\infty,1/4).    \tag{5}
$$
Indeed all positive-order terms of the convolution exponential of $-\Delta$ start at $1/4$. These operations are valid for distributions supported on the nonnegative half-line, or by convolving the positive measure of $A$ with the signed finite convolution exponential. The positivity follows by truncating its nonnegative logarithmic density away from zero in the exponential formula and passing to the limit.

## 2. The continuity argument

Write $G_i(x)=F_{\chi_i}(1+ix)$ for a list member. It never vanishes on the real line. Two simultaneous estimates are essential:
$$
      \left|\frac{G_i(x-y)}{G_i(x)}\right|\ll(2+|y|)^C,\qquad
                   G_i'/G_i\in L^2(\mathbf R)\cap L^\infty(\mathbf R).
                                                                    \tag{6}
$$
The first follows by integrating (4), bounding the real logarithm by $\int_0^\infty \min(2,|y|t)e^{-t}dt/t$. For the second use (4) and Plancherel on $e^{-t}\sigma_{\chi_i}(t)1_{t\ge0}$.

For every smooth compactly supported $\phi$ we get
$$
                 \widehat{\phi f_{\chi_i}}/G_i\in L^\infty .
$$
Indeed use the convolution by the rapidly decreasing $\widehat\phi$ and the first bound of (6). If $\phi$ vanishes near zero this quotient belongs also to $L^2$. Write $\phi=t\phi_0$ and use the convolution of $\widehat{\phi_0}$ with $iG_i'$. After division by $G_i(x)$ the absolute value is bounded by a constant times
$$
       \int |\widehat{\phi_0}(y)|(2+|y|)^C
                        |G_i'(x-y)/G_i(x-y)|\,dy ,
$$
which is in $L^2$ by (6).

We claim that both $\mu_A$ and $\mu_B$ have continuous densities on
$$
                        t>b_*=\max_{\chi\ne1} b_\chi .
$$
Work on any compact subinterval there. Truncate the principal factor smoothly well above its right endpoint, which does not change the convolution on this subinterval. Partition every factor smoothly into a piece supported very near zero and one away from zero. If the principal factor occurs away from zero its localized density is smooth and compactly supported, so the corresponding convolution is smooth. Otherwise at least two factors must occur away from zero in any contributing term. Indeed one nonprincipal factor contributes at most $b_*$ to the support endpoint, and the sum of the near-zero cutoffs can be made smaller than the margin. The Fourier transform of each such term equals the bounded original product times the product of the localized quotients just estimated. Two are in $L^2$, all are bounded, so this is integrable. Fourier inversion proves continuity.

## 3. The endpoint

By (3) we have $b_*\le1/8$. The total endpoint in each list excluding the principal factor is at most $1/4$. Hence $\mu_B$ vanishes beyond $1/4$, whereas $\mu_A$ has density there
$$
                  e^{-t}\prod_{\substack{1\ne\chi\\\chi(g)=1}}
                                                           F_\chi(0).
$$
This follows by convolving the principal exponential density with the compact factors and evaluating their exponential moments. This density is strictly positive at the right limit by (1). But the two continuous densities must be proportional approaching $1/4$ from the left by (5), which is impossible. This proves (2).

The restriction in (1) has significance for **positive mass**. If any one of these normalized values tends to zero, the negative-coset theorem applied at $X=H$ shows that the $g$-mass tends to zero on every fixed positive exponent interval. That argument does not give a power saving in the count.
