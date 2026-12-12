# An angular second moment and the 9/4 conductor window for every actual denominator

**Theorem (proved).** Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM elliptic curve $E/\mathbf Q$. Write $\delta$ for the sign on $E[2]$ and $\varepsilon$ for the nonsplit Cartan sign at $p$. Use either of these rows, including the trivial character when applicable:

| $\omega$ | $D_{\rm full}=\operatorname{cond}\omega$ odd | $D_{\rm full}$ even |
|---|---|---|
| $\delta$ | $\omega(-1)=+1$ | $\omega(-1)=-1$ |
| $\delta\varepsilon$ | $\omega(-1)=-1$ | $\omega(-1)=+1$ |

Put $D=D_{\rm full}/p^{\mathbf1_{p\mid D_{\rm full}}}$. For every $\epsilon>0$ and $p$ sufficiently large in terms of $\epsilon$ alone,
$$
                 D\le p^{9/4-\epsilon}\quad\Longrightarrow\quad
                              j(E)\in\mathbf Z .                     \tag{1}
$$
In particular this is a strictly superquadratic range on the **stripped** conductor, including the cases of even conductor and ramification at $p$. The input about the actual point and its two covers is [R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md). The proof replaces the uniform individual-character estimate by a second moment over the angles and uses the [fourth-root support theorem](R2119-a-uniform-fourth-root-of-surviving-cusp-types-by-two-representations-of-a-phase.md) in the residue field of the actual pole.

## 1. Angular family

Write $\eta=(\cdot/p)$, $i=\mathbf1_{p\mid D_{\rm full}}$, $\xi=\omega\eta^i$ of conductor $D$, and for an indexing character $\mu$ of $\mathbf F_p^\times$ put $\nu=\mu\eta^i$. We take $\mu^2\ne1$ throughout, of parity $+1$ on the first row and $-1$ on the second. Then $\nu$ is nontrivial and $\beta=\mu^2=\nu^2$. Take the mother space $V$ of weight two and nebentypus $\beta$ at level $4p$ of binary sign type, with normalized eigenforms $h$, as in [R1921](R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md). Put
$$
 X=\begin{cases}2pD&D\text{ odd},\\pD&D\text{ even},\end{cases}
       \qquad M=X/(2\pi),\qquad
 A_\mu=\sum_{h\in V}
 \frac{L((h\otimes\bar\mu)\otimes\omega,1)}{\langle h,h\rangle_{4p}} .
$$
Here the sum uses one normalized form per basis line. For $D\le p^3$ we shall prove, for any $\kappa>0$,
$$
    \#\{\mu:A_\mu=0\}\ll_\kappa
                        p^\kappa(1+D/p^2).                         \tag{2}
$$
No division by a varying algebraic period enters this estimate.

By R1923 §3 the root number is positive, and with the exact Euler factors the central sum is twice the odd sum of $\xi(n)\bar\nu(n)a_n(h)n^{-1}\exp(-n/M)$. The Petersson kernel on odd indices is the level $4p$ kernel minus $2/3$ times the level $2p$ kernel. Thus the main term is $(8\pi/3)\exp(-1/M)$. Up to absolute constants and the subtraction of even terms, the errors are
$$
 \sum_{N\mid c} \frac1c\sum_{m\ge1}
  \xi(am)\bar\nu(am)\sum_{x\bmod c}^*
       \nu^2(x)e_c(x+am/x)\ W_c(am),                                \tag{3}
$$
where $N=4p$ or $2p$, $a=1,2$ (only $1$ for even $D$),
$e_c(z)=\exp(2\pi iz/c)$ and
$$
              W_c(u)=u^{-1/2}J_1(4\pi\sqrt u/c)\exp(-u/M)
                    \quad(u>0).
$$
The nebentypus convention matters here. The Poincaré series with first index one has multiplier $\bar\beta(d')$ on a matrix with lower row $(c,d')$; taking $x=(d')^{-1}$ gives $\beta(x)$ and phase $x+n/x$, with $n=am$. This gives exactly (3).

We may truncate at $c\le p^{12}$. For $c=p^b s$, $(p,s)=1$, use the trivial $p^b$ bound and $\tau(s)\sqrt s$ by the ordinary Weil bound, and $|J_1(z)|\ll z$. The omitted tail is bounded by
$$
  \ll M\sum_{b\ge1}p^{-b}
               \sum_{s>p^{12-b}}\frac{\tau(s)}{s^{3/2}}
            \ll M p^{-6}\log(2p)=o(1)
$$
uniformly. We use only pointwise $o(1)$ for a few terms and estimate the rest in mean square.

## 2. Poisson summation at period $cD$

Write $c=pr$ and $R^2=D/p$. We may always use period $L=cD$, including common factors. With $W_c$ extended by zero to the negative line, the Fourier integral at $h/L$ of $W_c(au)$ on $u>0$ is
$$
 \frac{c}{2\pi a}F(h),\quad
 F(h)=1-\exp\!\left(-\frac{\alpha}{1+i_{\mathbf C}\gamma h}\right),
 \qquad \alpha=\frac{4\pi^2M}{c^2},\quad
           \gamma=\frac{2\pi M}{aL},                               \tag{4}
$$
where $i_{\mathbf C}^2=-1$. This follows by integrating the derivative of $J_0(4\pi\sqrt u/c)$ and using its Laplace integral, or directly by the Bessel series. The endpoint half-value in symmetric Poisson summation vanishes against $\bar\nu(0)$. The complete coefficient at $h$ uses the positive phase $e_L(hm)$. One may group frequencies by residues $|h|\le L/2$ using one endpoint; the paired periodization of $F$ satisfies
$$
 \left|\sum_{j\in\mathbf Z}^{\rm sym} F(h+jL)\right|
       \ll \min(1,R^2/r^2,R^2/(r|h|)),                              \tag{5}
$$
omitting the last entry for $h=0$. Indeed $|1-e^{-z}|\le\min(2,|z|)$ for $\Re z\ge0$. For $j\ge1$, the first-order terms at $h\pm jL$ together are $O(\alpha/(\gamma L j^2))$ by adding the fractions, and the two Taylor errors satisfy the same bound since $\alpha/(\gamma L)=2\pi a/c^2\ll1$, $\gamma L\gg1$. This proves (5) including the tails. Grouping finitely many residues this way agrees with symmetric summation by decay of the last incomplete block.

First suppose $p\nmid r$. For the sum over $m\bmod L$ with $x\bmod c$ a unit, split the moduli into $p$ and $rD$. On the $rD$ side the phase involving $m$ is
$$
           e_{rD}\big(m(aD/x+h)/p\big)
$$
where division by $p$ is modular and $D/x$ uses the inverse modulo $r$ multiplied by $D$. The separate $x$ phase is $e_r(x/p)$. The $m$-sum vanishes unless $aD/x+h\equiv0\bmod r$, and otherwise has absolute value at most $r\sqrt D$ by the primitive Gauss sum, equal to this bound when the resulting argument is a unit modulo $D$. The convention includes $D=1$. For $g=(r,aD)$ there are at most $g$ unit solutions, and necessarily $g\mid h$. No coprimality of $r$ and $D$ was used.

At $p$ the phase is $e_p(x/r + m(aD/x+h)/(rD))$. Summing first over $m$ gives $\tau(\bar\nu)\nu((aD/x+h)/(rD))$. Multiplying by $\nu^2(x)\bar\nu(a)$ and setting $y=x/r$ leaves $\nu(y+ty^2)$ with $t=hr/(aD)\bmod p$. Thus the entire $p$ part including $\bar\nu(a)$ is
$$
         \tau(\bar\nu)\sqrt p\,K_\nu(t),\qquad
 K_\nu(t)=p^{-1/2}\sum_{y\ne0}\nu(y+ty^2)e_p(y),                   \tag{6}
$$
where all characters take value zero at zero. The phase $\tau(\bar\nu)/\sqrt p$ is independent of $c,h$. Combining the factor $1/(cL)$ in (3) and Poisson summation with (4), the part with $p\nmid r$ is therefore, up to this common phase, a linear combination of $K_\nu(t)$ with coefficients independent of $\nu$. Each pair $(r,h)$ contributes a coefficient bounded by
$$
           \ll \frac{g}{\sqrt D}
                   \min(1,R^2/r^2,R^2/(r|h|)).                    \tag{7}
$$
In particular $h=0$ requires $r\mid aD$, and (7) is then $\ll R/\sqrt D=p^{-1/2}$ per divisor. As $|K_\nu(0)|=1$ this part is $O(p^{-1/2+o(1)})$ pointwise.

If $p\mid r$, write $c=p^b s$, $b\ge2$, $(s,p)=1$. The complete $p^b$ part has absolute value at most $p^b$. Indeed the $m$-sum requires $p^{b-1}\mid aD/x+h$ with $x$ a unit and then gives $p^{b-1}$ times a Gauss sum of modulus $\sqrt p$ and a character at the divided argument. There is at most one solution $x_0\bmod p^{b-1}$, and on the $p$ lifts $x=x_0+p^{b-1}z$ that argument is affine in $z$ with nonzero slope modulo $p$. The extra linear exponential from the $x$ phase gives another Gauss sum of modulus $\sqrt p$, as $\nu^2(x)$ is constant on the lifts. In particular $h=0$ is impossible. The other complete part has the same estimate $g s\sqrt D$ with $g=(s,aD)$, $g\mid h$. We get the bound (7) directly for each pair without any $K_\nu$. Summing the third entry in the minimum over $0<|h|\le cD/2$ divisible by $g$ and then $p\mid r$ gives
$$
        \ll \frac{R^2}{\sqrt D}\sum_{\substack{r\le p^{11}\\p\mid r}}
                              \frac{\log(2p)}r
          \ll \frac{\sqrt D}{p^2}\log^2(2p)=o(1).                   \tag{8}
$$

## 3. An operator of bounded norm

For $t\in\mathbf F_p,\ v\in\mathbf F_p^\times$ put
$$
       T_{tv}=p^{-1/2}\sum_{\substack{y\ne0\\ y+ty^2=v}}e_p(y).
$$
Then $K_\nu=T\nu$ and $\|T\|_{2\to2}\le\sqrt2$ for counting measure. To verify this, write the two variables in the Gram matrix as $y,z=uy$. For $u=1$ the contribution to $pT^*T$ is $(p-1)I$. For $u\ne1$ the condition
$$
              (v-y)/y^2=(w-z)/z^2
$$
gives $y=(u^2v-w)/(u^2-u)$ and $z-y=uv-w/u$. One must remove the zero solution when $u^2v=w$. Hence with $b_v=e_p(v)$ and $\mathbf 1$ the constant column we obtain
$$
 pT^*T=pI+\mathcal K-bb^*-\mathbf1\mathbf1^*-\eta\eta^*,\qquad
           \mathcal K_{vw}=\sum_{u\ne0}e_p(uv-w/u).
$$
Indeed the excluded $u=1$ term of $\mathcal K$ is $bb^*$, and the full count of $u^2v=w$ is $1+\eta(v)\eta(w)$, with $u=1$ restored on the diagonal. The matrix $\mathcal K$ factors through two additive Fourier matrices with the zero indices deleted and a permutation, so its norm is at most $p$. This proves the claim. Multiplicative Parseval gives, for any complex coefficients,
$$
          \sum_\nu\left|\sum_t A_t K_\nu(t)\right|^2
                \le 2(p-1)\sum_t|A_t|^2.                           \tag{9}
$$
Here one may include all characters in the linear algebra estimate. We need it only on the subset in §1.

## 4. Collecting frequencies and counting failures

We now take the remaining pairs $p\nmid r$, $h\ne0$. Separate signs of $h$ and put $r\asymp U$, $|h|\asymp V$ in dyadic boxes, further separating $g=(r,aD)$. There are $O(UV/g^2)$ pairs since $g\mid r,h$. For a fixed residue $t$ in (6) there are at most
$$
              p^{o(1)}\left(1+\frac{UV}{g^2p}\right)
$$
pairs. Indeed the positive integer $(r/g)(|h|/g)$ is in one residue class modulo $p$ (including the zero class), is $O(UV/g^2)$ and has at most $p^{o(1)}$ ordered factorizations since all ranges are polynomial in $p$. This argument does not require $p\nmid h$.

Let $A_t$ be the sum of coefficients within the box. By Cauchy, the last multiplicity bound and (7),
$$
 \begin{aligned}
    \sum_t |A_t|^2
    &\ll p^{o(1)}\frac{UV}{D}
       \min(1,R^4/U^4,R^4/(UV)^2)
                  \left(1+\frac{UV}{g^2p}\right)\\
    &\ll p^{o(1)}\left(\frac1p+\frac D{p^3}\right).
 \end{aligned}                                                       \tag{10}
$$
For the first summand use $UV\min(1,R^4/(UV)^2)\le R^2$, and for the second $(UV)^2\min(1,R^4/(UV)^2)\le R^4$. There are at most $p^{o(1)}$ boxes and divisors since $D\le p^3$. The fixed kernel and odd-index combinations cost an absolute factor. Equations (9) and (10) give a **sum** of squared errors over the characters bounded by $O_\kappa(p^\kappa(1+D/p^2))$ after the individually $o(1)$ terms have been removed. The main term is bounded away from zero. Thus every vanishing moment costs an absolute positive amount of this sum, proving (2).

If $j(E)$ is nonintegral the fourth-root theorem forces at least $((p-1)/16)^{1/4}-2$ such vanishing moments. For $D\le p^{9/4-\epsilon}$ take $0<\kappa<\min(\epsilon,1/4)$ in (2). This is a contradiction for all sufficiently large $p$, proving (1). The result does not address the opposite root-number rows, or prove an upper bound on all stripped conductors.
