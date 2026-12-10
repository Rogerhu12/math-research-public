# R57.444. Three coefficients on the forty maximal classes recover the full quadratic test

Let $p$ be sufficiently large, split in both $K,F$, and put
$w_0=p-1,\ N=2w_0,\ a=a_p(\theta_K(\psi^{N+1}))$.
The coefficient $a$ is a $p$-adic unit by Gaussian ordinarity. Use the primitive integral quaternionic vector $H_g$ of R443 §2 in degree **$N$**, attached to the higher form of weight $N+2=2p$. R441's entire quadratic sum at conductor $p^2$ is recovered, up to an explicit nonzero scalar modulo $p$, by a second difference at the three indices $0,w_0,N$ of this one higher form at maximal CM classes. We need precision at most $p^4$ in the integral coefficients. No conductor-$p$ parent evaluation remains on the right.

## 1. Identifying the second jet at the higher weight

More generally take $n=m(p-1)$ with $1\le m<p$. Use the same construction as R443 with $s=n/2$. The dyadic argument is unchanged, since $4\mid n$. The exact spherical Hecke equation at the varying prime in that integral frame is
$$
    a_p(\theta_K(\psi^{n+1}))\,H_g(v)
             =\sum_{y\in\mathbf P^1(\mathbf F_p)}
                    H_{g h_y}(\operatorname{adj}(h_y)v).             \tag{1}
$$
The local matrices $h_y$ have integral entries of determinant valuation one. In fact undoing the change of frame in R443 gives $D_n(h_y)$ on the right and cancels $p^{n/2}$ from the normalized Hecke eigenvalue against the norm. The definition of $D_n$ gives the adjugate, even when the determinant is $p$ times a unit. Changing $h_y$ by right integral basis change leaves the term invariant.

The left scalar is a unit. Each adjugate has rank one modulo $p$, so every reduced polynomial lies in the span $W_m$ of the $n$-th powers of nonzero linear forms over $\mathbf F_p$. Evaluation on the projective line identifies this space with the sum-zero functions. Indeed the evaluations are $1-1_{\ker L}$ and span that space. The sum of the $p+1$ powers over projective linear forms is zero as a polynomial. The extreme coefficients cancel by the finite-field power sums, and for $0<j<m$
$$
                 \binom{m(p-1)}{j(p-1)}\equiv0\bmod p
$$
by Lucas since the units digits are $p-m,p-j$. Thus the dimension is at most $p$, proving injectivity as well.

Primitivity and this injectivity give a nonzero Iwahori function, with the same away eigensystem modulo $p$ as in R443 since $\psi^{n+1}\equiv\psi$ on prime-to-$p$ ideals at a split place. The rank-one result R443 §1 now gives a single scalar $\alpha_m\in\mathbf F_p^\times$ such that all projective evaluations are $\alpha_m P_g$ of R443 (1). Replacing the $n$-th power of a linear form by its $(p-1)$-st power induces the evaluation isomorphism $W_m\to W_1$. For $m\le p-3$, the ratios of the near-top coefficients at index two agree after binomial normalization:
$$
 \frac{[X^{n-2}Y^2]H_g}{\binom n2}
    \equiv\alpha_m
          \frac{[X^{p-3}Y^2]P_g}{\binom{p-1}2}\pmod p .              \tag{2}
$$
This follows on each power by Fermat, also if one coefficient is zero. Thus we have the needed relation of jets without presupposing a common integral family of quaternionic vectors.

## 2. Centering the child lines in the split frame

Now set $m=2,\ n=N$. Use the notation $b,\mathfrak a_b,\delta$ of R442 and choose a finite idele $g_b$ of $F$ representing $\mathfrak a_b$, with component one at $p$. Use the split basis of $\mathcal O_{F,p}=\mathbf Z_p\oplus\mathbf Z_p$ with the chosen embedding first for all matrices and polynomial coefficients. The notational change from the frame in R442 only applies an integral change of local basis.

Choose $c_b\in1+p\mathbf Z_p$ with
$$
                c_b\equiv1-p L_p(\mathfrak a_b)\pmod{p^2}.
$$
For $t\in\mu_{p-1}$ put $T=c_b t$ and
$$
             h_T=\begin{pmatrix}pT&T\\0&1\end{pmatrix}.
$$
These give the $p-1$ nonhorizontal neighbors, and the index-$p$ child of $g_bh_T$ in direction $(d,1)$ has maximal-coordinate ratio $T(1+pd)$ modulo $p^2$. Its class logarithm is exactly $d\bmod p$ by R442 (2), because the local contribution subtracted there is
$((T(1+pd))^{p-1}-1)/p\equiv L_p(\mathfrak a_b)-d$.
The direction at infinity is the back edge. The two omitted horizontal neighbors are
$h_0=\operatorname{diag}(p,1)$ and $h_\infty=\operatorname{diag}(1,p)$.

Write $H_{g,i}=[X^{N-i}Y^i]H_g$. Define the three scalars, for $i=0,w_0,N$,
$$
 C_{b,i}=\frac{a H_{g_b,i}
             -p^i H_{g_b h_0,i}-p^{N-i}H_{g_b h_\infty,i}}
                  {\binom Ni c_b^i}.                                \tag{3}
$$
The horizontal terms are evaluations on **maximal** CM classes since $h_0,h_\infty$ are in the local torus. They are obtained from the same forty entries by torus translations. Explicitly write the product idele as $\theta g_{b'}u$ with $\theta\in F^\times,\ u\in\widehat{\mathcal O}_F^\times$. Then apply right covariance $D_N(u_p^{-1})$, since the other units act trivially and $\theta$ acts on the left trivially in the integral frame. This is a diagonal operation at the chosen place. The denominators in (3) have valuation zero at the two endpoints and one in the middle by the factorial formula.

## 3. Extracting the actual coefficient

All $C_{b,i}$ are integral. In fact (1) with the horizontal terms removed gives
$$
 C_{b,i}=\sum_{t\in\mu_{p-1}}\sum_{j=0}^i
                (-p)^j\frac{(i)_j}{(N)_j} H_{g_b h_T,j},             \tag{4}
$$
where $(i)_j$ is the falling factorial. Indeed the variables on pullback are $(X-TY,pTY)$, and $T^i=c_b^i$ with $i$ even. The ratio in (4) equals $\binom{N-j}{i-j}/\binom Ni$, so can lose at most one $p$. For $j\le3$ it loses none since $N\equiv-2\bmod p$. Terms of degree at least three therefore vanish modulo $p^3$.

Writing $\Delta_b=C_{b,0}-2C_{b,w_0}+C_{b,N}$, the constant and linear terms in (4) cancel exactly. Thus
$$
  \Delta_b\equiv p^2\frac{2w_0^2}{N(N-1)}
                          \sum_t H_{g_b h_T,2}\pmod{p^3}.
$$
Consequently
$$
 \boxed{\quad
        \sum_b\delta(\mathfrak a_b)\frac{\Delta_b}{p^2}
                \equiv -\alpha_2\frac{w_0^2}{\binom{p-1}2}\,Q_p
                                                   \pmod p .\quad}   \tag{5}
$$
Indeed apply (2) and the child power sum in R443 §3 with the already centered child lines of §2. The coefficient outside $Q_p$ is a unit. The logarithm origin need only be known modulo $p^2$: (4)–(5) apply to every lift. The middle binomial is why the raw precision $p^4$ suffices to form the left side. Equivalently one may choose the common scaling of the primitive higher vector so that $\alpha_2=1$ after reduction.

The forty-point formula removes all evaluations on the growing class set in the final expression. Its coefficient representation and Hecke eigenvalue still vary with $p$. Nonvanishing of (5) at unbounded primes has not been proved.
