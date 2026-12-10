# R57.433. Linear-size nonzero Hankel determinants with an exact archimedean exponent

Let $H_e$ be the four rational series of R432. For any **fixed** nonzero real vector $v=(v_e)$ put
$$
 h_n=[W^{4n}]\sum_{e\in G}v_e H_e(W),\qquad
             \Delta_{n,m}=\det(h_{n+i+j})_{0\le i,j<m}.
$$
There are $\kappa_0>0$ and a sign $\sigma_v$ such that for all large $n$ and $1\le m\le\kappa_0 n$ the matrix multiplied by $\sigma_v$ is positive definite. For fixed $0<\kappa<\kappa_0,\ m=\lfloor\kappa n\rfloor$,
$$
 \log|\Delta_{n,m}|=n^2\mathcal E(\kappa)+O_v(n\log n),              \tag{1}
$$
where, with $f(x)=x\log x,\ f(0)=0$,
$$
     \mathcal E(\kappa)=\int_0^\kappa
        (2f(t)+f(1+t)-f(1+\kappa+t))\,dt<0.
$$
In particular, for rational $v$ the actual reduced denominator is at least
$\exp(-n^2\mathcal E(\kappa)-O_v(n\log n))$.
This applies even to a difference of label averages with vanishing leading mean. It is important here to test genuine nonzero determinants, since an upper bound alone could apply to zero. We also show that no such combination of the $H_e$ is D-finite.

## 1. Separating all four analytic germs

Write $L_{e,t}$ for the center of R429 with $s=40t$, and $V$ for the R426 angular character with step 40. Set
$$
 R_0=\Omega^2/\pi,\qquad
 B_e(Z)=\frac{2}{\sqrt{30003}\,\Omega^2}
                \sum_{t\ge0}L_{e,t}(Z/R_0)^{80t},\qquad B=\sum_e v_e B_e.
$$
Then $\sum v_e H_e=B(\mathcal L(W))$. The outer functions are analytic in $|Z|<R_0$ by R426 §2, which gives polynomial growth.

For any fixed degree-one prime $J$ over a rational prime $l$ split completely in $M$, let $\xi=V(J)$. We have for smooth $w$ supported in $(1,2)$
$$
 \frac1X\sum_t w(t/X)L_{e,t}\xi^{-t}
 =2\int w\ \frac{\nu_{0,e}(J)}{\sqrt l}
          L_R^{(2)}(1,\eta_{M/R})+O(X^{-\delta}).                    \tag{2}
$$
Here $R=M^+$, and $\nu_{0,e}$ is the base unitary character in R426 with the chosen label. To see this, replace the phase in R426 by $V(IJ^c)$. Exact resonance means $IJ^c$ is invariant by the ideal identity there. Since $J\ne J^c$, this forces precisely $I=J\mathfrak b\mathcal O_M$ with $\mathfrak b$ integral and prime to two, and conversely all such ideals work. Their main term has the indicated factor and weight $W_t(l(N\mathfrak b)^2)$, so the same contour shift introduces just the fixed multiplier $l^{-z}$ in the Mellin integral. Off resonance, the spacing proof of R426 §3 applies to the ideals $IJ^c$, of norm $lNI$. They form a subset, their individual weights cost at most the fixed factor $\sqrt l$, and the enlarged dyadic shells still give a power saving. This proves (2).

The pairs $((73/l),(137/l))$ assume all four signs under this splitting restriction. Choose the two residues by reciprocity, impose $l\equiv1\bmod4$ and choose $l\bmod3$ to make $(-30003/l)=1$, then apply Dirichlet. Since $\nu_{0,e}(J)/\nu_{0,1}(J)=(e/l)$, character orthogonality gives some $J$ for which (2) has nonzero main term after summing against $v$. Thus $B$ is nonconstant and has radius exactly $R_0$.

In fact the circle is a natural boundary. In (2) replace $J$ by any fixed positive odd power $J^a$. Coprimality with its conjugate still holds, the genus signs are unchanged, and the same proof gives a nonzero twisted mean. The powers $\xi^a$ so obtained are dense on the unit circle by R426's ideal identity. For clarity, a power series $\sum d_t z^t$ with polynomially bounded coefficients, analytic across a point $\zeta$ of the unit circle, has $X^{-1}\sum w(t/X)d_t\zeta^t\to0$. Indeed the coefficients define a boundary distribution of finite order by Fourier series, agreeing with the analytic function on that arc by radial limits. Pair it with
$X^{-1}\sum w(t/X)e^{-it(\theta-\arg\zeta)}$.
This kernel has $L^1$-norm $O(X^{-1})$ and all fixed derivatives are rapidly decreasing away from the arc by summation by parts. Applying this to the series in $(Z/R_0)^{80}$ proves the claim by local inversion.

## 2. The actual logarithmic jump

By the series of R432,
$$
 \mathcal L'(W)={}_2F_1(1/2,1/2;1;W^4),\qquad
 I=\mathcal L(1)={}_3F_2(1/2,1/2,1/4;1,5/4;1)
          =\frac{\Gamma(1/4)^4}{16\pi^2}=\frac{R_0}{2}.
$$
The evaluation is [Dixon's sum, DLMF 16.4.4](https://dlmf.nist.gov/16.4.E4) with $a=b=1/2,\ c=1/4$, followed by the reflection formula and R389. Thus on $|W|\le1$ the argument of $B$ has modulus at most half the radius, by nonnegative coefficients. Set $X=W^4$. The series $F(X)=\sum h_n X^n=B(\mathcal L(W))$ is single valued there since $\mathcal L(iW)=i\mathcal L(W)$ and $B(iZ)=B(Z)$. It continues to a disk $|X|<1+\delta$ slit along the real ray starting at 1 for small fixed $\delta>0$, by the hypergeometric continuation and compactness.

Near $X=1$ use the fourth root near 1 and write $u=1-X$. Then
$$
       \mathcal L(X^{1/4})=I+A(u)\log u+C(u),\quad
 A(u)=u/(4\pi)+O(u^2),\quad C(0)=0,                                \tag{3}
$$
with real analytic power series $A,C$. Indeed the Gauss equation at 1 has repeated exponent zero and a logarithmic solution. The coefficient of $-\log u$ in the derivative with respect to $W$ is $1/\pi$, also obtained from $c_{4k+1}^2=1/(\pi k)+O(k^{-2})$. Integration in $X$ gives (3).

Take $b\ge1$ least with $B^{(b)}(I)\ne0$, and $\sigma_v=\operatorname{sign} B^{(b)}(I)$. For $s\downarrow0$, the upper lip has $\log u=\log s-i\pi$, $u=-s$. Expanding at $I$ gives
$$
 \frac{\sigma_v}{\pi}\Im F(1+s+i0)
   \sim \frac{|B^{(b)}(I)|}{(b-1)!(4\pi)^b}\,
                              s^b|\log s|^{b-1}.                     \tag{4}
$$
This allows an arbitrary finite cancellation in the leading derivatives.

## 3. Uniform positivity and determinant size

Choose $r<1$ close enough to 1 for the jump to have this strict sign throughout $1<x\le1/r$. Cauchy's formula deformed to the slit and the outer circle gives
$$
     \sigma_v h_N=\int_r^1 t^N w_v(t)\,dt+O_v(r^N),\qquad
          w_v(t)=\frac{\sigma_v}{\pi t}\Im F(1/t+i0).
$$
The bounded outer contour on the two lips suffices, and (3) makes the inner small circle negligible. Thus
$c(1-t)^b\le w_v(t)\le C$
for fixed positive constants. In particular Laplace scaling $t=1-y/N$ and (4) give
$$
         h_N\sim\frac{b B^{(b)}(I)}{(4\pi)^b}
                          N^{-b-1}(\log N)^{b-1}.
$$
Dominated convergence here follows from $(1-y/N)^N\le e^{-y}$ and a constant times $y^b(1+|\log y|^{b-1})$ after dividing out the logarithmic factor.

Let $J_a=(\int_0^1 t^{n+i+j}(1-t)^a\,dt)_{0\le i,j<m}$. In the order of real quadratic forms the previous bounds imply
$$
 c J_b-O_v(m r^n)\mathbf 1_m
    \ \le\ \sigma_v(h_{n+i+j})\ \le\
 C J_0+O_v(m r^n)\mathbf 1_m,
$$
where $\mathbf 1_m$ is the identity. Indeed every omitted entry has size $O_v(r^n)$. Fix $r<u<v'<1$. Then
$$
           \lambda_{\min}(J_b)\ge c' u^n C_1^{-m}
$$
for fixed $C_1>1,\ c'>0$. To check this, restrict to $[u,v']$ and expand the polynomial of degree below $m$ in orthonormal shifted Legendre polynomials there. Their monomial coefficient norms are $O(C_2^j)$ in degree $j$ for a fixed $C_2>1$, by the three-term recurrence (multiplication by the fixed affine argument is bounded in the coefficient one-norm, and normalization costs $O(\sqrt{j+1})$). Cauchy–Schwarz now bounds the original coefficient norm by $O(C_2^m)$ times the interval $L^2$-norm. This proves the estimate.

Choose $\kappa_0$ sufficiently small that $r C_1^{\kappa_0}<u$. As $J_0\ge J_b$, both error matrices are then absorbed and
$$
                (c/2)J_b\le\sigma_v(h_{n+i+j})\le 2C J_0.           \tag{5}
$$
This proves strict definiteness uniformly throughout the stated range.

For integer $a\ge0$,
$$
              \det J_a=\prod_{j=0}^{m-1}
                   \frac{j!(n+j)!(a+j)!}{(n+a+m+j)!}.
$$
Indeed the Gram determinant is the product of squared monic norms. Differentiating $t^{n+j}(1-t)^{a+j}$ $j$ times and dividing by the weight gives the orthogonal polynomial by integration by parts. Its leading coefficient is $(-1)^j(n+a+2j)!/(n+a+j)!$. A second integration by parts against $t^j$ gives the monic squared norm
$j!(n+j)!(a+j)!(n+a+j)!/((n+a+2j)!(n+a+2j+1)!)$, whose product telescopes as claimed. Stirling with error $O(\log n)$ per factorial and Riemann summation give the same leading exponent (1) for $a=b,0$. The terms proportional to $n^2\log n$ cancel since $\int_0^\kappa(2t-\kappa)dt=0$. The integrand in (1) is negative for $0<t<\kappa<1$. Taking determinants in (5) proves (1) and the denominator claim follows from a nonzero integer numerator.

## 4. A continuation obstruction

There are infinitely many singular points on the continuations of the germ at zero. Indeed after $N$ positive turns about $u=0$ the right side of (3) gains $2\pi i N A(u)$. Put $u=z/N$. On a small disk around $z_0=(R_0-I)2/i$ these branches converge locally uniformly with their derivatives to $I+iz/2$. Hence for large $N$ a simple inverse image of $R_0$ exists with $u_N=(z_0+o(1))/N$. These points give infinitely many distinct values approaching zero.

To see accessibility, approach $u=N^{-2}$ on the real segment, then make the $N$ turns on that circle. The change from $I$ is $O(1/N)$ there. Turn to the argument of $z_0$ and increase $|z|$ up to $(1-\epsilon)|z_0|$ on that ray with fixed sufficiently small $\epsilon>0$. The approximation to $I+iz/2$ is uniform down to $|z|=1/N$, and so the values remain in the open disk of radius $R_0$. In the local inverse chart near $z_0$, finish along a segment in the value disk tending to $R_0$. This is possible with a fixed small chart by convergence to the invertible linear map. Continuation through the endpoint would extend $B$ across $R_0$ by local inversion, contradicting §1. A linear differential equation with polynomial coefficients has only finitely many possible finite singularities on all continuations. Thus $F$, and also $F(W^4)$ by the same argument at the fourth roots near 1, are not D-finite.

The real estimates here do not by themselves impose any further ordinary residue. In particular the denominator lower bound cannot serve as the upper bound that would be needed to contradict forced divisibility.
