# R27 — Every even-digit box of the original two-variable Kronecker matrices

**Status: proved intermediate result, on arbitrarily large unchanged coefficient boxes at each fixed prime. The remaining deep Smith directions are bounded in number; their complete length and a usual-primary-dependent excess remain unproved.**

Use [the critical-exponential lemma](R27-lemma-critical-frobenius-exponential.md), [the original local model R5](R5-inert-kronecker-block-and-its-exact-rank.md), and [the two actual node quadratics R7](R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md). The same original R4 displacement is used only in the last paragraph.

Fix a sufficiently large inert prime $p$, $\lambda=p/(p^2-1)$ and $\pi^{p-1}=-p$. In the preceding critical-exponential identity choose $\xi$ satisfying $(p+1)b_{(p+1)/4}\xi^{p+1}=\pi$, so $v_p(\xi)=\lambda$. Make a finite extension containing $\sqrt\pi$. For every even $h\ge2$ put $N=p^h$ and $s(k)=s_p(k)$. All matrices below have rows and columns $0,\ldots,N-1$. Form the following actual matrix, with nonzero row indices giving precisely the raw original coefficients:
$$
 C_{d;kl}=\xi^{k+l+1}\frac{h_{k,l,d}}{k!l!},\qquad
 D_{kk}=\pi^{s(k)/2},\qquad W_d=D^{-1}C_dD^{-1}.                       \tag{1}
$$
Put $t=\xi/\sqrt\pi$, of valuation $\tau=1/(2(p+1))$. For either actual reference $b=1,3$, $W_b/\xi$ is integral and invertible. Consequently
$$
                v_p\det C_b=N\lambda+Nh/2.                              \tag{2}
$$
In fact the entire multi-set of $p$-normalized Smith exponents of $C_b$ is
$$
         \{\lambda+s(k)/(p-1):0\le k<N\},
 \qquad v_p\det(h_{k,l,b})_{k,l<N}=N(N-1)/(p^2-1)-Nh/2.              \tag{2a}
$$
For either original rank-two marking $d$ the matrix $W_d/(\xi t^2)$ is integral. Its reduction at the maximal ideal has exactly
$$
  \operatorname{corank}\overline{W_d/(\xi t^2)}
       =(2p-1)N/p^2,\qquad
  \operatorname{corank}[\overline{W_{137}/(\xi t^2)},\,
                         \overline{W_{219}/(\xi t^2)}]=4N/p^2.          \tag{3}
$$
This is an all-size characteristic-zero normalization and a residue calculation of the **unfolded original squares**, simultaneously for every even $h$. No finite-field evaluation of a theta function or periodic identification of coefficients is used.

## The matrix of the critical exponential

Write $E(u,z)=\exp(\pi(u^pz+uz^p))$. Each monomial $u^kz^l$ of $E$ has a unique pair $a,b\ge0$ with $k=pa+b$, $l=a+pb$, and coefficient $\pi^{a+b}/(a!b!)$. Otherwise the coefficient is zero. Legendre gives the valuation $(s(a)+s(b))/(p-1)$ and this dominates $\max(s(k),s(l))/(p-1)$. On dividing by both $D$ factors in (1), reduction can be nonzero only if **both** additions $pa+b$, $a+pb$ have no base-$p$ carries. For all $m$,
$$
      \frac{\pi^{m-s(m)}}{m!}\bmod\mathfrak m =1/\prod_i m_i!,
$$
where $m_i$ are the digits. Indeed the units in $m!$ after splitting out the multiples of $p$ give $(-1)^{\lfloor m/p\rfloor}m_0!$ modulo $p$ times the corresponding unit of $\lfloor m/p\rfloor!$, and $\pi^{m-s(m)}=(-p)^{v_p(m!)}$.

Identify the residue coefficient space on $0,\ldots,N-1$ with
$R_h=\kappa[X_0,\ldots,X_{h-1}]/(X_0^p,\ldots,X_{h-1}^p)$ by $e_k\leftrightarrow\prod X_i^{k_i}$. In this basis the reduced normalized $E$ has column $l$
$$
       \prod_{i=0}^{h-1}(X_{i-1}+X_{i+1})^{l_i}/l_i!,
                   \qquad X_{-1}=X_h=0.                                \tag{4}
$$
For each output digit of $l=a+pb$ the split allocates $l_i=a_i+b_{i-1}$ factors. An $a_i$ contributes to $k_{i+1}$ and a $b_{i-1}$ to $k_{i-1}$. The quotient by each $X_i^p$ enforces the other carry restriction, and the two missing endpoint variables disallow indices outside the actual box. Expansion gives exactly the units above. The off-diagonal path matrix $A$ of this substitution has determinant $(-1)^{h/2}$ for even $h$, by expanding at the first endpoint. Hence (4), which is substitution by $A$ times an invertible column diagonal, is an invertible matrix over $\kappa$. This proves integral invertibility before reduction as well.

## A digit-weighted bound for the original overconvergent factors

For a multivariate series write $v_*(f)=\inf(v(f_{i,j})-w(i)-w(j))$ with $w(n)=s(n)/(2(p-1))$. Use series whose weighted coefficients tend to infinity. Digit-sum subadditivity makes this a complete normed algebra and $v_*(fg)\ge v_*(f)+v_*(g)$. Substituting $u+z$ into a one-variable series cannot lower $v_*$, since $v\binom nj=2(w(j)+w(n-j)-w(n))$. Also $v_*(\xi u)=\tau$ and $v_*(\xi(u+z))=\tau$.

In the notation of #53 R8 (4)–(6) and the critical-exponential proof, the sigma logarithm without its unique $W=p+1$ term has weighted valuation strictly greater than $1/(p-1)$. Here are the bounds. With $A_0=v_p(W)$ and $B_0=\max_{4j\le W}v_p(4j-1)$, it suffices to have
$$
            W\lambda-A_0-B_0-w(W)>1/(p-1) .                            \tag{5}
$$
If $A_0=B_0=0$, use $W/(2(p+1))\ge2/(p+1)>1/(p-1)$. If $A_0=0,B_0=1,p<W<2p$, write $W=p+r$; after removing the exception, $r\ge5$ and $s(W)=1+r$. Formula (5) reduces to $p(r-3)>r+1$, valid for $p\ge7$. If $A_0=0,B_0=1,W\ge2p$, use
$W\lambda-w(W)\ge W/(2(p+1))+\lfloor W/p\rfloor/2$. If $A_0>0,B_0\le A_0$, use the same bound with $W\ge4p^{A_0}$ and $A_0+B_0\le2A_0$. If $B_0\ge2$ and $B_0>A_0$, use $W\ge p^{B_0}+1$ and $A_0+B_0\le2B_0-1$. The bound in this last case is at least $(p^{B_0}+1)/(2(p+1))+p^{B_0-1}/2>2B_0-1+1/(p-1)$ for $p\ge7,B_0\ge2$. These bounds tend to infinity, so their strict gap is uniform for fixed $p$.

For $L(y)=\ell(\xi y)/\xi=y(1+K(y))$, its degree-$m$ nonlinear multiplier in $K$, $m+1=4j+1$, has weighted valuation at least $m/(2(p+1))-v_p(m+1)$. For $p\nmid m+1$, $m\ge4$ gives more than $1/(p-1)$. If $v_p(m+1)=1$, then $m+1\ge3p$; for $p\ge11$ the same strict bound holds. If $v_p(m+1)=b\ge2$, $m+1\ge p^b$ suffices. These estimates also tend to infinity. Write $L^{-1}(w)=wV_0(w)$. Fixed-point iteration $V_0=(1+K(wV_0))^{-1}$ gives $v_*(V_0-1)>1/(p-1)$. Indeed replacing a unit $V_0=1+$ strictly small series in $w^n V_0^n$ costs at most $w(n)$, and the difference of any two such substitutions contracts by the strict bound on $K$. After this substitution the error from replacing the leading sigma logarithm term $\kappa(w V_0)^{p+1}$ by $\kappa w^{p+1}$ still has $v_*>1/(p-1)$, since $w(p+1)=1/(p-1)=v\kappa$. Therefore the factor $V$ and its inverse in the critical-exponential proof (5) equal one plus series of strictly positive weighted valuation. For its omitted middle binomials, $2\le i\le p-1$, $v\binom{p+1}i=1$ and $w(i)+w(p+1-i)=(p+1)/(2(p-1))<1$. Their exponential also equals one plus a strictly small series. This proves the same statement for all unmarked sigma factors left after removing $E$.

For the marks take the integral $g_T(t)$ of the critical-exponential proof (6). Put $t_1=\ell^{-1}(\xi(u+z))$, $t_0=\ell^{-1}(\xi z)$. Both have weighted valuation at least $\tau$. Removing the common units $(w/t(w))$ in (6) and using zero mass writes the entire remaining factor of $B_d/\xi$ as
$$
       \text{a unit equal to }1+\text{strictly small}
         \quad\times\quad
       \frac{t_1-t_0}{\xi u}\,
       P_d(t_1,t_0),\qquad
       P_d(T,S)=\sum_P r_P\frac{g_P(T)-g_P(S)}{(T-S)g_P(S)}.          \tag{6}
$$
Here $P$ runs over all original marks and $T,S$ are independent formal variables. The divided difference is integral even if the two arguments coincide. Also $(t_1-t_0)/(\xi u)$ is one plus a strictly small series: its inverse is the divided difference of $L$ at $t_1/\xi,t_0/\xi$, since $L(t_1/\xi)-L(t_0/\xi)=u$. The degree-$m$ divided-difference polynomial has terms with ordinary total degree $m$, each of weighted norm cost at most $m/(2(p-1))$ after substitution, since $(u+z)V_0(u+z)$ and $zV_0(z)$ have that bound on each factor. Its original scalar has valuation at least $m\lambda-v_p(m+1)$, so the same strict estimates for $K$ prove the assertion.

Thus the only weighted initial part of $B_b/\xi$ for a reference $b$ is the unit $f_b(O)$: by (6) it is the constant of $P_b$. For either actual $d$, the ordinary order of $P_d$ is two, by (6), the invertible linear change $(u,z)\mapsto(u+z,z)$, and the true quadratic Taylor term $Q_d(u,z)=h_{2,0,d}u^2/2+h_{1,1,d}uz+h_{0,2,d}z^2/2$ computed in R5/R7. Thus $P_d$ has no degree-zero or degree-one terms. Its integral terms of degree at least three contribute weighted valuation at least $3\tau$. The degree-two term is $\xi^2 Q_d(u,z)$ up to terms of weighted valuation strictly greater than $2\tau$, since $V_0=1+$ strictly small. We obtain
$$
 v_*(B_b/\xi-f_b(O))>0,\qquad
 v_*(B_d/\xi-\xi^2Q_d(u,z))>2\tau.                                  \tag{7}
$$
The two $Q_d$ used here have exactly their original Taylor coefficients, including the same true ratio of the two axes. Their nodes are distinct and they have no common line by R7.

## The genuine leading maps, including both boundary digits

Multiplication by $u^iz^j$ on a consecutive coefficient box is the row shift $S^i$ and the transpose column shift $(S^j)^t$, truncated at the two ends. In midpoint coordinates their integral costs are at most $w(i)$ and $w(j)$, because $s(k+i)-s(k)\le s(i)$. Thus (7) and invertibility of (4) prove (2), using
$2\sum_{k<N}v(D_{kk})=Nh/2$. For the full list in (2a), every minor of size $r$ costs at least $r\lambda$ and the sum of the $r$ smallest row and column diagonal valuations. The reduction (4) preserves total digit degree, and is invertible on every degree separately. Keep all the complete initial degrees and any nonzero minor of the prescribed remaining size in the last degree. On such row and column sets the lower bound is attained. Taking successive differences gives (2a); its raw determinant formula follows from Legendre and (1). For the rank-two curves, after dividing $W_d$ by $\xi t^2$ the strict remainders vanish on reduction. For $0\le i\le2$ the reduced $\pi^{i/2}D^{-1}S^iD$ acts by multiplication by $X_0^i$. Indeed it sends $e_k$ to $e_{k+i}$ precisely when the low digit does not carry, otherwise to zero. The normalized transposed shift sends $e_l$ to $e_{l-j}$ precisely when $l_0\ge j$. Conjugate this latter shift by the unit (4): conjugating first by its column digit-factorials turns the low digit lowering into $\partial_0^j$, and then substitution by the path matrix turns it into $Z^j$, where $Z=\sum_i(A^{-1})_{i0}\partial_i$.

The cofactor at entry $(0,0)$ of $A$ is the determinant of a path on an odd number of vertices and is zero. Hence $Z(X_0)=0$; $Z$ is nonzero since $A$ is invertible. The two operators commute. Choose linear coordinates containing $X_0$ in which $Z$ is a partial derivative in a different coordinate. After reversing the divided-power basis in that coordinate this partial derivative is a single regular multiplication-by-variable Jordan block. Thus $R_h$ is free of rank $p^{h-2}$ as a module over $T=\kappa[X,Y]/(X^p,Y^p)$ with $X=X_0$, $Y=Z$. After the common invertible source change (4) the two maps are precisely multiplication by $Q_d(X,Y)$. For either original node the two different linear factors are independent coordinates and the quotient by their product has dimension $2p-1$. The two quadratics together generate all cubics and span two of the three quadratics, giving quotient dimension four, exactly as in R7. This proves (3).

For the unnormalized integral matrices $C_d$ the $D$ factors in (1) have valuations between zero and $h/2$. Consequently at least $N-(2p-1)N/p^2$ Smith exponents of $C_d$ are at most $h+\lambda+2\tau$; the analogous rank count for the joint matrix is $N-4N/p^2$. For example choose invertible residual pivot rows and columns in the normalized matrix. Its inverse on that square is integral; the two diagonal scalings on that same pivot cost at most $h$, which gives a same-size submatrix with largest exponent within the bound. By the R4 displacement argument, moving to the actual $N$ positive rows and their first-independent columns loses at most $O_d(\sqrt N+1)$ of the individually counted ranks, uniformly in $h$. For a juxtaposition the same deletion argument can be used separately on each column set. This concerns truncated rank, not the valuation of the entire determinant. In particular (3) leaves fewer than $2N/p$ individual directions, and $4N/p^2$ joint directions before the $O(\sqrt N)$ changes, in which Smith depths much larger than $\log_p N$ can lie. No upper bound for the full length in those directions, or bad-dependent quadratic excess, is claimed.
