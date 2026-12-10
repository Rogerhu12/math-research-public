# R57.404. Signed supersingular weight functions on every sector: cancellation without a half-integral weight trace formula

Let $Y_a(j)$ be the four signed integer roots in R399 and R401. At any sufficiently large inert $p$ put $N=p+1$ and
$$
 k=2j=Nn+e,\quad 0\le e\le N-2,\quad 2\mid e,\quad
 \epsilon=\lfloor 2e/N\rfloor .
$$
Write $\kappa,s_0$ in the common integral deformation frame of R400. There is one explicit factor independent of $a$
$$
 M_p(k)=\frac{k!}{\kappa^k p^n s_0^n}
                       \binom{k-1/2}{n}
$$
and there are series $Q_{e,a}$ such that
$$
 \begin{split}
 Y_a(j)&=a^{k+1}2^j M_p(k) Q_{e,a}(n),\\
 v_p M_p(k)&=v_p\left(\frac{(2k)!}{(2k-2n-\epsilon)!}\right),\\
 v_p([W^l]Q_{e,a})&\ge\delta l,\qquad \delta=1-\frac8{p-1}.
 \end{split}                                                         \tag{1}
$$
The series converge on the closed disk $|W|_p\le p^\delta$. This time the **integer roots with their fixed signs**, not just their squares, have the divided differences of an analytic family. There is no change of sign at a carry. The step in $j$ is $N/2$, so two sectors cover each progression of R397.

In the two sectors $e=0,N/2$ both $Q_{e,b}$ for $b=1,3$ are units on the unit disk and
$$
 \operatorname{ord}_{W=0} Q_{0,d}=m_{d,p},\qquad
 \operatorname{ord}_{W=-1/2} Q_{N/2,d}=m_{d,p}.                         \tag{2}
$$
Thus the very same missing ground derivative controls a point **inside each** of the two families of signed roots. We prove (1) by using an integer bound from the full-weight isogeny trace to rule out every half-weight pole, including those away from the two ground sectors.


## 1. The square root of the period and the actual coefficients

Use the Legendre period ratio $z$ of R400, so $z=\sqrt{2\Phi}\,w$ and $\sqrt A=\vartheta_3(ix)/(C\sqrt{1+w})$ in the real-argument convention of R401, i.e. the numerator is the upper-half-plane theta at $ix$. Write $H_a$ for the weight-zero section
$a\sqrt{\nu_a}\, f_a/\vartheta_3$
in R402. It has an integral germ in the Legendre coordinate for every sufficiently large $p$: it is a function on a fixed fine tame level with algebraic coefficients, regular at the marked CM center because $\vartheta_3\ne0$. Indeed the numerator and denominator can both be multiplied by $\vartheta_3$ as in R402 §1, and the level map is étale at this marked point over a fixed localization. Equivalently, the expansion follows by solving the étale equations with unit Jacobian after excluding finitely many primes.

Use the frame of R400 §2, $S=-u^N/p,\ G=D/E,\ KA=D,\ z=\kappa u/G$, and write
$$
 \frac{H_a}{\sqrt K}=\sum_{e'=0}^{N-1} u^{e'} Y^*_{e',a}(S),\qquad
        v_p([S^l]Y^*_{e',a})\ge l.
$$
The square roots at the center are taken compatibly with $A(0)=D(0)=1$, and 2 is invertible. By R401 (7) and the reference formulas,
$$
 [z^k]\sqrt A H_a=Y_a(j)/(k!a^{k+1}2^j).
$$
Using $x_*=S/G^N$ and the logarithmic Jacobian $dx_*/x_*=(L/D)dS/S$, where $L=D-NSD'+NSDE'/E$, gives
$$
 \kappa^k(-p)^n [z^k]\sqrt A H_a
    =[S^n]G^{Nn+e} D^{-1/2} L Y^*_{e,a}.                               \tag{3}
$$
Indeed the sector-generating function in $x_*$ is $G^e\sqrt D\,Y^*_{e,a}$. This accounts for the negative half in the binomial.


Put $D=(1-S/s_0)D_0,\ G=(1-S/s_0)G_0$. On dividing (3) by $(-1/s_0)^n\binom{k-1/2}n$ one gets $\sum_{l\ge0}f_l(n)$, a finite sum, where
$$
 P_l(W)=[S^l] G_0^{NW+e}D_0^{-1/2}L Y^*_{e,a},\qquad
 f_l(W)=(-s_0)^l P_l(W)
 \frac{\prod_{i=0}^{l-1}(W-i)}{\prod_{i=1}^l(pW+e-1/2+i)}.             \tag{4}
$$
Thus $Q_{e,a}(n)$ must equal this sum. Crucially, its values are already bounded by 1 at **all** nonnegative integers. In fact duplication gives
$$
 \frac{k!}{p^n}\binom{k-1/2}{n}
  =\frac{(2k)!}{(2k-2n-\epsilon)!}\cdot
    \frac{(pn+e)!}{n!\,p^n4^n(2pn+2e)^\epsilon}.                       \tag{5}
$$
Omit the last power if $\epsilon=0$. The second quotient is a unit: $0\le e<p$ and for $\epsilon=1$ also $e>0$. Since $\lfloor 2k/N\rfloor=2n+\epsilon$, R397 (2) and R399 show that the signed integer $Y_a(j)$ is divisible locally by the first quotient. This proves the boundedness and the exact valuation in (1); no half-weight interpolation theorem has been used.

## 2. Separating the poles

Use the Gauss valuation $v(W)=-\delta$, and put $\eta=1/(p-1)$. By R397 §3, the degree $i>0$ coefficients of $G_0-1,D_0-1$ have valuation at least $(1-\eta)\max(i,p-1)$. The fixed power $D_0^{-1/2}$ has integral binomial multipliers. The estimates there give $v_{\rm G} P_l\ge(1-2\eta)l$.


In (4) the possible poles of radius less than $p$ are precisely among $W=-m-1/2$, $m\ge0$; a denominator factor with this root occurs at
$$
                       i_m=pm+N/2-e.
$$
Only $1\le i_m\le l$ count. Indeed $2e-1+2i$ must be a positive odd multiple of $p$. The first admissible index is at least two, since $N/2$ and $e$ are even. Thereafter the spacing is $p$, so there are at most $l/2$ of them. The falling numerator costs $\delta l$ in Gauss valuation, and these denominators cost $8\eta$ each. Thus $v_{\rm G} f_l\ge2\eta l$ as a rational function. The residues $c_{l,m}$ at these poles have
$$
  v_p c_{l,m}\ge (1-2\eta)l-1-\eta(l-1);
$$
after removing $W+m+1/2$ the absolute denominator valuation is $1+v_p((i_m-1)!)+v_p((l-i_m)!)$, and the numerator factors are integral there. Set missing residues equal to zero. Subtract their simple fractions as in R394. The corrected terms have no poles inside the indicated closed disk, and each still has Gauss valuation at least $2\eta l$ for large $p$ (only $l\ge2$ need correction). Their sum $Q(W)$ thus converges in this Gauss norm.

## 3. Why the dense set of possible principal parts disappears

Write $C_m=\sum_l c_{l,m}$; by the residue bound it decays at least exponentially as $m\to\infty$. For each integer $n\ge0$, the finite sum (4) is exactly
$$
        Q(n)+\sum_{m\ge0}\frac{C_m}{n+m+1/2}.                           \tag{6}
$$
The interchange follows since $v_p(n+m+1/2)\le\log_p(2n+2m+1)$, against the linear residue estimate. The nonnegative-integer values of (6) are all integral by (5).


A formal identity theorem away from the negative half-integers would not by itself justify discarding the second sum. Fix $m_0$ and take
$n_t=(p^t-2m_0-1)/2\ge0$
for all sufficiently large $t$. Multiply (6) by $p^t$. Its left side and $p^tQ(n_t)$ tend to zero. The $m_0$-term is $2C_{m_0}$. For each other fixed $m$ the term tends to zero, since its denominator approaches $m-m_0\ne0$. Uniformly in $t$,
$$
 \left|\frac{p^t}{n_t+m+1/2}\right|_p
 \le p^{-t}(p^t+2m+2m_0)\le 1+2m+2m_0 .
$$
The first inequality uses the positive integer $2n_t+2m+1$. Exponential decay of $C_m$ permits passage through the sum. Therefore $C_{m_0}=0$. This works for every $m_0$, proving (1) with $Q_{e,a}=Q$.

## 4. The two central points and joint differences

In sector $e=0$ or $N/2$, $2k=N(2n+\epsilon)$. At nonnegative integers the reference root has exactly the extracted valuation by R394, so $Q_{e,b}$ is a unit on the closed unit disk by the coefficient bound and integrality of its constant. For the original targets (1) and R391 give
$$
 v_p Q_{e,d}(n)=v_p R_d\left(N(2n+\epsilon)/4\right)
                    =\tfrac12 v_p\mathcal Z_{d,p}(2n+\epsilon).
$$
This is an identity of absolute values of continuous functions at nonnegative integers, hence everywhere on $\mathbf Z_p$. Comparing near $2W+\epsilon=0$ with R396 and R398 proves (2). In particular under G1 failure the constant and linear terms at the corresponding center vanish in both sectors, not just in the squares.


For any $l$ distinct $n_i$ in one sector, every $l$-rowed minor with columns integral polynomials in the four **normalized signed** entries $Y_a(j)/(a^{k+1}2^j M_p(k))$ has valuation at least
$$
                 \delta\binom l2+\sum_{i<i'}v_p(n_i-n_{i'}).
$$
Indeed polynomial combinations preserve the coefficient estimate; for each set of distinct powers in the expansion the exponent sum is at least $\binom l2$, and the alternant contains the integer Vandermonde. All limits converge. This estimate uses signs fixed globally by R401 and the displayed common normalization. It does not suppose that one can simply remove $M_p(k)$ separately from every entry of a Hankel matrix by row operations. Such a height and divisibility comparison across different primes remains necessary on that route.
