# R1439 — 原Hamilton导数的全深范数一乘积与同号整除

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md)。以下保留全部证明正文。

# Global norm-one products for every depth of the principal Hamilton derivative

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$. Use the original Hamilton vector $f$ in the transfer of $\mathrm{AI}_K\theta_{300}$ with full toric character $\Omega=\theta_{225}/\theta_{300}$, for the ordered primitive pair $E_{225},E_{400}$. Choose $b=i-j$ in the Hamilton algebra $\mathcal B=K+bK$, with $b^2=-2$ and $ba=\bar a b$. Let $\mathcal H$ be the Hurwitz maximal order. For a good inert prime $p$, denote the original logarithmic integral, with the counting and sign conventions of (3) and (4) in [the Hamilton comparison](../notes/2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md), by $A_p$. Thus the angular test there is $\log_p(t/\bar t)$ and $\alpha_p^2=-p$. We keep a single choice of the vector $f$ over all good primes.

We give algebraic numbers in $K$ whose congruences at the full powers of study primes are equivalent to the exact vanishing $A_p=0$. Different study primes can use the same algebraic number. The only denominators of its rational trace invariant are split rational primes. We determine these denominators as signed sums of four explicit local valuation tests. A loss in controlling the absolute values of those sums remains.

## The one rational coordinate

The system of all good Hecke eigenvalues here is rational, since the transfer is for the rational elliptic curve $E_{300}$. The old character $\Omega$ takes values in $\mu_6\subset K$. On the finite quaternionic class set, choose a fixed sufficiently small open level at the old places. The equations for the Hecke eigenspace and the full compact toric lines are defined over $K$. For these equations one may pass to the intersection of the conjugates of a level subgroup under the relevant compact torus modulo center. There are finitely many conjugates. There is a unique common line after imposing the spherical conditions at the good places and the trivial weight at infinity, by multiplicity one and the local toric line computations. Thus $f$ can be taken over $K$. As usual these equations can be imposed after scalar extension on the finite dimensional space, so even imposing all good Hecke operators does not introduce a field extension.

Right translation by $b$ at the old places carries this vector to $c\bar f$, $c\in K^\times$, by the normalizer statement for the full toric lines. At every other finite place $b$ is a maximal-order unit. The square of this operation is central, and the center acts trivially. Thus $c\bar c=1$. By Hilbert 90 we scale the vector once over $K$ to obtain $R(b^{\rm old})f=\bar f$. Multiplication by one rational integer clears all the denominators in $\mathbf Z+\delta\mathbf Z$. This fixes integer-valued functions $a,d$ on the original class set with $f=a+\delta d$. This normalization changes the original arithmetic test by a fixed nonzero scalar.

Take $N$ prime to the fixed old level and $6$. In the following assume $N$ has at least one good inert prime divisor. Let $\mathcal P(N)$ consist of all $\beta\in\mathcal H$ of reduced norm $N$ which are primitive at each prime $\ell\mid N$, so that their local elementary divisors are $(1,\ell^{v_\ell N})$. In particular these are the nonbacktracking spheres separately at each prime. The ideals $\beta\mathcal H$ correspond bijectively to the product of these local spheres. Indeed an integral right ideal with these localizations is defined by their intersection with $\mathcal H$, and every right ideal is principal since $\mathcal H$ is norm Euclidean. Its generators of this positive reduced norm differ by the 24 norm-one units. Thus every tuple occurs exactly 24 times here.

Write $W_N(\beta)$ for $f$ evaluated with finite components $\beta_\ell$ at $\ell\mid N$ and identity elsewhere. By left multiplication by the rational $\beta^{-1}$ this is equivalently $f((\beta^{-1})^{\rm old})$: all other finite components off $N$ are spherical and integral, and the infinite type is trivial. In particular $W_N$ is the original old vector, with its full ramified components, and is independent of the choice of generator of the same ideal. Write $W_N=a_N+\delta d_N$ with $a_N,d_N\in\mathbf Z$.

For $\beta=x+by$ put
$$
 r(\beta)=\frac{\bar y\,x}{y\,\bar x}\in K^1,\qquad
 U_N=\prod_{\beta\in\mathcal P(N)} r(\beta)^{d_N(\beta)} .
 \tag{1}
$$
These ratios all exist: at an inert $p\mid N$ the coefficients $x,y$ are integral, and $Nx+2Ny\equiv0\bmod p$ (here $Nx=x\bar x$). If one coefficient were divisible by $p$ in $\mathcal O_{K,p}$ the other would be also, contrary to primitivity. The order $\mathcal O_K+b\mathcal O_K$ has index $3$ in $\mathcal H$: its reduced discriminant is $2|\operatorname{disc}(K)|=6$, whereas that of $\mathcal H$ is $2$. Thus globally $3x,3y$ are integral.

Conjugation by $b$ sends $(i,j,k)$ to $(-j,-i,-k)$, so preserves $\mathcal H$ and the entire primitive shell. It sends $(x,y)$ to $(\bar x,\bar y)$ and $r$ to $r^{-1}$. It sends $W_N$ to $\overline{W_N}$: at every $\ell\mid N$ the right factor $b^{-1}$ fixes the spherical vertex, and left rational invariance leaves $R(b^{\rm old})f=\bar f$. Therefore the product in (1) using $a_N$ in place of $d_N$ is identically one by pairing, with $r=1$ at any fixed element. Only the single $d_N$ coordinate remains. Taking one generator from each two-element orbit and the exponent $d_N$ gives an unambiguous
$$
 V_N=\prod_{\{\beta,b\beta b^{-1}\},\,|\mathrm{orbit}|=2}
             r(\beta)^{d_N(\beta)}\in K^1,\qquad U_N=V_N^2 .
 \tag{2}
$$
Indeed the other choice gives exactly the same factor and every fixed point has $d_N=0$.

## The same integer shell at every study prime

For an unramified prime $\ell$ let $S_{\ell,h}$ be the sum over the $\ell$-sphere of radius $h$, without dividing by its size. It has integral scalar $c(\ell^h)$ on the original representation. Precisely, $c(1)=1$, $c(\ell)=a_\ell(E_{300})$, $c(\ell^2)=a_\ell^2-(\ell+1)$, and $c(\ell^{h+1})=a_\ell c(\ell^h)-\ell c(\ell^{h-1})$ for $h\ge2$. These follow by concatenating a single edge and canceling the backtracks. Write $c(M)$ for the product of these eigenvalues at primes dividing $M$.

Suppose $p^{2m}\parallel N$, $m\ge1$, with $p$ a sufficiently large inert prime, and put $M=N/p^{2m}$. At any one vertex $v$ in the $p$-sphere, summing $W_N$ over all its generators and all independently varying $M$-components gives exactly $24c(M) f(v)$. This is the adelic right Hecke action on the unchanged $p$-component followed by evaluation, so it uses the same $f$ for every $M$. No fixed choice of a factorization of each generator into elements of relatively prime norm is needed.

The matrix for left multiplication by $x+by$ over $K_p$ has columns $(x,y)$ and $(-2\bar y,\bar x)$. The first coordinate of the first column is a unit at $p$ and the determinant is divisible by $p^{2m}$. Consequently $y/x\bmod p^{2m}$ is the slope parameter of the image line modulo $p^{2m}$, and hence the original $p$-vertex label to that precision. This uses the original norm conic $N(t)=-1/2$: in fact $N(y/x)\equiv-1/2\bmod p^{2m}$. The reduction is the usual unramified torus parametrization of the primitive line. One may verify it after unramified scalar extension from the standard matrix description of a primitive right ideal as matrices with image on a specified free line modulo $p^{2m}$. The two columns reduce to that same line, and the displayed norm condition is precisely descent to the fixed rational projective line. In particular, for any lift $t_v$ of the slope to the norm conic, $\log_p r(\beta)\equiv-\log_p(t_v/\bar t_v)\bmod p^{2m}\mathcal O_{K,p}$. All arguments of logarithms here are units; this congruence follows from the integral power series on $1+p\mathcal O_{K,p}$.

On the complete first sphere fix a particular tame direction and sum $f$ over its descendants at depth $2$. The result is $-f(o)=0$ by $T_p f=0$. After another two steps the sum is multiplied by $-p$, so it stays zero at every depth $2m$. Applying the same statement to the real and imaginary coordinates and to the $M$-spheres above shows that the total exponent of (1) in each first direction vanishes as an ordinary integer. On each such direction $r(\beta)\bmod p$ is constant. This proves $U_N\equiv1\bmod p\mathcal O_{K,p}$, including when $c(M)=0$.
Write $L=p^{2m-1}$, take the same principal-generator coordinate $\gamma_0$ as in the original signed series, and label a slope by $t=t_*\lambda\gamma_0^s$, $0\le s<L$. The signed raw polynomial $Z_m=(-1)^m\sum_{\lambda,s} f(v_{\lambda,s})X^s$ satisfies
$$
 Z_m=C_{m-1}(X)B_f(X-1)\pmod{X^L-1},\qquad
 C_{m-1}=\prod_{j=1}^{m-1}\Phi_{p^{2j}} .
$$
Take an integral normalization at the good place. Such a normalization here follows directly from the signed integral construction for the integral class table. Since $B_f(0)=0$, $C_{m-1}(1)=p^{m-1}$ and $(X^L-1)'(1)=L$, differentiation gives
$$
 (-1)^m\sum_{\lambda,s}s f(v_{\lambda,s})
          \equiv p^{m-1}B'_f(0)\pmod {p^{2m-1}} .
$$
The test at $t_*\lambda\gamma_0^s$ is a constant plus $2s\log_p\gamma_0$, and the total mass is zero. We have $v_p(\log_p\gamma_0)=1$ and $A_p=(2\log_p\gamma_0/p)B'_f(0)$. Combining these formulas, using the minus sign in the choice of $r$ and the cancelled $a_N$ product, yields
$$
 \boxed{\displaystyle
 \delta\log_p U_N\equiv-24(-p)^m c(M)A_p
                                      \pmod {p^{2m}\mathcal O_{K,p}}.}
 \tag{3}
$$
The precision here uses the integral signed compatibility, including the factor $p$ in the angular logarithm. A bound on the order of an arbitrary distribution alone would lose precision in changing the first odd layer of sample points. Formula (3) also shows that the integral for this fixed scalar choice belongs to $\mathbf Q_p$, by taking $M=1$ and passing to the limit: $\log_p U_N$ is anti-invariant under the local Galois involution. For each fixed $p$ the original exact test is equivalent to
$$
 A_p=0\quad\Longleftrightarrow\quad
 U_{p^{2m}}\equiv1\bmod p^{2m}\mathcal O_{K,p}
                       \quad\hbox{for all }m\ge1 .
 \tag{4}
$$
The equivalence still holds if the condition at the right is known for any unbounded set of $m$. Indeed $\log_p$ is isometric on $1+p\mathcal O_{K,p}$ and (3) with $M=1$ gives it directly. If $A_p\ne0$, for every $m>v_p(A_p)$ one has $v_p(U_{p^{2m}}-1)=m+v_p(A_p)$, with our fixed integral scaling and $p>3$. More generally replace $A_p$ by $c(M)A_p$ for the corresponding mixed shell. When $c(M)=0$, divisibility to the displayed precision is automatic and cannot be attributed to the vanishing of the derivative.

## A rational integer with only split prime denominators before clearing

For $V\in K^1$ put
$$
 D(V)=\prod_{\ell\ {\rm split}}\ell^{|v_\lambda(V)|},\qquad
 J(V)=D(V)\frac{V-\bar V}{\delta}.
 \tag{5}
$$
At a split prime either choice $\lambda\mid\ell$ gives the same absolute exponent. No inert or ramified valuation of $V$ is nonzero since $V\bar V=1$. Thus $D(V)V$ is an algebraic integer. For any algebraic integer $u\in\mathcal O_K$ one has $(u-\bar u)/\delta\in\mathbf Z$, so $J(V)\in\mathbf Z$. At every split prime dividing $D(V)$ the two terms $V,\bar V$ have different local valuations. Hence $\gcd(J(V),D(V))=1$. Under the complex embedding $|V|=1$, and one has
$$
 |J(V)|\le 2D(V)/\sqrt3,\qquad
 D(V)^2(2-\operatorname{Tr}_{K/\mathbf Q}V^2)=3J(V)^2 .
 \tag{6}
$$
In particular $J(V)=0$ is equivalent to $V=\pm1$.

Let $M_b$ be the product of the *full* $p^{2m}$ dividing $N$ at any collection of sufficiently large inert primes for which $A_p=0$ (or, independently, $c(N/p^{2m})=0$). Then (3) and the reduction of $U_N$ at each such prime imply $M_b\mid J(V_N)$. In fact for each of these primes $V_N\equiv \epsilon_p\bmod p^{2m}$ for a unique $\epsilon_p\in\{1,-1\}$: the product $(V_N-1)(V_N+1)=U_N-1$ has this divisibility and the two factors are relatively prime locally. Define $M_+,M_-$ to be the products according to the two signs. There are simultaneous integer divisibilities
$$
 M_+^2\mid D(V_N)(2-\operatorname{Tr}V_N),\qquad
 M_-^2\mid D(V_N)(2+\operatorname{Tr}V_N).
 \tag{7}
$$
Indeed $2\mp\operatorname{Tr}V_N=N_{K/\mathbf Q}(V_N\mp1)$. Each integer in (7) lies between zero and $4D(V_N)$. When $V_N\ne\pm1$ it follows that $D(V_N)\ge\max(M_+^2,M_-^2)/4$. One must keep the separate signs to obtain this square bound.

There is a subprogression on which the sign is always known, without a change to the fixed normalization. Negation of a generator preserves $r$ and $W_N$ and commutes with $b$-conjugation. If the two-element $b$-orbit of a generator is preserved by negation, then $b\beta b^{-1}=-\beta$, whence $W_N=\overline{W_N}$ and the exponent in (2) is zero. Every nontrivial factor in (2) is therefore paired with a second identical factor. It follows that $V_N$ itself is a square in $K^1$. At a good prime $p\equiv5\bmod12$ the residual norm-one group has order $p+1\equiv2\bmod4$. The only square in this group with square one is one. Thus if $M_b$ is made entirely of these primes then $M_+=M_b$, and (7) gives
$$
 M_b^2\mid D(V_N)(2-\operatorname{Tr}V_N),\qquad
 V_N\ne1\ \Longrightarrow\ D(V_N)\ge M_b^2/4
 \quad(M_b>1).
 \tag{8}
$$
For one bad prime of either inert congruence class there is likewise a lower bound $D(V_N)\ge p^{4m}/4$ when $V_N\ne\pm1$. These are stronger than applying only the size bound to the imaginary coordinate in (6).

## What the remaining denominator measures

All possible denominator primes split in $K$. At any such prime $\ell$ write $x_+,x_-,y_+,y_-$ for the coordinates of $x,y$ in the two copies of $\mathbf Q_\ell$, with the first corresponding to $\lambda$. The matrix of $\beta$ in the first splitting is
$$
 g_\ell(\beta)=\begin{pmatrix}x_+&-2y_-\\y_+&x_-\end{pmatrix}.
$$
All four entries are nonzero for the generators here. With $\sigma_\ell([a:c])=v_\ell(a/c)$, $\infty=[1:0]$ and $0=[0:1]$, the exact formulas are
$$
 v_\lambda(r(\beta))=\sigma_\ell(g_\ell(\beta)\infty)
                        +\sigma_\ell(g_\ell(\beta)0),\qquad
 2v_\lambda(V_N)=
     \sum_{\beta\in\mathcal P(N)}d_N(\beta)
       \{\sigma_\ell(g_\ell(\beta)\infty)+\sigma_\ell(g_\ell(\beta)0)\}.
 \tag{9}
$$
All split $\ell$ are odd. If $\ell\nmid N$, the matrix is in $\mathrm{GL}_2(\mathbf Z_\ell)$ and its two columns are primitive. For a primitive column, $\sigma_\ell$ is the sum over $h\ge1$ of its indicator of reduction to $0\bmod\ell^h$ minus its indicator of reduction to $\infty\bmod\ell^h$. Thus the two columns give four actual finite projective matrix coefficients at each level. For $\ell\mid N$ the ratios in (9) still apply, or each column may first be divided by its common local uniformizer power. The sums are finite: a nonzero $3x$ or $3y$ has integer norm at most $9N$, so no split prime greater than $9N$ occurs and individual local exponents are at most $\log_\ell(9N)$. In particular an elementary size bound is $\log D(V_N)\ll_f|\mathcal P(N)|\log(2N)$ by summing the fixed individual height bounds. This does not give the polynomial upper bound needed to contradict (8).

The extra conditions in (9) are at positive split-prime level. The original spherical Hecke argument leading to (3) only shows that the $M$-sum with the *unchanged* local vector is $c(M)$ times that vector. Inserting a projective level-$\ell^h$ condition changes that test, so the vanishing primitive central toric value alone supplies no cancellation in (9). In particular (3)–(9) give an exact reformulation with arithmetic denominator constraints for the entire tower. To establish nonvanishing of $A_p$ by this method one still needs a numerator or denominator estimate for the actual old signed sums, for an unbounded set of the study primes.
