# Sharp complex size of the same rational near-principal minors

Keep the original rational variable $v=-4t^3/27$. The complete first Euler primitive, the sixth ordinary-sign primitive, and the single even Euler kernel have already been proved holomorphic off $[1,\infty)$, with a nonzero real-analytic jump on the cut, finitely many sign changes, and moderate endpoint growth. See [the first-primitive proof](2026-12-09-nonzero-near-principal-minors-of-the-complete-original-euler-primitive.md), [the sixth-step pole-lattice proof](2026-12-09-a-quadratic-saving-in-the-denominator-lattice-of-fixed-near-principal-hankel-minors-of-the-ordinary-marked-primitive.md), and [the single even kernel](2026-12-09-one-fixed-even-euler-operator-detects-the-pole-lattice-change-at-both-reductions.md).

Those results produce a fixed row excess and an upper bound on the actual rational minors. Here we supply the matching quadratic lower bound for a choice of those same minors. In particular their common leading complex size can be cancelled in ratios without replacing a rational determinant by a real-weighted one. No arithmetic estimate for a quotient of determinants is asserted.

## A moment lemma with a fixed row excess

Let $f(v)=\sum_{j\ge0}a_jv^j\in\mathbf Q[[v]]$ be one of the functions just specified, and write $\ell(x^j)=a_j$. The contour proof in the cited sources supplies a real polynomial $g$, of some fixed degree $d$, for which
\[
 \ell(gP)=\int_0^1 P(x)w(x)\,dx
 \qquad(P\in\mathbf R[x]).
 \tag{1}
\]
Here $w$ is nonnegative and integrable. On $(0,1)$ it is real analytic, nonzero as a function, and has only finitely many zeros on any compact subinterval. The fixed powers in $g$ suppress all endpoint circles and polynomial terms. The sign-changing factors make the density nonnegative. Real analyticity and the nonidentity of the original jump show that its support is the whole interval; it cannot vanish on any open subinterval.

For each $m$ put
\[
 \Delta_m=\max_{\substack{I\subset\{0,\ldots,m+d-1\}\\|I|=m}}
       \left|\det(a_{i+j})_{i\in I,\ 0\le j<m}\right|,
\]
where the row indices in $I$ are increasingly ordered. Then
\[
                   \lim_{m\to\infty}\frac{\log\Delta_m}{m^2}
                                  =-\log4.                         \tag{2}
\]
In particular the maximizing minor is nonzero for every $m$. It is an actual rational minor selected from the original coefficients. The polynomial $g$ is used only to bound these minors and does not occur in their entries.

The upper bound in (2) is exactly the uniform same-minor conformal estimate already proved in the cited sources: for every $R<4$ all these minors satisfy
\[
 \log|\det(a_{i+j})_{i\in I,\,0\le j<m}|
           \le -(\log R)m^2+o_{R,d}(m^2).
\]
The fixed row excess changes only the lower-order term. Letting $R$ increase to four gives the required limit superior.

## An elementary lower bound for the positive determinant

Write $\nu_j=\ell(gx^j)$ and $D_m=\det(\nu_{i+j})_{0\le i,j<m}$. Expansion of the determinant under the integral, followed by symmetrization, gives
\[
 D_m=\frac1{m!}\int_{[0,1]^m}
       \prod_{i<j}(x_i-x_j)^2\,\prod_i w(x_i)\,dx_1\cdots dx_m.
 \tag{3}
\]
This identity follows by expanding both Vandermonde determinants: integration multiplies their entries into the moments, and the $m!$ equal permutation terms recover the determinant. Every integrand on the right is nonnegative.

Fix $0<\eta<1/2$ and put $L=1-2\eta$. On the compact interval $[\eta,1-\eta]$, the zero set of $w$ is finite, each zero has finite order, and the remaining factor is bounded below. Thus there are constants $c_\eta>0$ and an integer $K_\eta\ge0$ such that
\[
 w(x)\ge c_\eta\min(1,\operatorname{dist}(x,Z_\eta))^{K_\eta},
 \tag{4}
\]
with the zero-free case interpreted as a positive constant lower bound.

Choose the $m$ shifted Chebyshev roots in this interval. For the roots in $[0,1]$, their squared Vandermonde product is
\[
              m^m\,2^{-2m^2+3m-1}.
 \tag{5}
\]
Indeed the monic polynomial is $2^{1-2m}T_m(2x-1)$. Multiplying the absolute derivatives at its roots gives (5), using
$\prod_{j=1}^m\sin((2j-1)\pi/(2m))=2^{1-m}$; this last identity follows by evaluating the two endpoint products of the same monic polynomial. Rescaling the interval multiplies (5) by $L^{m(m-1)}$.

Perturb each node by at most $C_\eta m^{-5}$ so that its distance from every point of $Z_\eta$ is at least $2m^{-5}$. Such a choice exists: in an interval of length a fixed multiple of $m^{-5}$ only a fixed finite number of forbidden subintervals must be avoided. For all large $m$ these intervals remain inside $[\eta,1-\eta]$, since the first endpoint distance and the smallest spacing of the Chebyshev roots are of order $m^{-2}$. The perturbations therefore preserve distinctness. Take a box of radius at most $m^{-5}/4$ around each new node.

On these $m$ boxes, (4) gives $w(x_i)\ge c'_\eta m^{-5K_\eta}$. All pairwise distances differ from the original distances by a relative $O_\eta(m^{-3})$, since the original minimum distance is bounded below by a fixed multiple of $m^{-2}$. The logarithm of the entire squared Vandermonde consequently differs from that of (5), with the interval factor included, by at most $O_\eta(1)$ for large $m$. The boxes have product volume bounded below by a fixed constant to the power $m$ times $m^{-5m}$. Restricting (3) to their product proves
\[
              \log D_m\ge m^2\log(L/4)-O_\eta(m\log(m+1)).
 \tag{6}
\]
The factor $m!$, the $m^m$ in (5), and the weight lower bounds all enter the stated error. Since $\eta$ was any fixed positive number,
\[
                       \liminf_{m\to\infty}\frac{\log D_m}{m^2}
                                      \ge-\log4.                   \tag{7}
\]
No assertion about a positive lower bound for $w$ at either endpoint is needed.

## Transfer back to the original rational matrix

Write $g=\sum_{k=0}^d g_kx^k$. Let $H$ be the $(m+d)$ by $m$ matrix with entries $a_{i+j}$ and let
\[
 G_{i,k}=g_{k-i},\qquad 0\le i<m,\quad 0\le k<m+d,
\]
where coefficients outside $0,\ldots,d$ are zero. Then $GH=(\nu_{i+j})$. Cauchy–Binet gives
\[
 D_m=\sum_{|I|=m}\det G_I\,\det H_I .
\]
Every row of $G_I$ has Euclidean norm at most
$C_g=\max(1,(\sum|g_k|^2)^{1/2})$. Hadamard's inequality therefore bounds
$|\det G_I|\le C_g^m$. There are $\binom{m+d}{d}$ terms. As $D_m>0$,
\[
       \Delta_m\ge
        \frac{D_m}{\binom{m+d}{d}C_g^m}.
 \tag{8}
\]
Combining (7) and (8) gives the lower bound in (2), completing its proof.

This argument also permits a deterministic selection, for example the lexicographically first set attaining the maximum. The selected rational matrix is fixed before any study prime is considered. The pole-lattice estimates already established for every row set in this window therefore continue to apply to it at every prime.

## Comparison of the original kernels

Apply (2) separately to any two of the cited kernels, allowing their fixed row excesses to differ, and choose maximizing nonzero minors $D_m^{(1)},D_m^{(2)}$ of the same size. Then
\[
     \log|D_m^{(1)}|=-\log4\,m^2+o(m^2),\qquad
     \log\left|\frac{D_m^{(1)}}{D_m^{(2)}}\right|=o(m^2).
 \tag{9}
\]
Any fixed nonzero rational normalization of a kernel only contributes $O(m)$ to these statements. The numerator and denominator in (9) are actual rational numbers.

For the single even kernel, the conditional saving of $(3+o(1))m^2$ in the ordinary and inert prime band is consequently realized on determinants with this sharp complex size. For comparisons with a lower Euler step, (9) removes the common quadratic archimedean term. Arithmetic denominators of the ratio still involve the *positive* Smith factors of its denominator matrix. The known bounds on negative elementary divisors alone do not control those factors. Thus (9) is a quantitative analytic input to such a comparison, not a product-formula contradiction or a proof of infinitely many finite usual primary groups.
