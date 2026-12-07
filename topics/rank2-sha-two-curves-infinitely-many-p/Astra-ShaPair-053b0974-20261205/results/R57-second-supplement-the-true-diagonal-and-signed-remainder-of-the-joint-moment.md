# The rational diagonal and the signed remainder of the two-prime Rankin moment

Fix either $d=137$ or $219$, and two distinct auxiliary primes $s,\ell$ in the same group of the two-small-prime supplement to R57. Thus $\eta X\le s,\ell\le X$, $D=s\ell$, $X^{.667}<p\le X^{1-\epsilon}$, $p\parallel s+1,\ell+1$, and the two order-$p$ quotients are the actual Gaussian ring-class quotients. Put $S_+=\{q:q\mid 2d\}$, $S_-=S_+\cup\{311\}$, $U_\pm=S_\pm\cup\{s,\ell\}$, and $\varepsilon=\epsilon_{-311}$. For a rational set of primes in a superscript delete every corresponding Euler factor, including both Gaussian factors at a split prime. Write $\psi^-=\psi_d(\varepsilon\circ N_K)$ and $\Lambda=\psi_d^2(\varepsilon\circ N_K)$. The joint moment on the original negative two-prime toric test is
$$
 \mathcal J_d(D,p)={1\over p^2}\!
 \sum_{\substack{\xi\in(C_s\times C_\ell)^\vee\\
                  \xi_s\ne1,\ \xi_\ell\ne1}}
            L(\psi_d\xi^{-1},1)\,L'(\psi^-\xi,1).
$$
The R59 local test, with the two good-prime factors $q/(q+1)^2$ and the full unaveraged neighbour sums, gives this orientation as in the mixed-diagonal supplement to R63. For these characters the two signs are $+,-$. The terms in the geometric height formula are nonnegative after division by positive normalizing factors. In particular, a single common nonzero product gives a nontorsion complete mixed fibre in the indicated CM projection.

Let $A_d=L^{S_+}(1,\chi_{-4})$. The part of $\mathcal J_d$ coming from two ideals whose Gaussian angular ratio is a root of unity equals
$$
 4(1-p^{-1})^2 A_d\,{312\over311}A_d\,
 \frac{L_K^{S_-}(2,\Lambda)}{\zeta^{S_-}(2)}
             \log D+O_d(1).                                                \tag{1}
$$
The displayed ratio is positive. On the complement, the sum of the absolute values of the individual Gaussian terms in the primitive average is $\gg_d D/p^2\gg_{\eta,d}X^{2\epsilon}$. The bound already holds on a fixed thick annulus where both auxiliary labels agree. Thus estimating all the complementary terms by absolute values cannot give an error smaller than (1).

**The two complete labels.** Use the upper-half Gaussian approximate functional equations of R57, with weights $2e^{-c_+Nz/D}$ and $2E_1(c_-Nw/D)$, where $c_\pm>0$ are the fixed conductor constants and $E_1(t)=\int_t^\infty e^{-v}\,dv/v$. Integral ideals are indexed by Gaussian generators up to the four units. Their coefficients after division by their norms are $\psi_d((z))/Nz$ and $\psi^-((w))/Nw$, respectively; $z$ is prime to $U_+$ and $w$ to $U_-$. For each $q=s,\ell$ let $[z]_q\in C_q$ denote its true projective angular label. The coefficient from summing the nontrivial characters at that prime and dividing by $p$ is exactly
$$
         K_q(z,w)={\bf1}_{[z]_q=[w]_q}-{1\over p}.
$$
The product $K_s K_\ell$ keeps the two primitive-character subtractions at their actual positions. In particular the terms with both equalities carry $(1-p^{-1})^2$.

**Evaluation of the diagonal.** If $(z\bar w)/(\bar z w)$ is a root of unity it is a Gaussian unit. Its four possible values give $z/w\in\mathbf Q^\times\mu_4$ or $(1+i)\mathbf Q^\times\mu_4$. The latter class has odd $(1+i)$-valuation, whereas both ideals are prime to 2. In the former class there is a unique rationally primitive Gaussian ideal $\mathfrak u$ and there are unique $m,n\ge1$ with $(z)=(m)\mathfrak u,\ (w)=(n)\mathfrak u$. A rationally primitive ideal has no nontrivial positive rational integer divisor. Both labels agree, and $\mathfrak u,m,n$ are prime to $U_-,U_+,U_-$, respectively. The rational principal coefficients of the two Hecke characters are $m\chi_{-4}(m)$ and $n\chi_{-4}(n)$. The primitive angular coefficient is $\Lambda(\mathfrak u)/(N\mathfrak u)^2$. For $\Re t>2$ its unrestricted Dirichlet series over primitive ideals is
$$
 \sum_{\mathfrak u\ {\rm primitive}}^{U_-}
       {\Lambda(\mathfrak u)\over(N\mathfrak u)^t}
 = {L_K^{U_-}(t,\Lambda)\over\zeta^{U_-}(2t-2)}.
$$
Indeed a rational integer $b$ scales the character by $b^2$ and the norm by $b^2$. Since $s,\ell$ are inert, their factors in this last quotient cancel identically.

The double Mellin integral for the diagonal, apart from the factor $4(1-p^{-1})^2$ and the two Mellin measures, has integrand
$$
 \Gamma(x){\Gamma(y)\over y}
 (D/c_+)^x(D/c_-)^y
 L^{U_+}(1+2x,\chi_{-4})L^{U_-}(1+2y,\chi_{-4})\,
 {L_K^{S_-}(2+x+y,\Lambda)\over\zeta^{S_-}(2+2x+2y)}.                  \tag{2}
$$
Start with both real parts positive, then shift them successively to $-\delta$, $0<\delta<1/8$. The zeta denominator and its reciprocal have absolutely convergent products in the whole shift. The angular Hecke series has nontrivial infinity type and is entire. The fixed Hecke and Dirichlet functions have polynomial vertical growth there. The moving factors in the two rational Dirichlet series are $1-\chi_{-4}(q)q^{-1-2x}$ or their $y$ counterparts, uniformly bounded along both lines, with derivative $O(q^{-1+2\delta}\log q)$. Thus after the residues the remaining integrals cost $O_d(D^{-\delta}\log D)$. The simple pole in $x$ and the double pole in $y$ give (1), since deletion of $311$ multiplies the fixed rational value by $312/311$ and deletion of the two moving primes changes its main coefficient by $O_d(X^{-1})$. At $t=2$ the numerator is on the line $\Re s=1$ for the nontrivial unitary Hecke character $\Lambda/N_K$. For completeness put $\lambda=\Lambda/N_K$. For real $v>1$ the common incomplete Euler products satisfy $\zeta_K^{S_-}(v)^3|L_K^{S_-}(v,\lambda)|^4|L_K^{S_-}(v,\lambda^2)|\ge1$ by $3+4\cos t+\cos(2t)\ge0$ at each prime power. Both Hecke functions are holomorphic at one because both infinity types are nontrivial. A zero of the first Hecke function there would make the displayed expression tend to zero, since the zeta function has a simple pole. For real $t>2$, conjugate split factors multiply to a positive real and the inert factors are positive. Continuity therefore gives the asserted positive sign. The old quadratic twists in $\psi_d$ square out away from the old primes, so the angular ratio for the two curves differs only by its specified old Euler deletions.

**A lower bound for the absolute complementary mass.** Choose a positive fixed $c$ with $2c<\eta$ and use the annulus $c\sqrt D<|z|<2c\sqrt D$. Take ideals prime to $S_-$ in this annulus and use the same set for $w$. There are $N\asymp_d D$ such ideals by planar lattice counting modulo the fixed old conductor, with unit associates counted once. Since $s$ and $\ell$ are inert and $|z|<\min(s,\ell)$, all are automatically prime to the moving primes. If $n_v$ counts ideals in a combined label $v\in C_s\times C_\ell$, then $\sum n_v^2\ge N^2/p^2$. The number of rationally proportional ideal pairs is $O_d(D\log(2D))$: for each primitive generator $u$ of length at most $2c\sqrt D$, at most $O(\sqrt D/|u|)$ multiples lie in the annulus, and $\sum_{0<|u|\le 2c\sqrt D}|u|^{-2}\ll\log(2D)$. By the parity argument above this removes every root-of-unity pair. As $D/p^2\gg_\eta X^{2\epsilon}$, for large $X$ at least a fixed multiple of $D^2/p^2$ of the equal-label pairs remain. Each has $K_sK_\ell=(1-p^{-1})^2$, both cutoff weights bounded below by fixed positive constants, and absolute coefficient $1/(|z||w|)\asymp 1/D$. Summation proves the lower bound.

Formula (2) evaluates the contribution before discarding the complex phases. The lower bound in the last paragraph concerns absolute mass and supplies no sign for the complementary sum. The four separate nonzero first moments retain their proved scope. A common nonzero product on this small-prime packet would require control of the signed remainder or an independent arithmetic input.

## Registered inputs and review

The actual full marked prime packet and all four separate means are the [two-small-prime supplement to R57](R57-supplement-two-small-auxiliary-primes-and-four-separate-mixed-moments.md), published in commit `4e2b4bc0c70d8c01b2b4eb4f52601d533dd9ebaf`. The root reread canonical R57 blob `dec8f468111827111bcc1ff55af2aa431a4b76b2` and the complete small-pair proof, including the original character and old Euler conventions. This joint-moment proof was independently read in full by root and global review from author canonical blob `6bdfeb28d5f20da5d7ede31a60e1c4ed6402eaa0`. The lower bound concerns the sum of absolute values of the complementary Gaussian terms, not their signed sum. In particular it does not establish cancellation, a negative joint moment, or any original Sha nonvanishing or finiteness statement.
