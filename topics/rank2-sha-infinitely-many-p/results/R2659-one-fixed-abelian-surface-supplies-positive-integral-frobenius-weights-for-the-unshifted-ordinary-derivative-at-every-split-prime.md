# R2659 — One fixed abelian surface supplies positive integral Frobenius weights for the unshifted ordinary derivative at every split prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-abelian-surface-supplies-positive-integral-frobenius-weights-for-the-unshifted-ordinary-derivative-at-every-split-prime.md)。以下保留全部证明正文。

# One fixed abelian surface supplies positive integral Frobenius weights for the unshifted ordinary derivative at every split prime

Put
$$
 C:y^2=x^3+9,\qquad A:y^2=x^3+225,\qquad B:y^2=x^3+5625,
 \qquad S=C\times C .
$$
For each sufficiently large split ordinary prime $p$ and integer $j\ge1$ let
$$
 a_{p,j}=p^j+1-\#C(\mathbf F_{p^j}),\qquad
 b_{p,j}=a_{p,j}^2+2p^j .
$$
Thus $b_{p,j}$ is the trace of Frobenius on $H^2(S)$ over $\mathbf F_{p^j}$. Recall the actual nonnegative integer primitive traces
$$
 D_{p,i}=\sum_{\operatorname{ord}(\eta)=p^i}
   \frac{-J^2c_{\eta,A}c_{\eta^{-1},B}}
        {p^{i+1}(2-\eta(g)-\eta(g)^{-1})}
       \ \in\ p^{i-1}\mathbf Z
$$
from the [mixed Robert product](../notes/2026-12-12-denominator-free-positive-integer-traces-of-the-mixed-robert-product-recover-the-original-ordinary-central-derivative.md). They use the original trivial-tame angular generator and are strictly positive for $i\ge2$.

For all the primes and all $n\ge1$, form the same integer from these data,
$$
                 W_{p,n}=\sum_{i=1}^n b_{p,n+1-i}D_{p,i}.            \tag{1}
$$
Then $W_{p,n}>0$ for $n\ge2$, and $W_{p,n}>W_{p,n-1}$ at every $n\ge2$. If $t_p=v_p(U_A'(0))$ for the physical ordinary series in this generator coordinate, including infinity, then
$$
               \min(v_p(W_{p,n}),n)=\min(2t_p,n).                  \tag{2}
$$
The formula for $W_{p,n}$ uses only the fixed curves, ordinary rational integers and finite primitive sums. No local phase or modular representative has to be selected to form its weights.

## The midpoint of the three cubic twists

Work for the proof at the marked ordinary place of $K=\mathbf Q(\sqrt{-3})$. For $E=A,B,C$, let $\alpha_E$ be the ordinary unit Frobenius root with complex absolute value $\sqrt p$. The scaling $x\mapsto u^2x$, $y\mapsto u^3y$ with $u=\sqrt[3]{5}$ gives the twist from $C$ to $A$, and $u^2$ gives the twist from $C$ to $B$. Over $K$ the two twisting characters are mutually inverse. Concretely their Frobenius factors on the fixed CM line are $\rho$ and $\rho^2$ for $\rho\in\mu_3$ in either uniform convention. Thus at every prime under consideration,
$$
                  \beta=\alpha_A\alpha_B=\alpha_C^2.
$$
Write $\bar\beta$ for complex conjugation in $K$. The two Frobenius roots of $C$ satisfy $\alpha_C\bar\alpha_C=p$, so the Weil trace formula and Künneth give
$$
 a_{p,j}=\alpha_C^j+\bar\alpha_C^j,\qquad
 b_{p,j}=\beta^j+\bar\beta^j+4p^j .
$$
Indeed the two copies of $H^2(C)$ with $H^0(C)$ in $H^2(S)$ each give $p^j$, and the middle tensor product contributes $a_{p,j}^2$. In particular
$$
 \begin{gathered}
       2p^j\le b_{p,j}\le 6p^j,\qquad b_{p,j+1}>b_{p,j}\quad(p>3),\\
       v_p(b_{p,j}-\beta^j)=j\quad(p>3).
 \end{gathered}                                                      \tag{3}
$$
For the second line use $v_p(\bar\beta)=2$ and $p\nmid4$. The first line and positivity of the $D_{p,i}$ give the strict growth in (1). The bare square $a_{p,j}^2$ also gives the same finite valuation test: it is positive since $\alpha_C$ is a unit and $\bar\alpha_C$ vanishes modulo the marked place. The whole middle cohomology of $S$ supplies the uniform monotonicity through (3).

The mixed product comparison gives a bounded integral measure with mass $H(0)$ of valuation $2t_p$ and
$$
 \sum_{i=1}^n\beta^{-(i+1)}D_{p,i}\equiv-H(0)\pmod {p^n}.
$$
For $j=n+1-i$ one has $\beta^j=\beta^{n+2}\beta^{-(i+1)}$. By (3), replacing $\beta^j$ by $b_{p,j}$ changes the corresponding summand by an element of $p^{j+i-1}\mathbf Z_p=p^n\mathbf Z_p$. Therefore
$$
             W_{p,n}\equiv-\beta^{n+2}H(0)\pmod {p^n}.               \tag{4}
$$
This gives (2). By the [ordinary derivative comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md), a depth with $p^n\nmid W_{p,n}$ is equivalent to finiteness of the entire usual $\Sha(A/\mathbf Q)[p^\infty]$.

## The pole of the rational integral generating sequence

The rational kernel is determined by the one integer $a_{p,1}$. With $s_p=a_{p,1}^2-2p$ its ordinary generating function is
$$
 \begin{aligned}
 B_p(X)=\sum_{j\ge1}b_{p,j}X^{j-1}
 &=\frac{\beta}{1-\beta X}+\frac{\bar\beta}{1-\bar\beta X}
                                  +\frac{4p}{1-pX}\\
 &=\frac{s_p-2p^2X}{1-s_pX+p^2X^2}+\frac{4p}{1-pX}.
 \end{aligned}
$$
Put $D_p(X)=\sum_{i\ge1}D_{p,i}X^{i-1}$ and $W_p(X)=\sum_{n\ge1}W_{p,n}X^{n-1}$, initially as formal power series over $\mathbf Z$. Equation (1) reads $W_p=B_pD_p$. The factor $D_p$ converges on $|X|_p<p$ since $p^{i-1}\mid D_{p,i}$. On that open disk the sole possible pole of $W_p$ is the simple pole of $B_p$ at the reciprocal ordinary root $X=1/\beta$. Its residue is exactly
$$
                  -D_p(1/\beta)=\beta^2 H(0).
$$
This follows by passing to the limit in the mixed finite-measure congruence. Thus the strictly increasing integer sequence has $p$-adic power-series radius exactly $1$ when the original derivative is nonzero, and at least $p$ when it vanishes. This radius distinction follows also from (2) and the coefficient formula for the radius. The occurrence of the pole for infinitely many distinct primes remains open.
