# R1471 — 真实实圆分端点高度与两项原系数的分母

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-heights-at-the-real-cyclotomic-endpoints-of-the-marked-hamilton-product.md)。以下保留全部证明正文。

# Heights at the real cyclotomic endpoints of the marked Hamilton product

Let $K=\mathbf Q(\sqrt{-3})$. At a good prime $p_0$ inert in $K$, take $N=p_0^{2m}$, $m\ge1$. Use the complete primitive Hurwitz shell $\mathcal P_N$ and the integer coefficient $W(\beta)$ of the original Hamilton toric vector for $E_{225}$ with reference $E_{400}$. For $\beta=x+b y$, $b^2=-2$, the rational function in the marked coordinate is
$$
 F_N(T)=\prod_{\beta\in\mathcal P_N}
 \left(\frac{xT-2\bar y}{yT+\bar x}\right)^{W(\beta)} .
$$
All twenty-four generators per right ideal occur. Choose a prime $q\equiv3\bmod4$, put $L_q=\mathbf Q(\zeta_q+\zeta_q^{-1})$, and write $\tau_j=3+\zeta_q^j+\zeta_q^{-j}$. Let $\mathcal S_q$ consist of rational primes splitting in $K$ and congruent to $1$ or $-1$ modulo $q$. Write $h$ for the absolute logarithmic Weil height, $D=\deg F_N$, and $h_{\mathcal S_q}^-(z)$ for the normalized sum of $\log^+|z|_v$ over finite places above $\mathcal S_q$. For any constant extensions in this definition the local-degree weights are divided by the global degree.

For $q>1300N^2+2$ and $q\nmid j$ we prove
$$
 h_{\mathcal S_q}^-(F_N(\tau_j))=h(F_N(\tau_j))
 \ \ge\ \left(\tfrac12\log\frac{3+\sqrt5}{2}-C N/q\right)D          \tag{1}
$$
with an absolute constant $C$. There is an exact limiting formula at each fixed $N$. Applied to the two-variable Frobenius series, (1) lower-bounds the actual combined denominator heights of its two coefficients of indices $N$ and $N/p_0$. Both statements use the individual value in $KL_q$, before taking a field norm. In particular increasing the degree of $L_q$ gives no factor $1/[L_q:\mathbf Q]$ in the normalized denominator cost in (1).

## Reduction of the numerator and denominator

The marked Hecke construction gives $F_N(-2/T)=F_N(T)$ and $\bar F_N(T)F_N(T)=1$, and $F_N$ is finite and nonzero at $0$ and $\infty$. To recall the first identity, $b\beta b^{-1}$ preserves the order and the primitive norm shell, sends $W$ to $-W$, and $bT=-2/T$. Reindexing the product gives the stated equality since $\sum W=0$. Thus the involution $T\mapsto-2/T$ preserves the pole divisor, including multiplicities. At every real point the second identity excludes a pole or zero by taking orders, and gives absolute value one. The ingredients here are the fixed original weight and the true normalizer action. [Marked rational Hecke construction, equations (1)–(4)](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md)

Write $F_N=A/B$ in relatively prime polynomials over $K$, scaled together to integral coefficients with joint content one. This is possible because $\mathcal O_K$ is principal. The nonzero constant value at infinity gives $\deg A=\deg B=D$. Every root and pole is in $K$. The lattice satisfies $3x,3y\in\mathcal O_K$, since $\sqrt{-3}\mathcal H\subset\mathcal O_K+b\mathcal O_K$. Before extracting contents, all four entries of a linear factor have complex absolute value at most $B_N=3\sqrt{2N}$ by $Nx+2Ny=N$, where the norm in the latter equation is the field norm on each coordinate. Divide each coefficient pair by its gcd. Its absolute value decreases or stays unchanged because every nonzero Eisenstein integer has absolute value at least one. Cancelling equal primitive linear factors up to units leaves the primitive factors of $A,B$ with this same bound. The remaining scalar factors can involve only primes dividing the discarded contents, hence rational primes at most $B_N^2$. Joint primitivity prevents both resulting scalar contents from vanishing at a single prime. A unit multiplying either primitive factor keeps the bounds.

Suppose a finite prime of $KL_q$ divides both $A(\tau_j)$ and $B(\tau_j)$. If a scalar content vanishes, its rational prime $r$ is at most $B_N^2$, and a primitive linear factor on the other side must vanish. In the remaining case there is a pair of primitive linear factors, one from each side, vanishing at the same point in the residue field. Their determinant is nonzero over $K$, their coefficients have absolute values at most $B_N$, and its norm is at most $(2B_N^2)^2=1296N^2$. Thus $r\le1296N^2$. In both cases the residue of $\tau_j$ lies in the residue field of $K$ at $r$: a primitive coefficient pair cannot vanish identically, and a nonzero constant affine reduction has no finite root. This residue also lies in a field of odd degree over $\mathbf F_r$, since $[L_q:\mathbf Q]=(q-1)/2$ is odd. It consequently lies in $\mathbf F_r$. The inequality on $q$ gives $r\ne q$. Now $\zeta_q^j$ has exact residual order $q$, and is one of the two roots of $Z^2+(3-\tau_j)Z+1$ there. Frobenius either fixes it or sends it to its inverse. Hence $q\mid r-1$ or $q\mid r+1$, contrary to $q>1296N^2+1$. This proves
$$
             (A(\tau_j),B(\tau_j))=\mathcal O_{KL_q}.                 \tag{2}
$$

We also locate the prime divisors at which a single side can vanish. Conjugation in $KL_q/L_q$ inverts $F_N(\tau_j)$. Above a rational prime nonsplit in $K$ every prime of $L_q$ remains nonsplit in $KL_q$ since its local degree is odd, so the value has valuation zero there. At a split prime $r$, one has $r\ne 2,3,p_0$. In either embedding $K\hookrightarrow\mathbf Q_r$ each quaternion matrix has integral coefficients and determinant $N$ a unit. If the residue of $\tau_j$ is outside $\mathbf F_r$, neither of its two nonzero rows vanishes on $(\tau_j,1)$, and the entire value is a unit. For $r\ne q$ a residue in $\mathbf F_r$ again forces $r\equiv\pm1\bmod q$. At $q$ the residue of $\tau_j$ is $5$. No remaining linear factor $aT+b'$ vanishes at $5$ in characteristic zero by the absence of real roots and poles, and $|5a+b'|^2\le36 B_N^2$. No scalar content can have a factor $q>B_N^2$. Thus no prime over $q$ divides either side. This proves that the finite divisor of $F_N(\tau_j)$ lies entirely above $\mathcal S_q$. The first equality of (1) now follows from its absolute value one at every archimedean place.

## The interval and the pole divisor

At every real embedding of $L_q$, $|A(\tau_j)|=|B(\tau_j)|$. Compute the projective height from $[A(\tau_j):B(\tau_j)]$. Equation (2) removes all the finite common-content terms. Complex conjugation of the chosen $K$ embedding does not change either absolute value at a real argument. Thus for every admissible $j$ the exact answer is
$$
   h(F_N(\tau_j))=\frac1{q-1}\sum_{k=1}^{q-1}
                   \log|B(3+2\cos(2\pi k/q))|.                       \tag{3}
$$
For a pole $z$ set
$$
 g(z)=\frac1{2\pi}\int_0^{2\pi}\log|z-3-2\cos\theta|\,d\theta .
$$
The two roots of $u+u^{-1}=z-3$ are reciprocals. Factoring on the circle and integrating the logarithm gives $g(z)=\log|\rho|$, where $\rho$ is the root of larger modulus. Indeed $\int\log|e^{i\theta}-\rho|\,d\theta/(2\pi)=\log^+|\rho|$, by the logarithm series inside the circle and inversion outside it. Neither root is on the circle for our nonreal $z$. In particular $g\ge0$. For $\Re z\le0$ one has $3\le|\Re(z-3)|\le|\rho|+|\rho|^{-1}$, so $g(z)\ge\log((3+\sqrt5)/2)$. The numbers $z$ and $-2/z$ have real parts of opposite sign or both zero. Their pole multiplicities agree. This proves
$$
 \log|\operatorname{lc} B|+\sum_{B(z)=0}g(z)
 \ \ge\ \tfrac12D\log((3+\sqrt5)/2).                                \tag{4}
$$
Roots are counted with multiplicity and the leading coefficient is a nonzero Eisenstein integer. Fixed points of the involution are purely imaginary and satisfy the stronger individual bound.

For a nonreal reduced root $z=u/v$, $u,v\in\mathcal O_K$, the primitive linear-factor bounds above give $|v|\le B_N$, $|u|\le B_N$. Since $u\bar v$ is an Eisenstein integer with nonzero imaginary part,
$$
  |\Im z|\ge\frac{\sqrt3}{2B_N^2},\qquad |z|\le B_N .
$$
The functions $\log|3+2\cos\theta-z|$ are consequently Lipschitz with constant $O(N)$, and their absolute values are $O(\log(2N))$ uniformly. On a full $q$-point mesh the Riemann-sum error is $O(N/q)$. Removing the term at $\theta=0$ and normalizing to $q-1$ terms adds $O(\log(2N)/q)$. Equation (3) therefore differs from the left side of (4) by $O(DN/q)$. This proves (1) and the limit
$$
 \lim_{\substack{q\to\infty\\q\equiv3\bmod4}}h(F_N(\tau_1))
       =\log|\operatorname{lc} B|+\sum_{B(z)=0}g(z)                   \tag{5}
$$
for fixed $N$. These estimates do not involve the heights of the coefficients of the expanded norm polynomial.

## Two coefficients of the absolute Frobenius lift

Use the rational-function version of the Hamilton dilogarithm coefficients. For $(n,30)=1$ form $H_n(T)$ by applying the multiplicative shifts $\prod_{r\ {\rm split},\,r^2\mid n}(1-s_rE_r^{-1}+E_r^{-2})$ to $F_n(T)$, where $s_r$ is the actual sum of the two toric phases. Set $e_n=\prod_{r\mid n}(r^2-1)$ over distinct primes, and
$$
 \begin{split}
 t_n(T)&=2-H_n(T)^{e_n}-H_n(T)^{-e_n},\\
 u_n(T)&=\frac{\operatorname{rad}(n)^4 O_-(n)^2t_n(T)}
                   {(n^2+T^2+1)^8},\qquad
 d_n(T)=\frac1{n^2}\sum_{h\mid n}u_h(T).
 \end{split}
$$
Here $O_-(n)$ is the product of the full prime powers at inert primes of odd exponent. Put $u_n=0$ at the excluded indices. The absolute lift uses $d_n(3+Z^n+Z^{-n})X^n$, so that the same input appears at $np$ with $Z$ and at $n$ with $Z^p$. After $Z=\zeta_q$ its actual coefficient is $D_n=d_n(\tau_n)$. All quantities are evaluated at finite real inputs and the indicated denominator is positive there. [Hamilton logarithm and Frobenius criterion](../notes/2026-12-09-the-ordinary-hamilton-logarithm-from-a-second-endpoint-and-a-rational-frobenius-test-at-both-reduction-types.md)

On the pure tower $N=p_0^{2m}$, no split shift is present, $H_N=F_N$, $O_-(N)=1$, and $e_N=p_0^2-1$. At a finite place where $\log|F_N(\tau_N)|_v\ne0$, exactly one of $F_N^{e_N}$ and $F_N^{-e_N}$ has absolute value greater than one. If $F_N$ is a unit there, $t_N$ is integral. The normalized sum of the absolute logarithms of $F_N$ at all finite places is $2h(F_N)$ by the product formula and the archimedean absolute values one. As (1) places this whole divisor above $\mathcal S_q$, we obtain
$$
 h_{\mathcal S_q}^-(t_N(\tau_N))=2e_N h(F_N(\tau_N)),\qquad
 h_{\mathcal S_q}^-(u_N(\tau_N))\ge2e_N h(F_N(\tau_N)).              \tag{6}
$$
Indeed $p_0$ is a unit at every prime of $\mathcal S_q$, and division by the eighth power of an algebraic integer cannot reduce a pre-existing denominator there.

Divisor inversion at the two consecutive prime powers reads
$$
        u_N(\tau_N)=N^2D_N-(N/p_0)^2d_{N/p_0}(\tau_N).
$$
The second value is the Galois conjugate of $D_{N/p_0}$ by $\zeta_q\mapsto\zeta_q^{p_0}$, extended identically on $K$ since $[L_q:\mathbf Q]$ is odd. The set of places over $\mathcal S_q$ is invariant. The ultrametric inequality place by place in the last display and (6) give the denominator bound on the actual coefficients
$$
 h_{\mathcal S_q}^-(D_N)+h_{\mathcal S_q}^-(D_{N/p_0})
 \ \ge\ 2(p_0^2-1)\left(\tfrac12\log\frac{3+\sqrt5}{2}-CN/q\right)D. \tag{7}
$$
This applies simultaneously to every pure index in the indicated low-index window. For each nonconstant shell in the window, taking $q$ sufficiently large gives a nonintegral coefficient in this specified pair at a completely splitting prime. The archimedean polynomial decay of the series and the degree of the real cyclotomic field are both compatible with (7). Passing to the norm of $F_N(\tau_j)$ over $K$ can introduce cancellation between different primes over one rational prime. The estimate in (7) concerns the coefficients obtained without that norm. It neither bounds their full local radii for a fixed $q$ nor decides the original Hamilton logarithm.
