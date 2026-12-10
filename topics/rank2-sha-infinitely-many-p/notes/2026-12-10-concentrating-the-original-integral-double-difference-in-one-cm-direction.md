# Concentrating the original integral double difference in one CM direction

Let $C=s_{225}$, $H_n=108h_n(C)$, and use $\Lambda_n,B_n,b_n$ from [the fixed-divisor formulas](2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md). Write $\delta^2=-3$ and $K=\mathbf Q(\delta)$. We prove that the expansion for the exact denominators $b_n$ can put all the growth of order two into one fixed direction. We also give a lower bound for the critical Gaussian mean of that component, using the period lattice of the given section.

Choose $\gamma<1/4$ and the bound $C_0n^\gamma$ as in [the exact short-direction theorem](2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md). Enlarge $C_0$ to include the fixed direction
$$
           \alpha_0=1+2\delta,\qquad N\alpha_0=13,\qquad
           u=\alpha_0/\bar\alpha_0 .
$$
Put $l_n=1+\lceil\log_2(n+1)\rceil$. For $6\mid n$, $n>0$, there is a simultaneous expansion
$$
 108C=\sum_\alpha\Delta_\alpha^2G_\alpha,\qquad
 \Delta_\alpha H(z)=H(\alpha z)-H(\bar\alpha z),\qquad
 G_\alpha=\sum_n g_{\alpha,n}z^n/n!,                               \tag{1}
$$
in which the least denominator outside the fixed exceptional set $S$ of all $g_{\alpha,n}/(\Lambda_n(N\alpha)^{2l_n})$ is exactly $b_n$. The sum of the absolute Taylor majorants of all three pullbacks at $\alpha\ne\alpha_0$ is an entire function of order at most $(1-2\gamma)^{-1}<2$. For the fixed base component put $Z(z)=G_{\alpha_0}(13z)$ and $U_uf(z)=f(uz)$. Thus
$$
       108C=(U_u+U_u^{-1}-2)Z+E,\qquad
                        \operatorname{ord}(E)<2 .                    \tag{2}
$$
The function $Z$ has the same order two and Gaussian type as $C$. We describe its critical mean after the arithmetic construction.

## An exponential bound for the inert multiplier

If $p$ is inert and $p+1\mid n$, put $j=n/(p+1)$ and let $s_p(k)$ denote the sum of the base-$p$ digits of the integer $k$ in this paragraph. The factorial identity in the fixed-divisor formulas and Legendre's formula give
$$
 v_p\Lambda_n
  =v_p(n!)-j-v_p(j!)
  =\frac{n}{p^2-1}+\frac{s_p(j)-s_p(n)}{p-1}.
$$
At every other prime $v_p\Lambda_n=0$. The sum of $\log p/(p^2-1)$ is finite. The digit error multiplied by $\log p$ is $O(\log(n+2))$ for each $p+1\mid n$. The number of such primes is bounded by the divisor count of $n$, which is at most $2\sqrt n$. Consequently
$$
                            \log\Lambda_n=O(n).                       \tag{3}
$$
This bound is unconditional.

## Solving the residue problem for the actual target

Use the allowed $\alpha\in{\cal O}_K$ with $0<|\alpha|\le C_0n^\gamma$. Put
$$
 d_\alpha=(N\alpha)^{l_n}(\alpha^n-\bar\alpha^n)/\delta,\quad
 g=\gcd_\alpha d_\alpha^2,\quad A_\alpha=d_\alpha^2/g,\quad
 N_n=\frac{b_nH_n}{\Lambda_n g}.
$$
The positive integer $g$ agrees with $B_n^2$ away from $S$. Thus $M_n=\operatorname{den}N_n$ is supported in $S$. The base $A_0=A_{\alpha_0}$ is positive since the prime divisors of $\alpha_0$ and its conjugate are distinct. The other $A_\alpha$ generate the residue group modulo $A_0$. Choose integers $z_\alpha$ satisfying
$$
       \sum_\alpha z_\alpha A_\alpha=M_nN_n,\qquad
       \sum_{\alpha\ne\alpha_0}|z_\alpha|\le A_0.                    \tag{4}
$$
Indeed reach the prescribed residue on the cyclic group using a path with no repeated vertices and steps $\pm A_\alpha$ for $\alpha\ne\alpha_0$. Then $z_{\alpha_0}$ supplies the remaining multiple of $A_0$. The residue group of order one permits the empty path. If $H_n=0$, use the zero vector.

Set
$$
          g_{\alpha,n}=
          \frac{\Lambda_n(N\alpha)^{2l_n}z_\alpha}
                       {\delta^2\,b_nM_n}.
$$
Taking the degree-$n$ coefficient of the double differences in (1) now gives $H_n$ in Hurwitz coordinates, by (4). Away from $S$ the joint denominator of the normalized $g_{\alpha,n}$ divides $b_n$. At a prime dividing $b_n$, the valuation of $N_n$ is zero by the definition of $b_n$ and the comparison $g=B_n^2$ up to an $S$-unit. Hence the integers $z_\alpha$ cannot all be divisible by this prime. This proves the exact denominator assertion.

The absolute sum in (4) is $\exp(O(n))$ because the base direction is fixed. In the other directions (3), $M_n b_n\ge1$, $|\alpha|\le C_0n^\gamma$ and $(N\alpha)^{2l_n}\le\exp(O((\log(n+2))^2))$ give
$$
 \sum_{\alpha\ne\alpha_0}\frac{|g_{\alpha,n}|}{n!}
                 \max(1,|\alpha|^{2n})
        \le \exp\big(-(1-2\gamma)n\log n+O(n)\big).                 \tag{5}
$$
The entire majorant and $E$ have the claimed order. Keeping the arbitrary target on the right of (4) is important: the bound for its nonbase coefficients holds even when $|H_n|$ is large.

The fixed base has rotation multiplier $u^n+u^{-n}-2$, of absolute value $|1-u^n|^2$. Since $u$ is an algebraic number on the unit circle and has infinite order, the lower bound for linear forms in logarithms of [Baker and Wüstholz](https://doi.org/10.1515/crll.1993.442.19) gives $|1-u^n|\gg(n+1)^{-c}$ for a constant depending only on $u$. Apply it to $n\log u-2k\log(-1)$ with $k$ nearest to $n\arg(u)/(2\pi)$ and the indicated fixed logarithms. Coefficientwise inversion on the positive indices therefore costs at most a polynomial in $n$. Such a multiplier preserves an upper bound on the type at order two by the coefficient formula for type. Equation (2) and (5) give the upper bound $\operatorname{type}_2 Z\le\operatorname{type}_2 C$. The same equation with its bounded rotation multiplier gives the reverse inequality. The constant terms in (1) vanish.

## A lower bound at the critical Gaussian type

Let $\Lambda$ be the complex period lattice of $E_1$ for the fixed differential, with area $A$. The symmetric section $C(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)$ has degree $d=90$. In the equianharmonic reduced coordinate its quasi-period is
$$
 C(z+v)=\exp\big(2\tau\bar v z+\tau|v|^2\big)C(z)\quad(v\in\Lambda),
 \qquad                         \tau=\frac{\pi d}{2A}.
$$
Indeed $\eta(v)=\pi\bar v/A$ and the sigma sign is killed by the even degree. In particular $|C(z)|e^{-\tau|z|^2}$ is bounded and periodic with strictly positive mean square. Its values at the lattice translates of a nonzero value also show that the type of $C$ equals $\tau$.

For any entire $f$ define
$$
       \|f\|_R^2=\frac{1}{\pi R^2}
             \int_{|z|\le R}|f(z)|^2e^{-2\tau|z|^2}\,dA(z).
$$
For the $Z$ in (2) we have the unconditional bound
$$
                          \|Z\|_R\gg(\log R)^{3/2}
                        \qquad (R\ \text{sufficiently large}).        \tag{6}
$$
It also holds for every entire $Z$ satisfying (2) with an error of order less than two, or of order two and type strictly below $\tau$.

Write $v_0=\lim_{R\to\infty}\|C\|_R^2>0$. For $k\ge1$ the infinite-plane mean of $\overline C\,U_u^kC$ with Gaussian factor $e^{-2\tau|z|^2}$ has absolute value at most $13^{-k/2}v_0$. To prove this let $\Lambda'=u^{-k}\Lambda$ and use the magnetic translations
$$
                 T_vf(z)=e^{-2\tau\bar v z-\tau|v|^2}f(z+v).
$$
They preserve the mean inner product. The vector $C$ is fixed by $T_v$ for $v\in\Lambda$, and $U_u^kC$ is fixed for $v\in\Lambda'$. The translates $T_vU_u^kC$ for $v\in\Lambda/(\Lambda\cap\Lambda')$ have distinct characters under $\Lambda'$. Indeed the magnetic commutator is $\exp(\pm 2\pi i\,d\,\mathrm{Im}(\bar v w)/A)$ for $w\in\Lambda'$. Its annihilator is $d^{-1}\Lambda'$; since $13\nmid d$ and $[\Lambda:\Lambda\cap\Lambda']=13^k$, its intersection with $\Lambda$ is precisely $\Lambda\cap\Lambda'$. The index follows directly from the coprime prime ideals $(\alpha_0),(\bar\alpha_0)$ and $\Lambda=\Omega\mathcal O_K$. These $13^k$ translates are therefore mutually orthogonal and have squared norm $v_0$. Their pairings with $C$ all have equal absolute value. Bessel's inequality gives the asserted bound. The mean argument can also use any translation-invariant subsequential limit of disk averages on bounded products of normalized translates. For $C$ paired with $U_u^kC$ the product itself is periodic on the intersection lattice and has an ordinary disk mean.

The lattice $\Lambda\cap\Lambda'$ is $\bar\alpha_0^k\Lambda$ and has a fundamental parallelogram of diameter $O(13^{k/2})$. The Gaussian-normalized cross product is bounded independently of $k$. Tiling the disk and estimating the boundary parallelograms thus bounds the error of its disk mean by $O(13^{k/2}/R)$ when $13^{k/2}\le R$. Rotational invariance of the disk gives the same estimate for the pair $U_u^j C,U_u^{j+k}C$. For $m=\lfloor c_0\log R\rfloor$ with a sufficiently small fixed $c_0>0$, the Gram matrix on $0\le j\le2m$ has a uniform strictly positive lower bound. Indeed its infinite-plane diagonal is $v_0$ and the sum of the off-diagonal bounds in a row is at most $2v_0/(\sqrt{13}-1)<v_0$. The disk error in row norm is $O(m13^m/R)=o(1)$.

Take the tent weights, the coefficients of $P_m(t)=(1+t+\cdots+t^{m-1})^2$. Their squared sum is $\gg m^3$, while the sum of absolute coefficients of $P_m(t)(t+t^{-1}-2)=t^{-1}(1-t^m)^2$ is four. Hence $\|P_m(U_u)C\|_R\gg m^{3/2}$ by the Gram bound. The global Gaussian integral for $|E|^2$ is finite, giving $\|P_m(U_u)E\|_R=O(m^2/R)$. Applying $P_m(U_u)$ to (2) and using the isometry of each rotation on the disk proves (6).

Thus the exact arithmetic expansion has one component of the original Gaussian type, with all its other components strictly below this order. Its critical mean grows at least as in (6). An independent bounded-mean estimate for a primitive solving (2) would contradict (6); no such estimate follows from the denominator statement in (1).
