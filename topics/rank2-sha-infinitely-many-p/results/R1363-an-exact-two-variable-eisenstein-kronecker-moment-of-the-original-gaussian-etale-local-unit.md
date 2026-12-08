# R1363 — 原高斯未分歧单位的精确二元 Eisenstein–Kronecker 矩

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-an-exact-two-variable-eisenstein-kronecker-moment-of-the-original-gaussian-etale-local-unit.md)。以下保留全部证明正文。

# An exact two-variable Eisenstein–Kronecker moment of the original Gaussian étale local unit

Keep the elliptic curve $E:y^2=x^3-34^2x$ and sufficiently large primes splitting completely in $D=\mathbf Q(i,(34/3)^{1/4})$. Use the original external $P$-adic embedding of the old character, and the physical place $\bar P$. All logarithms below are taken on the same Néron differential $\omega=dx/(2y)=dz$. Write $\pi=\psi_E(P)$, $\bar\pi=\psi_E(\bar P)$, $M=p-1$, $c=a_p(E)\bmod p$ and $[c]$ for its Teichmüller lift. The physical $\pi$ is a unit with residue $c$, and $\pi\bar\pi=p$. Let $\omega_p$ denote the Teichmüller character of $\mathbf Z_p^\times$.

Let the multiplicative formal isomorphism be $\beta:\widehat{\mathbf G}_m\longrightarrow\widehat E$, of tangent $\Omega$, over the completed maximal unramified integer ring $W$. Thus $z=\Omega\log(1+T)$ and $\Omega\in W^\times$. Write $\Omega_0=[\Omega\bmod p]$. For a nonzero fixed tame mark $Q$ let $\mu_Q$ be the integral two-variable measure with Amice transform
$$
 \Theta_{Q,0}\big(\Omega\log(1+T),\Omega\log(1+W_2)\big)
             -\frac1{\Omega W_2}.
$$
The symbol $W_2$ denotes a variable. The standard Bannai–Kobayashi regularization subtracts the reciprocal of the Néron parameter in the second variable. Changing between the two regularizations adds an integral function of $W_2$ alone, hence a measure supported on $x=0$. The resulting measure on $\mathbf Z_p^\times\times\mathbf Z_p^\times$ is the same.

Let $d_Q$ be the coefficient of $(Q)$ in the original sum of translated divisors
$$
 \sum_{b\in(\mathcal O_K/\mathfrak f)^\times}\epsilon(b)^{-1}
             \operatorname{div}_V\theta_5(T_b+V).
$$
Overlaps are added. The marks lie in one fixed finite set $\mathscr D$, avoid $O$, and $\sum_Qd_Q=0$. Here $\psi_E((b))=\epsilon(b)b$, and in $d_Q$ only the character coefficient uses the external embedding. In the exact normalizations of the [original three norm terms](../notes/2026-12-08-the-three-integral-ordinary-norm-terms-in-the-gaussian-finite-weight-unit.md), the answer is
$$
 \boxed{(p-[c])L=\frac{\Omega\Omega_0}{M}
   \sum_{Q\in\mathscr D}d_Q
      \int_{(\mathbf Z_p^\times)^2} x^{-1}\omega_p(y)^{-1}
                               \,d\mu_Q(x,y).}                         \tag{1}
$$
The integrand is bounded. The left side uses the original unramified local depth $v_p(L)$ of the Gaussian finite-weight unit. The scalar outside the sum and $p-[c]$ are units. Thus the valuation of the displayed weighted moment equals $v_p(L)$ exactly. By the [finite-weight cup](../notes/2026-12-08-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md), a value of valuation less than three implies finiteness of the entire usual $\Sha(E/\mathbf Q)[p^\infty]$. The remaining character $\omega_p(y)^{-1}$ varies with $p$.

## A sequence of residue representatives

Use the functions and the integral coordinate $X$ of the [third-kind kernel](../notes/2026-12-08-a-third-kind-kernel-eliminates-the-gaussian-etale-orbit-to-every-finite-precision.md). Recall
$$
 K_m(z)=m![w^m]\Theta(\pi z,w)\exp(-\bar\pi\zeta(z)w).
$$
The square-lattice reduced theta is the Weierstrass sigma with tangent one. Each $K_m\omega$ has possible poles only at $\ker[\pi]$. At a nonzero $S$ in the kernel its pole is simple, of residue $\pi^{-1}A_S^m$, where $A_S=-\bar\pi\zeta^*(S)\in W^\times$, and $A_S/X(S)\in1+pW$. Also $X(S)^M=[c]$. For $j\ge1$ put
$$
             m=(p-2)p^j,\qquad l=(m+1)/M,\qquad
             H_j=\pi[c]^{-l}K_m.
$$
These are integers since $p\equiv1\bmod M$. At every nonzero $S$ the residue of $H_j\omega$ is
$$
 X(S)^{-1}(A_S/X(S))^m\equiv X(S)^{-1}\pmod {p^{j+1}}.             \tag{2}
$$
In particular this gives the original character, with no choice of generator for the étale line.

We give uniform coefficient estimates at the remaining regular or polar germs. Take $s=-x/y$ at $O$. For any old tame $Q$ with complex representative $q$, put
$$
 Z_Q(z)=\zeta(q+z)-\bar q/A,\qquad Z_0(z)=\zeta(z),
$$
where $A$ is the area divided by the usual $\pi_{\mathbf R}$. These expressions are respectively integral in $W[[s]]$ for $Q\ne O$, or in $s^{-1}W[[s]]$ at $O$. Indeed in the split ordinary case the reduced translated theta at $Q$ is a unit times its prescribed local equation, by Bannai–Kobayashi, Corollary 2.16(i). A translation normalization differing by a constant has the same logarithmic derivative. The reduced translated logarithmic derivative is $Z_Q$. Write $\omega=u(s)ds$ with $u(s)$ an integral unit. At $O$ the formula is $Z_0=u^{-1}(s^{-1}+V'/V)$ with $V=\sigma(z(s))/s\in W[[s]]^\times$, and at a nonzero mark only the unit term occurs. This derives the integrality from differentiation and inversion of an integral unit.

By their formula (15),
$$
 \Theta(\pi(q+z),w)e^{-\bar\pi\zeta(q+z)w}
      =\Theta_{[\pi]Q,0}(\pi z,w)e^{-\bar\pi Z_Q(z)w}.
$$
At $O$ read the same identity with zero shift. Corollary 2.17 of the same paper subtracts the two parameter poles from the reduced Kronecker theta and gives an integral bivariate power series. After substituting multiplicative parameters, it follows that the right hand theta factor, before the exponential, is the sum of $\Omega^{-1}W_2^{-1}$, an integral Amice transform evaluated at $((1+T)^\pi-1,W_2)$, and, at $O$ alone, the reciprocal of the Néron parameter of $[\pi]\beta(T)$. The last term has at most a simple pole and has no $W_2$ dependence. The correction between the reciprocal of the second Néron parameter and $1/(\Omega W_2)$ is integral since its linear coefficient is the unit $\Omega$.

The arithmetic Frobenius $\varphi$ on $W$ obeys $\varphi\Omega/\Omega=1/\pi$. For clarity, $\beta^\varphi=\beta\circ[u]$ for a unit $u\in\mathbf Z_p^\times$, by the endomorphisms of the multiplicative formal group and tangents. In the special fiber $\beta^\varphi(T^p)$ is the Frobenius of $\beta(T)$, hence $[\bar\pi]\beta(T)$ by ordinary CM. It is also $[up]\beta(T)$ under the multiplicative identification. Faithfulness of the height-one formal endomorphisms in characteristic $p$ gives $up=\bar\pi$. In particular $(\Omega\bmod p)^{-M}=c$ and $\Omega_0^{-M}=[c]$.

## The integral part, the Bernoulli pole and the origin

At $Q\ne O$ the contribution of the integral Amice transform to $H_j(Q+z)$ is exactly
$$
 \pi\int_{\mathbf Z_p^2}
 (1+T)^{\pi x}[c]^{-l}
       (y/\Omega-\bar\pi Z_Q(z))^m\,d\mu_{[\pi]Q}(x,y).
$$
The second-variable derivative $m![w^m]$ on an exponential is what produces this power. If $y\in\mathbf Z_p^\times$, put $B=y/\Omega-\bar\pi Z_Q$. Its reduction is the constant $y/\Omega\bmod p$ throughout the formal ring. Hence, with $b=\omega_p(y)/\Omega_0$, one has $b^M=[c]$, $B/b\in1+pW[[T]]$, and
$$
         [c]^{-l}B^m=b^{-1}(B/b)^m
                \equiv\Omega_0\omega_p(y)^{-1}\pmod {p^{j+1}}.
$$
For $p\mid y$ all coefficients of $B^m$ belong to $p^mW[[T]]$. The bounds are uniform in both integration variables and every series coefficient. Consequently the integral part at $Q$ is congruent modulo $p^jW[[T]]$ to
$$
   J_Q(z)=\pi\Omega_0\!
    \int_{\mathbf Z_p\times\mathbf Z_p^\times}
     (1+T)^{\pi x}\omega_p(y)^{-1}\,d\mu_{[\pi]Q}(x,y).              \tag{3}
$$
At $O$ we only require the polar part. In the integral Amice contribution expand in the power $a$ of $-\bar\pi Z_0$. Terms $1\le a\le m$ have all Laurent coefficients of valuation at least $a+j-v_p(a)\ge j$, since $\binom ma=(m/a)\binom{m-1}{a-1}$. The term $a=0$ is regular. The extra first-variable parameter pole contributes its reciprocal times $(-\bar\pi Z_0)^m$, of valuation at least $m$ coefficientwise. The tame parameter $T$ and $s$ are related by an integral invertible change of variable; these statements hold in either.

For the second-variable pole $1/(\Omega W_2)$ use the Bernoulli generating function with $W_2=e^{w/\Omega}-1$. Its contribution to $K_m(Q+z)$ is
$$
 \Omega^{-m-1}\frac{B_{m+1}(-\Omega\bar\pi Z_Q(z))}{m+1}.
$$
Its constant in the argument of the Bernoulli polynomial is independent of $Q$ and $z$. Denote this constant after multiplication by $\pi[c]^{-l}$ by $D_j$. It may have valuation $-1$. Each term of positive degree $a\le m$ contains a factor
$$
    {\binom ma}(-\Omega\bar\pi Z_Q)^a\frac{B_{m+1-a}}{m+1-a}.
$$
For $a=1$ this vanishes as $m$ is odd and $m>1$. For $2\le a\le m$ the von Staudt–Clausen denominator bound gives a uniform lower bound
$$
               a+j-v_p(a)-1-v_p(m+1-a)\ \ge\ j .
$$
In fact when $v_p(a-1)<j$ the last valuation is $v_p(a-1)$, and $a-1\ge v_p(a)+v_p(a-1)$. In the other case $a\ge p^j+1$, $v_p(a)=0$, and $0<m+1-a<p^{j+1}$. The term $a=m+1$ has valuation at least $m+1-v_p(m+1)$. Multiplication by $\pi[c]^{-l}\Omega^{-m-1}$ costs nothing. This calculation holds even at $O$ as an estimate on all Laurent coefficients, since $Z_0$ has integral Laurent expansion. We have proved
$$
 H_j(Q+z)-D_j-J_Q(z)\in p^jW[[T]]\quad(Q\ne O),\qquad
                {\rm pp}_O(H_j)\in p^j T^{-1}W[T^{-1}].             \tag{4}
$$
The pole orders at $O$ grow with $j$, but **every coefficient** of the entire polar part satisfies the bound.

## The fixed-mark residue and the connected trace

In the [kernel formula](../notes/2026-12-08-a-third-kind-kernel-eliminates-the-gaussian-etale-orbit-to-every-finite-precision.md) let $F_n(V)$ be the old weighted coefficient $[Y^n]\sum_b\epsilon(b)^{-1}\log\theta_5(T_b+V+Q(Y))$ for $n>0$, where $Y$ is the original strict connected coordinate, $Q(Y)$ its formal point and $\ell(Y)$ its tangent-one invariant logarithm. At $O$, $nF_n$ is an integral **whole** germ by the logarithmic derivative of a unit in $W[[s,Y]]$. At each fixed polar mark $Q$ and for a regular function or formal germ $H(Q+z)$, one has the exact identity
$$
 {\rm Res}_Q F_n H\omega
       = d_Q\,[Y^n]\int_{-\ell(Y)}^0 H(Q+z)\,dz .                    \tag{5}
$$
Use the additive variable $z$ centered at the mark. The logarithm of a local unit at that mark contributes no pole; the remaining logarithm is $d_Q\log(z+\ell(Y))$. Expanding in $\ell(Y)$ and extracting its residue term by term gives (5), with sign fixed by the $n=1$ case. This calculation takes place over the fraction field, independently of the chosen local equation for the divisor. For coefficient estimates it is better to differentiate the right hand side in $Y$. Its derivative is $H(Q-\ell(Y))\ell'(Y)$, with $\ell'(Y)dY$ the integral invariant differential. The map to the multiplicative or Néron parameter of $-\ell(Y)$ is an integral formal group morphism. Thus the cost of taking the $n$-th coefficient of the primitive is at most $v_p(n)$.

Apply the residue theorem to $F_nH_j\omega$ and use (2), (4) and (5). The $O$ residue has valuation at least $j-v_p(n)$, uniformly in the pole order of $H_j$. The constant $D_j$ at the old marks cancels exactly since $\sum_Qd_Q=0$. For each fixed $n$ the error tends to zero as $j\to\infty$. Since the coefficient of $X$ is $M^{-1}$ times the sum of values weighted by $X(S)^{-1}$, this proves the exact identity
$$
 [X^1]F_n=-\frac1M\sum_{Q\in\mathscr D}d_Q
       [Y^n]\int_{-\ell(Y)}^0 J_Q(z)\,dz .                            \tag{6}
$$
It is enough here to take the limit separately for each fixed $n$.

In the last integral write $D(Y)=\exp(\ell(Y)/\Omega)$, so $D(Y)-1$ is the genuine integral homomorphism to the multiplicative formal group. The integral of the factor $(1+T(z))^{\pi x}$ is
$$
           \frac{\Omega}{\pi x}\big(1-D(Y)^{-\pi x}\big);
$$
at $x=0$ its value by continuation is $\ell(Y)$. The $n$-th coefficient of this primitive has valuation at least $-v_p(n)$, uniformly in $x$, by differentiation in $Y$ as above. Insert (6) in the full connected norm identity
$$
     (p-[c])L=-\frac{M}{p}\sum_{k\ge1}(-\bar\pi)^k[X^1]F_{kM}.
$$
The terms have valuation at least $k-1-v_p(k)$ after the factor $1/p$, so the tail tends to zero uniformly in $x,y$. This proves that one may integrate the entire sum. The sum over $k$ before the factor $1/p$ takes the average over the $M$ nonzero roots $Y^M=-\bar\pi$, since the primitive has zero constant. At those points $D(Y)$ runs exactly once through $\mu_p\setminus\{1\}$. For $x\in\mathbf Z_p^\times$ the average of $1-D(Y)^{-\pi x}$ equals $p/M$. For $0\ne x\in p\mathbf Z_p$ it is zero; at $x=0$ the formal logarithm vanishes at every such torsion point. It follows that the only surviving part of (3) has $x,y$ both units and the scalar on its integral is $\Omega\Omega_0/M$.

Finally $Q\mapsto[\pi]Q$ permutes the full old divisor with its coefficients. Indeed its support consists of $R-T_b$ for $R\in E[5]$, and $[\pi]$ permutes the $R$ preserving the distinction $R=O$ in the divisor of $\theta_5$. It replaces $T_b$ by $T_{\pi b}$. The fixed finite character satisfies $\epsilon(\pi)=1$ because $\psi_E((\pi))=\pi$. This proves (1) on the original external branch. It also shows why there is no varying set of old marks concealed in the integral.

The bounded ordinary theta expansion and its multiplicative formal parameter are from K. Bannai and S. Kobayashi, *Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers*, formula (15), Corollaries 2.16–2.17 and §3.1. [Author text](https://arxiv.org/pdf/math/0610163). The identity retains a finite Teichmüller character in one variable. Its replacement by the analytic weight $y^{-1}$ would change the measure evaluation, and no nonvanishing for infinitely many study primes is deduced here.
