# A fixed rectangular obstruction on the original two-variable Kronecker germ

Fix one of the two original curves and the common Gaussian curve $E:y^2=x^3-x$, with invariant parameter $dz=dx/(2y)$. Use the actual array $S_{k,l,d}$ and the two-original-Euler-factor formula of [421b R68, supplement](../../Astra-TwoSha-421b40c0-20261203/results/R68-supplement-original-two-euler-factors-and-full-divisibility-grid.md), together with [421b R70, (1),(4),(5)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md). The fixed characteristic-zero germ used here is
$$
 J_d(u,z)=\frac1{\sqrt d}
       \sum_{\substack{k,l>0\\4\mid k,\ 4\mid l}}
                   S_{k,l,d}\frac{u^kz^l}{k!\,l!}.                    \tag{1}
$$
**已证明（中间结果）。** The support classification below is for the usual Tate–Shafarevich groups. It does not establish that this support is infinite.

Both indices are positive; the terms with either index zero have been subtracted. Thus (1) is obtained from the actual marked $H_d$ of R70 by the two separate fourfold rotation averages and by subtracting its two restrictions to the coordinate axes and adding its origin. Its coefficients belong to $K=\mathbf Q(i)$. This is the descent following (2) of [the original R68 residue construction](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md): Galois over $K$ permutes the marked residues with character $\chi_d$, the torsion coordinate $U$ is equivariant, and the invariant differential and its operator are defined over $K$. Thus $S_{k,l,d}^\sigma=\chi_d(\sigma)S_{k,l,d}$, exactly the transformation law of $\sqrt d$. All fixed choices and excluded primes below are common to the original comparisons.

Write $t=-x/y$ and $z_E(t)$ for the characteristic-zero formal logarithm, with tangent 1. For fixed integers $b,c>1$ set $D_b A(t)=A([b]_E(t))-A(t)$, and similarly for $D_c$. On the positive $N$-jet lattice $L_N=t\mathcal O_K[t]/t^{N+1}$ these are the actual lower triangular matrices for the formal multiplication series in the Weierstrass model; the diagonal entries of $D_b$ are $b^n-1$, $1\le n\le N$. The integral multiplication series follow from the formal group law of the integral Weierstrass equation. One can equivalently localize at the fixed primes of the model. For fixed $N,M$ define the global denominator ideal
$$
 \mathfrak a_{N,M,d}=\{a\in\mathcal O_K:\ 
  a[J_d(z_E(t),z_E(w))]_{N,M}\in
       (D_b^3L_N)\otimes L_M+L_N\otimes(D_c^2 L_M)\}.                \tag{2}
$$
All terms lie in the same characteristic-zero jet space and either image becomes the entire space over $K$. Thus this is a nonzero ideal even if a rational jet happens to have a denominator. Cutting down both positive jet orders maps the corresponding lattices and germs to their original smaller jets; the ideals decrease by inclusion as the jets grow.

Let $p=\pi\bar\pi$ be any sufficiently large split prime, at the place $\bar\pi$ where $\pi$ is a unit; we switch the names of these two elements when quoting [R32](R32-the-full-symmetric-fourier-table-and-original-anticyclotomic-reading.md). Suppose $b,c$ are units at $p$ and each of $\langle b,i\rangle,\langle c,i\rangle$ topologically generates $\mathbf Z_p^\times$. For this prime one has
$$
\begin{array}{ll}
 \Sha(E_d/\mathbf Q)[p^\infty]\ \text{infinite}:&
    v_{\bar\pi}(\mathfrak a_{N,M,d})=0\quad\text{for every }N,M,\\
 \Sha(E_d/\mathbf Q)[p^\infty]\ \text{finite}:&
    \displaystyle\sup_{N,M}v_{\bar\pi}(\mathfrak a_{N,M,d})=\infty.  \tag{3}
\end{array}
$$
The second assertion actually requires only $p\nmid bc$. The two functions represented by the integral preimages below may depend on $p$. The global arithmetic object in (2) is fixed for every $p$.

## The two-variable integral comparison and its annuli

Use R32's full integral table $\rho_g$ on $\mathbf Z_p^2$, with its two labels the formal frequency $a$ and the étale multiplier $v$, $f_d=\partial\log R_d,\ s_d=\bar\lambda\sqrt d,\ g=(f_d+f_d\circ[i])/(2s_d)$. Both compatible generating frames are retained. On the unit square put $x=\ell(v), y=\ell(a)$, $\ell=\log_p\langle\cdot\rangle/\log_p(1+p)$. If $z_d=\operatorname{loc}Z_d^R=B(X,Y)e$ in any integral basis of its actual local line, the complete unit-square principal Mellin series
$M(S,T)=\int(1+S)^x(1+T)^y\,d\rho_g$ satisfies
$$
 (p-1)s_d M(S,T)=U_e(S,T) B((1+S)^{-1}-1,T),\qquad U_e(0,0)\in W^\times, \tag{4}
$$
where $W=W(\overline{\mathbf F}_p)$. Indeed in the [R32 finite regulator proof](R32-supplement-integral-anticyclotomic-regulator-and-published-mu-zero.md) use the truncated ring $(W/p^h)[S,T]/(S^{j+1},T^{k+1})$. Form the opposite weight $\sum_{a\bmod p^s}(1+S)^a\gamma_X^a$, with $(1+S)^{p^s}=1$ in the truncated ring, and apply the primitive formal Mellin functional at $T$. Its two prescribed actions are $(1+S)^{-1}$ and $1+T$, respectively. On refinement the opposite kernel has trivial weight mod this ring. Mackey restriction after corestriction and compatibility of the Coleman map with unramified restriction therefore give one compatible map on the whole free local line. Its value at $e$ has constant $(1-\epsilon/\pi){\rm CW}_d(e\bmod(X,Y))$, a unit. The original ray rectangle unfolds to $(p-1)s_d M$ with the unchanged twist and old generator as in that proof. Changing from the individual to a common frame, or multiplying a unit label by any fixed local unit, just translates the principal measure and multiplies by a unit. Formula (4) also recovers the integral group-parameter eigenvalues used for the full grid in the R68 supplement.

Write $\nu$ for the separate $\mu_4$-averages of $\rho_g$, in the order of variables $(v,a)$. Average by pushforward under the four multipliers on each label; the denominator is a unit. The following equality makes explicit why (1) uses the same fixed measure at every positive biweight. In R68's frame let $\lambda_p\in\mathbf Z_p^\times$ be its matched Cartier multiplier and $\Omega$ its Igusa differential unit. For $k,l>0$ divisible by four,
$$
        \int v^k a^l\,d\nu
            =s_d^{-1}(-\lambda_p)^{-k}\Omega^{k+l}S_{k,l,d}.          \tag{5}
$$
Here the integral is over all $\mathbf Z_p^2$. To verify the missing Euler factors in (5), set $r=\epsilon/\pi$. In this naming convention, the strip $a\in p\mathbf Z_p$ of $\rho_g$ is
$$
   r\,[(v,a)\mapsto(\pi^{-1}v,\bar\pi a)]_*\rho_g .
$$
Indeed averaging the Laurent transform over $\mu_p$ projects onto that strip. Its connected order-$p$ trace, with the Fourier average $1/p$, is $\epsilon\bar\pi/p=r$ times $g$ at the $[\bar\pi]$-multiple. This multiplies the formal Amice argument by $\bar\pi$ and the étale generator by the local unit $\pi$; reindexing the latter gives $\pi^{-1}$. The R32 transpose of the full table conjugates this diagonal map to the one with the scalars exchanged, since its own two coordinate multipliers are units. Thus the strip $v\in p\mathbf Z_p$ is the pushforward by $(v,a)\mapsto(\bar\pi v,\pi^{-1}a)$ times $r$. These two maps commute with both rotation projections. Restricting successively shows the unit-square moment is the full moment times
$(1-\epsilon\bar\pi^l/\pi^{k+1})(1-\epsilon\bar\pi^k/\pi^{l+1})$.
Both factors are units for $k,l>0$. The numbered R68 supplement (2), and the exact scalar $s_d^{-1}$ from the simultaneous $i$-rotation in R32, give (5). If one chooses individual rather than common Cartier generators, each label in this formula is scaled by its corresponding fixed local unit. All the arguments below commute with these changes. Other positive moment pairs of $\nu$ vanish by the two separate rotations.

For a measure $\eta$ write $P^{++}\eta$ for deleting both marginal axes in its Amice transform, equivalently applying the two factors $1-[0]_*$, acting on the two coordinates separately. Thus on a continuous test $h$ one integrates $h(v,a)-h(0,a)-h(v,0)+h(0,0)$ against $\eta$. This operation leaves the unit-square restriction intact. By (5) and bounded-measure uniqueness, $J_d(z_E(t),z_E(w))$, after substituting the two actual Igusa charts, is the Amice transform of $P^{++}\nu$, up to the unit scalar $s_d/\sqrt d$ and the unit pushforward by $-\lambda_p$ in the first coordinate. Indeed on the Igusa charts the two logarithms are $\Omega\log(1+T_i)$, so (5) gives exactly every positive derivative, and all Taylor coefficients on either zero axis vanish. This proves the integrality of the true elliptic germ and allows its dilation operators to be read as pushforwards by $b,c$ minus identity.

Put $r_0=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$. For any positive $i,j$ with $i+j-1\le r_0$, the actual elliptic germ (1) can be represented over $W$ as
$$
       J_d=D_{b,1}^{\,i}A+D_{c,2}^{\,j}C,\qquad A,C\in t w W[[t,w]]. \tag{6}
$$
To prove this start on the unit square as a module of measures for the two unit groups acting by multiplication. This is their completed group ring. Project by the two tame-character idempotents over $W$, which split since $p-1$ is a unit; the independent $\mu_4$-averages retain only characters trivial on $\mu_4$. On a nonprincipal pair at least one of $D_b,D_c$ is a unit, by the topological generator assumption and reduction of its tame eigenvalue. On the principal pair $D_b$ and $D_c$ are a unit times the respective augmentation variables: $(1+X)^{\ell(b)}-1$ has linear coefficient $\ell(b)\in\mathbf Z_p^\times$, and likewise for $c$. The original [a091 R45, (1)](../../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md) and (4) put the true principal source in $(X,Y)^{r_0}$. Its monomials therefore belong to $(X^i,Y^j)$. This gives two integral unit-square preimage measures; it makes no assertion of divisibility by $X^iY^j$.

On the shell $v\in p^h\mathbf Z_p^\times,\ a\in p^k\mathbf Z_p^\times$, use the two commuting strip pushforwards above, each repeated its indicated number of times, on these two original preimages. Their norms stay bounded uniformly since $|r|_p=1$; the operators $D_b,D_c$ commute with the shell maps. Assemble them by evaluating the axis-subtracted test in the definition of $P^{++}$ on every shell. For every continuous test the sup norm of that subtracted test on these shells tends to zero as $\max(h,k)\to\infty$, by uniform continuity on the compact product. The two double sums converge without any divisibility of individual shell masses. They give bounded preimages of $P^{++}\nu$, with zero coordinate-axis transforms. The remaining measure supported on the geometric axes contributes zero to this subtracted test: this can equally be checked by approximating the subtracted test uniformly by its restriction to the first finitely many shells, extended by zero. Conjugating the unit frame and the two Igusa charts gives (6).

An infinite usual primary group has positive even corank at these primes by the parity and complete Selmer comparison of R45. Thus $r_0\ge4$, and the single pair $(i,j)=(3,2)$ gives local solutions to (2) for every $N,M$. The local lattice in (2) is a finite module over the DVR $\mathcal O_{K,\bar\pi}^{\wedge}$. Membership after passage to $W$ descends by Smith normal form since this unramified extension preserves valuations. This proves the first line of (3).

Conversely the full principal image of (6) for $(3,2)$ forces the coefficients of $x^2,xy$ to vanish. There are no constant or linear coefficients by the unconditional $I^2$. R32's transpose on principal variables, which is exchange followed by opposite translations of the logarithmic labels, gives equality of the two pure quadratic coefficients; the induced exponential-unit correction cannot affect degree two. Equivalently the original $B$ has $a=c$ by R45. Thus its anticyclotomic quadratic vanishes. The converse finiteness assertion used below comes from R45's actual alternating Mordell–Weil determinant and the complete usual comparison, not from a formal order conjecture.

## A single cusp of raw coefficients gives unbounded necessary denominators

For every $4\mid n>0$ use the same characteristic-zero scalar $A_d(n)=S_{n^2,n^3,d}$. At each split prime put $n=(p-1)p^e$. Choose an integral basis of the original line and write $a,b_1,c_1$ for the scalar coefficients of $X^2,XY,Y^2$ of $B$. By R45 $a=c_1$; at a finite usual prime at least one of $a,b_1$ is nonzero, since $2a-b_1\ne0$. In the positive-étale, positive-formal normalization of the R68 supplement the genuine two eigenvalues are
$$
     X=(1+p)^{-n^2}-1,\qquad Y=(1+p)^{n^3}-1 .
$$
Their valuations are $2e+1,3e+1$. Formula (4) and the two *unit* Euler factors of (5) identify $v_{\bar\pi}(A_d(n))$ with the valuation of this specialization of $B$. Changing from common to individual generators is by units. Consequently at a finite usual prime, for all sufficiently large $e$,
$$
  v_{\bar\pi}(A_d(n))=
  \begin{cases}
     4e+2+v_{\bar\pi}(a),&a\ne0,\\
     5e+2+v_{\bar\pi}(b_1),&a=0 .
  \end{cases}                                                        \tag{7}
$$
In the first case the pure $X^2$ term has strictly minimal valuation for large $e$. In the second case $a=c_1=0$ and the $XY$ term is the unique minimum; every term of total degree at least three has valuation at least $6e+3$. At a usual infinite prime every term has total degree at least four, giving the lower bound $8e+4$. These statements separate the actual possibilities without requiring $b$ or $c$ to be primitive roots.

Indeed, for any $p\nmid bc$ put $s_b=v_p(b^{p-1}-1)$, $s_c=v_p(c^{p-1}-1)$. On the jet with $N=n^2,M=n^3$ apply the two invariant derivatives of exactly those orders and evaluate at the origin. On either native integral preimage this is integral: each invariant derivation is an integral unit series times differentiation in $t$, and higher input terms do not enter. Its eigenvalues on the two image terms of (2) are $(b^{n^2}-1)^3,(c^{n^3}-1)^2$ by formal multiplication in the elliptic logarithm. Since $p\nmid d$, it follows that
$$
 v_{\bar\pi}(\mathfrak a_{n^2,n^3,d})\ \ge\
 \max\{0,\min(6e+3s_b,6e+2s_c)-v_{\bar\pi}(A_d(n))\}.              \tag{8}
$$
At a finite usual prime this grows at least $2e-O_p(1)$ or $e-O_p(1)$, respectively. This proves the second line of (3) on the stated same fixed finite jet spaces. It also proves actual non-membership from one and the same raw marked derivative at each growing pair of degrees.

## Exact finite costs and their scope

Over the local DVR, Smith bases of $D_b^3$ on $L_N$ and $D_c^2$ on $L_M$ put the quotient lattice of (2) in a product basis with elementary exponents $\min(\alpha_r,\beta_s)$, where $\alpha_r,\beta_s$ are the two lists of elementary valuations. Each actual transformed entry must be compared in that basis. For $p>\max(N,M)$ the truncated elliptic logarithm and its inverse are unitriangular and integral, since all indices being integrated are prime to $p$. Thus one may use the two additive monomial bases themselves. In the genuine $\mu_4$-block, the resulting local order exponent of the fixed jet is exactly
$$
 \max_{\substack{4\mid k,\ 4\mid l\\1\le k\le N,\ 1\le l\le M}}
 \left[\min\{3v_p(b^k-1),2v_p(c^l-1)\}
              -v_{\bar\pi}(S_{k,l,d}/(\sqrt d\,k!\,l!))\right]_+.   \tag{9}
$$
Take the maximum over the empty set as zero. Even when the other axis is long, a short axis of order $<p-1$ has $D_b$ or $D_c$ invertible on its positive fourfold-rotation block for eligible $p$: its triangular diagonals are units. Here $[i]_E(t)=it$ exactly. Hence that rectangle sees no obstruction. Formula (8) is an invariant-derivative lower bound on long rectangles; one must not use (9) beyond its integral change-of-basis range.

For distinct multiplicatively independent fixed positive $b,c$, the greatest common divisor of the two diagonal eigenvalues has logarithm $o(\max(k,l))$ as $\max(k,l)\to\infty$. For the two powers, multiply this bound by at most three. This follows from Corvaja–Zannier, *A lower bound for the height of a rational function at S-unit points*, [Corollary 1, (1.3)](https://arxiv.org/pdf/math/0311030), applied to the multiplicatively independent pair $(u,v)=(b^k,c^l)$ in one fixed finitely generated group. This controls the common diagonal divisor in the range of (9). It does not give a uniform bound on the number of study primes in (3), or replace the integral basis on deeper native rectangles. In a single rational monomial cell with integer eigenvalues $A,B$ and $g=\gcd(A,B)$, the primitive syzygy has Euclidean length $\sqrt{A^2+B^2}/g$; any argument using lengths of a presentation and its quotient must include this factor. No size bound here establishes infinite ordinary-prime support for the denominator ideals.


## A common integral dilation lattice for all ordinary study primes

Use the original germ $J_d$, the positive native jet lattice $L_N$ and the integral dilation matrix $D_b=[b]_E^*-1$ of the rectangular construction. The following arithmetic finite lattices do not require primitive-root hypotheses at any study prime. Their sizes and generation sets are separated from the fixed-base gcd estimate there.

Fix the finite excluded set from the original ordinary comparisons and let ${\cal P}$ be all other rational primes that split in $\mathbf Q(i)$. Write $H=1+\max(N,M)$, $P_H=\prod_{p\in{\cal P},\,p\le H}p$, and, with $\mathcal O=\mathbf Z[i]$, put
$$
 {\cal D}^{j}_{N,H}
  =\sum_{\substack{b\ge2\\(b,P_H)=1}} D_b^{\,j}L_N,\qquad
 {\cal I}_{N,M}
  ={\cal D}^3_{N,H}\otimes L_M+L_N\otimes{\cal D}^2_{M,H}.
$$
Define $\mathfrak b_{N,M,d}$ to be the ${\cal P}$-part of the nonzero integral ideal
$$
    \{x\in\mathcal O:\ x[J_d(z_E(t),z_E(w))]_{N,M}\in{\cal I}_{N,M}\}.
                                                                  \tag{A}
$$
Taking a rational prime's part keeps the exponents at both Gaussian primes above it. Equivalently compute the fixed ordinary-support ideal after localization away from ${\cal P}$ and take its ordinary integral representative. Intrinsic denominators of the elliptic germ at inert or excluded places are deliberately excluded from this ordinary-support statement.

**Exact support.** These are actual ideals of the one fixed marked source. They decrease by inclusion as $N,M$ increase. For every $p\in{\cal P}$ and either place above $p$,
$$
 \begin{split}
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ infinite}
 &\ \Longrightarrow\ v_{\mathfrak p}(\mathfrak b_{N,M,d})=0
                         \quad\text{for every }N,M,\\
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ finite}
 &\ \Longrightarrow\ \sup_{n}v_{\mathfrak p}(\mathfrak b_{n,n,d})=\infty.
                                                                    \tag{B}
 \end{split}
$$
In particular each prime occurring in an ideal really is successful, and every successful ordinary prime occurs to unbounded depth in this same sequence.

Each displayed lattice is a finite integer computation. In additive logarithm coordinates the substitution $[b]$ acts on weight $k$ by $b^k$. Thus each coefficient of the $N$-jet matrix $[b]^*$ is a rational polynomial of degree at most $N$ in the integer $b$, and $D_b^j=\sum_{r=0}^j(-1)^{j-r}\binom jr[b^r]^*$ has degrees at most $jN$. In each unit residue class $b_0\bmod P_H$ use the values $b_0+sP_H,\ 0\le s\le jN$. Newton's finite-difference formula expresses every later value matrix as an integer combination of these. The class representative $b_0=1$ gives a zero $D_1^j$, which can be omitted. Integral formal multiplication on the Weierstrass model gives matrices over $\mathcal O$; Smith computations or integer normal forms therefore give (A). As $H$ increases, allowed integer bases form a subset of their predecessors, and truncation of jets respects each substitution. This proves monotonicity.

For $p\mid P_H$, choose an allowed integer $g$ primitive modulo $p^2$, using CRT with all the other divisors of $P_H$. It topologically generates $\mathbf Z_p^\times$. Locally at either place above $p$ one has the actual equality
$$
              {\cal D}^{j}_{N,H}\otimes\mathbf Z_p
                       =D_g^{\,j}(L_N\otimes\mathbf Z_p).              \tag{C}
$$
Indeed for $b$ allowed take positive integers $m_a$ with $g^{m_a}\to b$ in $\mathbf Z_p^\times$. The truncated substitution matrices converge, since their entries are rational polynomials in the argument. For every $m_a$, $D_{g^{m_a}}=D_g(1+[g]^*+\cdots+([g]^*)^{m_a-1})$; this holds on the same integral lattice and the factors commute. The finite image lattice is closed. Reverse containment follows from $g$ itself being allowed. If $p\nmid P_H$, the single permitted integer $b=p$ has $D_b$ invertible on every positive local jet, with diagonal entries $p^k-1$. Hence the image lattice is already the whole positive jet lattice. The actual $J_d$ has integral jets at every sufficiently large ordinary prime by the full-table proof for (1), so (A) then has no factor at any $p\in{\cal P}$ greater than $H$. Even for $p\mid P_H$, (C) and the independent fourfold rotations ensure that the local ideal is trivial if $\min(N,M)<p-1$, by the short-axis argument of the rectangular construction.

For $p\mid P_H$, the genuine infinite-group implication of (B) follows from the all-shell integral representation there with the eligible base $g$, using (C). For the converse use its fixed positive biweight $n=(p-1)p^e,\ N=n^2,\ M=n^3$. Every allowed $b$ is a $p$-unit, so
$$
   v_p(b^{n^2}-1)\ge 2e+1,\qquad v_p(b^{n^3}-1)\ge3e+1.
$$
The same invariant-derivative functional on the *sum* of all these images therefore has valuation at least $6e+2$. At a finite usual prime the original raw $S_{n^2,n^3,d}$ has valuation $4e+O_p(1)$ or $5e+O_p(1)$, as proved in (7). Thus (A) at this rectangle has exponent $\ge e-O_p(1)$. The larger square of side $n^3$ has at least this exponent by monotonicity. Both choices of the ordinary place are covered: the original local-line and residue-array statements apply after interchanging the two conjugate places (equivalently rerun the comparison in that embedding). Neither part selects different global minors at different primes.

**Size of the common denominator.** Put $m=\min(N,M)$. The exponent of the actual ideal (A) at either place over $p\in{\cal P}$ satisfies
$$
        v_{\mathfrak p}(\mathfrak b_{N,M,d})
           \le v_p(m!)+3\bigl(1+\lfloor\log_p(m/(p-1))\rfloor\bigr)
              \quad(p-1\le m),                                      \tag{D}
$$
and is zero otherwise. To see this, use only the short axis and (C). In the integral ordinary Igusa chart the action on the logarithmic coordinate $z=\log(1+T)$ is multiplication by $g$. The positive native integral jet $\sum_{j\le m}\alpha_j T^j$ has integral raw power moments $a_k=[((1+T)d/dT)^k\sum\alpha_j T^j](0)$. On the rational positive jet a preimage for $D_g^s$ has logarithmic raw coefficients $a_k/(g^k-1)^s$, $s=2$ or $3$. Returning to the $T$ coordinates gives its coefficient at degree $j$ as
$$
       \frac{1}{j!}\sum_{k=1}^j s(j,k)\,\frac{a_k}{(g^k-1)^s},
$$
where the signed Stirling numbers of the first kind are integers. For $p-1\mid k$ the denominator factor has valuation $1+v_p(k)$, and otherwise it is a unit. Since $(p-1)p^{v_p(k)}\le m$ in the former case, (D) clears the *whole integral jet lattice*, including arbitrary coefficients in the longer axis. The Igusa substitutions on finite jets are integral and invertible and one descends the bound to the original lattice by Smith normal form. This uses no inversion at a singular local prime in any weight not covered by the estimate.

It follows that
$$
    \log N_{K/\mathbf Q}\mathfrak b_{N,M,d}
         \le 2\log(m!)+O(m),\qquad
    \log N_{K/\mathbf Q}\mathfrak b_{N,M,d}=O_{{\cal S},d}(m)
           \text{ if its support lies over a fixed finite }{\cal S}.   \tag{E}
$$
For the first bound sum $2v_p(m!)\log p$ over the subset of study primes. The extra sum over $p\le m+1$ of $(1+\lfloor\log_p(m/(p-1))\rfloor)\log p$ is $O(m)$: the first layer is Chebyshev's bound $\sum_{p\le x}\log p\ll x$; the higher levels have $p^{j}(p-1)\le m$ and total $O(\sqrt m\log m)$. For a finite support the factorial valuation is individually $O_p(m)$. Under the prime number theorem in progressions the first upper bound sharpens to $m\log m+o(m\log m)$ by retaining just $p\equiv1\bmod4$; the elementary bound suffices for the displayed logical implication. In particular a superlinear lower bound along even one sequence of rectangles for the log norm divided by its short side would prove the target for this row. The construction proves no such lower bound. The fixed-base Corvaja–Zannier estimate is not uniform in this growing pool and is not used in (A)–(E); the absence of unmatched large primes in the shared lattice is the exact calculation with $b=p$, while intrinsic outside-place denominators have only been removed by the indicated ordinary-support operation.

## A realization over one ring with only finitely many primes inverted

The ordinary-support operation in (A) has an equivalent realization on actual global lattices over a fixed ring of finite $S_0$-integers. It need not invert all inert primes.

Choose a finite $S_0$ containing the exceptions above and those of [421b R69's integral raw-array supplement](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md). That registered statement is the integrality of every raw $S_{k,l,d}$ at every good place, including inert places, with one fixed exceptional set independent of the weights. Put $\mathcal O_{S_0}=\mathbf Z[i][S_0^{-1}]$ and
$$
 n!_-=\prod_{\substack{q\notin S_0\\q\equiv3\pmod4}}q^{v_q(n!)},
 \qquad L_N^\diamond=
       \bigoplus_{n=1}^N\mathcal O_{S_0}\frac{t^n}{n!_-}.
$$
Use these lattices in both axes and define $\mathcal D^{j,\diamond}_{N,H}$ and $\mathcal I_{N,M}^\diamond$ by the same allowed integer bases as in (A). The positive powers and their truncations preserve these lattices.

Here are the required local checks. At a good split prime, $n!_-$ is a unit, so the completed lattice is exactly the original native lattice. At a good inert prime it is exactly the Hurwitz divided-power lattice with basis $t^n/n!$, up to units. Substitution by any zero-constant integral formal series preserves this lattice: the coefficient of $t^m/m!$ in the image of $t^n/n!$ is the integer partial Bell polynomial in the raw derivatives of the substitution. In particular each original $[b]_E(t)$ preserves it. This proves global preservation since all these are finite lattices over the Dedekind ring $\mathcal O_{S_0}$ and membership can be checked at its finite primes.

The source itself is integral on the inert divided-power lattice. The cited raw-array theorem puts $J_d(u,z)$ in the bivariate Hurwitz series ring at an inert good place. If $\omega=w(t)\,dt$, then
$$
 z_E^{(m)}(0)=(m-1)![t^{m-1}]w(t)
$$
is integral. Applying the same partial Bell composition separately to both variables proves that $J_d(z_E(t),z_E(w))$ belongs to the two divided-power lattices on every finite rectangle. At the ordinary places its native integrality was proved from the full Fourier measure above. At every inert prime $q$, the integer base $b=q$ is allowed because $P_H$ has only split factors. On the divided-power basis $D_q$ is integral triangular with diagonal entries $q^n-1$, all units. It and its powers are invertible. Thus the shared image lattice is the entire local tensor lattice at that prime.

It follows that the single ideal
$$
 {\mathfrak b}^{\diamond}_{N,M,d}
 =\{x\in\mathcal O_{S_0}:\
       x[J_d(z_E(t),z_E(w))]_{N,M}\in
                       {\cal I}_{N,M}^\diamond\}
 \tag{F}
$$
has exactly the ordinary valuations of (A), and no other good finite prime in its support. Its normalized integral representative, with no prime factors in $S_0$, is $\mathfrak b_{N,M,d}$. Thus (B), monotonicity, and (D)–(E) are statements about one sequence of actual finite lattices over a fixed number ring. In particular finite successful ordinary support would give finite support for this global sequence; it is no longer hidden in a localization at an infinite set.

The lattice change has a real size cost. In the archimedean coefficient metric its degree-$n$ basis is scaled by $1/n!_-$. The prime number theorem in the two reduced classes modulo four, or the corresponding Mertens estimate summed in Legendre's factorial formula, gives
$$
 \log(n!_-)=\tfrac12 n\log n+O_{S_0}(n).
$$
Any subsequent determinant or capacity argument must use this same metric and its basis factors. The construction of (F) does not produce compatible global formal preimages with controlled radius or height. The remaining task is to prove infinitely many different ordinary primes in the support of (F), or an estimate such as the superlinear lower bound described after (E).
