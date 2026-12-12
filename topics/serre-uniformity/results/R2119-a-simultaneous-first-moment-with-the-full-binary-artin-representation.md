# A simultaneous first moment with the full binary Artin representation

**Theorem (proved).** Let $B/\mathbf Q$ be an $S_3$-extension with imaginary quadratic field $F$, $\rho$ its standard two-dimensional representation, $C$ its Artin conductor and $\chi=\det\rho$. For a prime $p>37$ assume $C\le p^{1/4}$ and one of the following:

* $2$ is unramified in $B$ and inert in $F$,
* inertia at $2$ has order two.

For each even character $\mu$ of $\mathbf F_p^\times$ with $\mu^2\ne1$, use all normalized weight-two newforms $f$ of level $2p$ and character $\mu^2$. Write $\pi=f\otimes\bar\mu$ in unitary normalization. Except for
$$
                          O_\epsilon(C^{2+\epsilon}p^\epsilon)       \tag{1}
$$
indexing characters, at least one of these forms satisfies
$$
                              L(1/2,\pi\times\rho)\ne0.
$$
The implied constant may be ineffective. An effective version has $C^{5/2+\epsilon}$ in place of $C^{2+\epsilon}$. In the second case we can require $\sqrt2\lambda_\pi(2)=1$. All counts are of characters, not Galois orbits.

## 1. Exact local data and the diagonal

By dihedral induction $g$ attached to $\rho$ is a cuspidal holomorphic theta newform of weight one, level $C$ and character $\chi$: the two cubic characters of $B/F$ are inverse, and $\rho$ is odd. Write $b(n)$ for its normalized coefficients. The form $\pi$ has trivial central character, is Steinberg up to unramified twist at two, and has principal-series inertia $\mu,\bar\mu$ at $p$. Write $\delta=\sqrt2\lambda_\pi(2)=\pm1$.

The finite conductor and global sign of the Rankin product are
$$
 \begin{array}{c|cc}
      &\operatorname{cond}&w\\ \hline
    2\text{ unramified, inert in }F&4p^4 C^2&+1\\
    \#I_2=2&2p^4 C^2&\delta .
 \end{array}                                                        \tag{2}
$$
Indeed at infinity one has two weight-two archimedean factors since sign twist fixes that discrete series, giving sign $+1$. At $p$ the two unramified characters from $\rho$ multiply the principal pair, giving total sign $+1$ by the inverse Gauss product and $\chi(p)^2=1$. At other odd primes the unramified pair from $\pi$ has product one, so the local sign is the square of the sign of the self-dual $\rho$, namely $\chi_v(-1)$, and the conductor exponent doubles. In the first case at two the two Steinberg signs multiply to $\chi(2)=-1$. In the second case the decomposition group normalizes a transposition, hence is exactly its order-two group. Then $\rho_2=1\oplus\chi_2$, giving local conductor exponent $1+2v_2(C)$ and sign $-\delta\chi_2(-1)$ by the ramified twist of Steinberg. Use $\prod_{v<\infty}\chi_v(-1)=-1$.

The finite Euler factors give
$$
 L(s,\pi\times\rho)=L^{(2pC)}(2s,\chi)
                     \sum_{n\ge1}\lambda_\pi(n)b(n)n^{-s}.          \tag{3}
$$
Remove all auxiliary Dirichlet factors at primes dividing $2pC$. Away from $2pC$ use the elementary degree-two product identity. At a prime of $C$ outside $2p$, the invariant space for $\rho$ has dimension zero or one and the naive coefficient product is already the tensor Euler factor. In particular when inertia has order three the determinant may be unramified although the tensor Euler factor is one. At $p$ the Euler factor is one. At two tensor the unramified Steinberg parameter with the two characters, retaining only unramified components. In the first case $b(2^{2j})=1$, $b(2^{2j+1})=0$; in the second $b(2^j)=1$.

Use the symmetric approximate functional equation with both gamma factors $\Gamma_{\mathbf C}(s+1/2)$. Explicitly put $M=\sqrt{\operatorname{cond}}$ from (2) and take $V(x)$ given by the inverse Mellin integral on $\Re u=2$ of
$$
   \frac{\Gamma_{\mathbf C}(1+u)^2}{\Gamma_{\mathbf C}(1)^2}
                      e^{u^2}x^{-u}\frac{du}{2\pi i u}.
$$
The central value is $(1+w)$ times the sum over $d\ge1$, $(d,2pC)=1$, $k\ge0$ and $(n,2p)=1$ of
$$
   \frac{\chi(d)}d\, 2^{-k}\delta^k b(2^k)
      \frac{\lambda_\pi(n)b(n)}{\sqrt n}V(2^k n d^2/M).              \tag{4}
$$
This follows by shifting the contour using the functional equation of the cuspidal Rankin convolution. The weight and its fixed logarithmic derivatives decay faster than every power at infinity; at zero $V(x)=1+O(x^{3/4})$ with the same error for positive logarithmic derivatives after removing the constant.

## 2. Old spaces and normalization

Let $\Delta_N(m,n)$ denote the ordinary harmonic Petersson kernel at level $N=p,2p$, nebentypus $\mu^2$, multiplied by $\mu(m)\bar\mu(n)$, for $p\nmid mn$. Thus the diagonal is $\mathbf1_{m=n}$ and newforms contribute
$\overline{\lambda_\pi(m)}\lambda_\pi(n)/(4\pi\langle f,f\rangle_N)$ in the unaveraged Petersson area convention. For odd $n$ the new kernels are exactly
$$
 \begin{aligned}
  \Delta^{\rm new}_{2p}(1,n)
     &=\Delta_{2p}(1,n)-\tfrac12\sum_{j\ge0}2^{-j}
                                     \Delta_p(2^{2j},n),\\
  \Delta^{\rm new}_{2p}(2,n)
     &=\Delta_{2p}(2,n)-\tfrac14\sum_{j\ge0}2^{-j}
                                     \Delta_p(2^{2j+1},n).          \tag{5}
 \end{aligned}
$$
To verify this, the only old level is $p$ by primitivity of $\mu^2$. For a normalized old eigenform $h$ put $x=\bar\mu(2)\lambda_h(2)$. Relative to its level-$p$ norm the Gram matrix of $h(z),2\mu(2)h(2z)$ at level $2p$ has diagonal $3$ and off-diagonal $\sqrt2x$ by the trace down (the sum of the three degree-two translates with the nebentypus factor gives the Hecke operator). The twisted coefficient rows at $1,2,n$ are $(1,0),(x,\sqrt2),(\bar\mu(n)\lambda_h(n),0)$ respectively for odd $n$ in the third row. Inverting the matrix gives factors $3/(9-2x^2)$ and $x/(9-2x^2)$. With $U_j=\bar\mu(2)^j\lambda_h(2^j)$ the generating series is $(1-xt+t^2)^{-1}$. Taking even and odd parts at $t=1/\sqrt2$ gives precisely the two series in (5); $|U_j|\le j+1$.

In the first case of (2), only even $k$ occur in (4), and $1+w=2$. In the second, $(1+\delta)\delta^k=1+\delta$ for every $k$, so the kernel is $\Delta^{\rm new}(1,n)+\sqrt2\Delta^{\rm new}(2,n)$. In (5) only $n=1$ contributes to the diagonal and its coefficient in the first kernel is $1/2$. Thus the respective diagonal main terms for the harmonic sums of central values are
$$
                  \tfrac43 L^{(2pC)}(1,\chi),\qquad
                           L^{(2pC)}(1,\chi).                        \tag{6}
$$
The error from replacing $V$ by one in the diagonal is $O(\tau(2C)\sqrt C\log(2C)/\sqrt M)$ by partial summation. Indeed the restricted sums of $\chi(d)$ are $O(\tau(2C)\sqrt C\log(2C))$ by Pólya–Vinogradov and inclusion-exclusion over $2pC$. The total variation, including endpoints, of $(V((d/Y)^2)-1)/d$ for $d\ge1$ is $O(1/Y)$ by the stated derivative bounds. Use $Y=\sqrt{M/2^k}$ and sum the resulting geometric series. The error is $o(L(1,\chi))$ even with the elementary $L(1,\chi)\gg C^{-1/2}$. The two main terms are positive and bounded below by $\gg_\epsilon C^{-\epsilon}L(1,\chi)$ by the elementary product bound over primes dividing $2pC$.

## 3. An additive bound with explicit dependence on the binary field

For the Petersson norm of $g$ at level $C$ one has
$$
      \sup_{z=x+iy} y^{1/2}|g(z)|\ll\|g\|,
          \qquad \|g\|^2\ll_\epsilon C^{1+\epsilon} L(1,\chi).      \tag{7}
$$
Here is a verification of uniformity. Move the point to the standard full-group domain and slash the form accordingly. At infinity use the resulting cusp width $w$ and frequencies $\nu/w$, $\nu>0$ integral or half-integral since the multiplier is a sign. On the strip $0\le x<w$, $y\ge1/4$ the overlap on the transformed modular curve is bounded absolutely: for a fixed point the possible primitive bottom rows satisfy $|cz+d|^2\le4y$ and there are boundedly many (if $c\ne0$ then $y\le4$); the top rows differ by width translations. Parseval therefore bounds
$$
  w\sum_{\nu>0}|a_\nu|^2 E_1(\pi\nu/w)\ll\|g\|^2,\qquad
                        E_1(t)=\int_t^\infty e^{-u}du/u.
$$
For $y\ge\sqrt3/2$, Cauchy gives $|g|^2\ll\|g\|^2/y$ in the slashed coordinate using $E_1(t)\gg e^{-t}/(1+t)$ and the geometric series. For the second estimate unfold the level-$C$ Eisenstein series at infinity against $y|g|^2$. Its residue is the reciprocal volume. At real $s>1$ the series $\sum |b(n)|^2 n^{-s}$ is bounded above by $\zeta(s)L(s,\chi)L(s,\rho)$ from $\rho\otimes\rho=1+\chi+\rho$. At unramified primes the omitted local factor is $\zeta_v(2s)$; at ramified primes with a fixed line the decomposition group is generated by a transposition and the claimed inequality follows from the two trivial factors of the tensor square. When no line is fixed the left local factor is one and the right is at least one, since the tensor square contains the trivial representation and the other invariant factors here come from $\chi$ alone. Taking residues and using the degree-two convexity bound $L(1,\rho)\ll_\epsilon C^\epsilon$ and the volume $O_\epsilon(C^{1+\epsilon})$ gives (7).

For a smooth function $W$ supported on a fixed compact subinterval of the positive line and $N\ge1$, (7) gives
$$
 \left|\sum_{n\ge1} b(n)e^{2\pi i n\theta} W(n/N)\right|
   \ll \sqrt N\|g\|\,\|\widehat{e^{2\pi x}W(x)}\|_1                \tag{8}
$$
by Fourier inversion on the horizontal line of height $1/N$, uniformly in real $\theta$. Restriction to odd $n$ is harmless by an additive shift. For a fixed smooth dyadic partition, let $W$ include
$$
                 x^{-1/2}V(2^kNd^2 x/M) J_1(z\sqrt x).
$$
The Fourier norm in (8) is
$$
         \ll_A (1+2^kNd^2/M)^{-A}\min(z,1).                         \tag{9}
$$
For $z\le1$ this is immediate by smoothness. For $z\ge1$ the $L^2$ norms of the weight and its first derivative are respectively $O(z^{-1/2})$ and $O(z^{1/2})$ times the stated decay by the Bessel estimates. Split the Fourier integral at frequency $z$ and apply Cauchy with Plancherel on each part.

## 4. Angular averaging before summing moduli

Take a term of (5) with $m$ equal to $1,2$ or the displayed old index. On applying Petersson its off-diagonal uses moduli $c$ divisible by the indicated level and the kernel
$$
     \frac1c \sum_{x\bmod c}^*\mu(mx^2/n)e_c(mx+n/x)
                   J_1(4\pi\sqrt{mn}/c),\qquad e_c(t)=e^{2\pi i t/c},
$$
up to a fixed constant. This is the same nebentypus convention as in [the quadratic angular calculation](R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md). Put $n\asymp N$ and $z=4\pi\sqrt{mN}/c$.

For $c=pr$ with $p\nmid r$, the normalized $p$-matrix in the variable $n\bmod p$ is
$$
             K_\mu(n)=p^{-1/2}\sum_{x\bmod p}^*
                            \mu(mx^2/n)e_p((mx+n/x)/r).
$$
For arbitrary $a_n$ on $\mathbf F_p^\times$,
$$
             \frac1{p-1}\sum_\mu\left|\sum_n a_n K_\mu(n)\right|^2
                        \ll\sum_n |a_n|^2 .                         \tag{10}
$$
Indeed apply multiplicative Parseval in $v=mx^2/n$. For each of two square classes write $n/m=\Delta u^2$ and $v=\Delta w^2$ with one representative of each pair of roots. The two solutions are $x=\pm\Delta uw$ and their phases are $\pm m u(\Delta w+1/w)/r$. This is a restriction of the normalized additive Fourier matrix with output frequencies of multiplicity at most two per sign. This proves (10) with an absolute constant.

Open the $r$-part into at most $r$ additive twists. For each, group the odd sum of $b(n)W(n/N)/\sqrt N$ with this additive twist by residue modulo $p$. Its residue vector has $\ell^2$ norm at most
$$
                     O_A\big(\|g\| (1+2^kNd^2/M)^{-A}\min(z,1)\big)
$$
by additive Parseval and (8)–(9); dropping the zero residue can only decrease the norm. Apply (10). Including $\sqrt p/c$ and the $r$ terms, the root mean square over characters at this modulus is bounded by the last display divided by $\sqrt p$. Restriction to the required characters in a sum of squares preserves this upper bound when normalized by $p-1$.

When $p^2\mid c$, open all $c$ terms. Expand $\bar\mu(n)$ (extended by zero) additively modulo $p$ with coefficient $\ell^1$ norm at most $\sqrt p$ by Parseval. Equations (8)–(9) give the same bound multiplied by $\sqrt p$ instead of divided by it. The modulus spacing compensates exactly: for either family using $\min(z,1)\le z$, the root mean square after summing $c\le p^{24}$ is
$$
         \ll_A \|g\|\,\frac{\sqrt{mN}}{p^{3/2}}\log(2p)
                                     (1+2^kNd^2/M)^{-A}.             \tag{11}
$$

## 5. Truncations and conclusion

Cut (4) at $2^k n d^2\le p^3$, using a smooth cutoff if needed. The omitted tail is smaller than any fixed negative power by rapid decay, $M\ll p^{9/4}$, the divisor bounds on the coefficients and bounded harmonic mass. For the latter one can use the diagonal Petersson estimate at $1,1$ with trivial bound on the $p$-part and ordinary Weil elsewhere. Truncate (5) at $2^j\le p^3$. The omitted kernel is $O(p^{-3}\log(2p)\tau(n))$ by the old eigenvalue bounds and the same mass estimate, so its total effect is $O(p^{-3/2+o(1)})$. For the retained $m\le 2p^6$ the Petersson tail $c>p^{24}$ is negligible as well. Indeed write $c=p^b s$ with $(s,p)=1$; bound its Kloosterman sum by $p^b\tau(s)\sqrt{ms}$ and the Bessel factor by $O(\sqrt{mn}/c)$. Including the factor $1/\sqrt n$ and summing gives at most
$$
        p^{o(1)} m p^3
                \sum_{b\ge1}p^{-b}\!\sum_{s>p^{24-b}}\tau(s)s^{-3/2}
                                    \ll p^{-3+o(1)}
$$
per index; the dyadic and old weights are summable up to logarithms.

Now sum (11) by the triangle inequality for root mean squares. The factor $\sqrt m$ is cancelled up to an absolute constant by $2^{-j}$ for each old term. The dyadic $N$ sum contributes $\ll\sqrt M/(2^{k/2}d)$, and the remaining $d,k$ sums converge with the weights in (4). The total root mean square of the off-diagonal is
$$
   \ll \|g\|\frac{\sqrt M}{p^{3/2}}\log^2(2p)+O(p^{-1})
   \ll_\epsilon C^{1+\epsilon}\sqrt{L(1,\chi)}\,p^{-1/2}\log^2(2p)
                  +O(p^{-1}).                                      \tag{12}
$$
At a character with all central values zero this error has magnitude $\gg_\epsilon C^{-\epsilon}L(1,\chi)$ by (6). Squaring and multiplying by $p-1$ gives at most $O_\epsilon(C^{2+\epsilon}p^\epsilon/L(1,\chi))$ such characters. The class number lower bound and Siegel's lower bound give the two assertions. No estimate on a conjugated residual Fourier coefficient is used in this analytic theorem.
