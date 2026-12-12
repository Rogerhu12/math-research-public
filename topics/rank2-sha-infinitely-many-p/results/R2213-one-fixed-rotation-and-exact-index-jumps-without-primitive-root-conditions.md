# R2213 — One fixed rotation and exact index jumps without primitive root conditions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-rotation-and-exact-index-jumps-without-primitive-root-conditions.md)。以下保留全部证明正文。

# One fixed rotation and exact index jumps without primitive root conditions

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, $C=UP(w^6)$ for the fixed rank-two $E_{225}$, and the [first jet lattice](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) $\mathcal M_N$ through positive degrees $6,12,\ldots,N$ with constant zero. Make the same fixed exclusions $S$, including all primes through $13$, and the same fixed scaling so that $P$ and the derivatives $u_n=C^{(n)}(0)$ are integral outside $S$. One may enlarge $S$ further. Write $R=\mathcal O_K[1/S]$ and $M_N=\mathcal M_N\otimes R$. The rotation $\rho(h)$ acts on the section by $z\mapsto hz$ in the additive parameter, returning to the $U$ frame. All vectors in what follows are in this frame.

We use a single fixed inverse from [the rotation construction](../notes/2026-12-12-a-logarithmic-family-of-rotation-denominators-with-the-exact-common-inert-defect-and-large-individual-growth.md),
$$
        g=\frac{2+\delta}{2-\delta},\qquad
        F=\frac1U\sum_{6\mid n,\ n>0}\frac{u_n}{1-g^n}\frac{z^n}{n!}.
$$
It is important here to measure a group order in place of the exponent of a single column. The denominator $1-g^n$ is never changed in making the columns. In particular the construction allows every exceptional residue order of $g$ and every higher congruence $g^{p-\chi_K(p)}\equiv1\bmod p^k$.

## An integer from each window

Put $b=x+\delta$ for $x=0,\ldots,7N$ and use the following $7N+1$ columns through degree $N$:
$$
     v_{x,N}=(x^2+3)^{3N}(x-\delta)^N\,\rho(b/\bar b)F .
$$
Define the finite module and numbers
$$
  L_N=\left(M_N+\sum_{x=0}^{7N}R v_{x,N}\right)/M_N,\qquad
  I_N=\sqrt{\# L_N},\quad J_N=I_N/I_{N-6},\quad I_0=1 .
$$
Both numbers are integers. Equivalently, under the isomorphism given by $1-\rho(g)$ the group is the image in $M_N/(1-\rho(g))M_N$ of the same columns formed from $P$ in place of $F$.

For $m\ge 6$ set $n=(m!)^m$ and form
$$
          D_m=\frac{\gcd(J_n,(m!)^m)}{\gcd(J_n,(m!)^{m-1})}.          \tag{1}
$$
Then $D_m\mid m!$. Every prime dividing $D_m$ has **finite whole usual** $\Sha(E_{225}/\mathbf Q)[p^\infty]$. For every fixed $p\notin S$ with that property one has
$$
                        v_p D_m=v_p(m!)\qquad(m\gg_p1).
$$
Thus unbounded prime support of these integers is equivalent to the infinite-prime assertion for the fixed curve. Neither a choice of auxiliary generators at individual primes nor a test of their orders occurs in (1).

More precisely, put $r=p-\chi_K(p)$ and $a=v_p(g^r-1)-1$. Use either place at a split prime. For $r\mid N$,
$$
 v_pJ_N\ \le\ c_p+(1+v_p N)\,
      \mathbf1_{\{\Sha(E_{225}/\mathbf Q)[p^\infty]\ {\rm finite}\}},
                 \qquad 0\le c_p\le a,                               \tag{2}
$$
with equality for **all sufficiently large such $N$** at fixed $p$. We specify the integer $c_p$ from the finite nontrivial wild characters below. This separates even moving first differences of the wild loss from the unbounded term. There is no assertion of a common onset of equality for different primes.

## The integral orbit

At a retained prime work over the local integers $\mathcal O$ of $K$, allowing extension to completed unramified integers for the split moment coordinates. All lengths are normalized over the local integers, unchanged on this extension. Write $T_p$ for the norm-one unit group, identified at a split prime by either projection. The local image of $L_N$ is exactly
$$
                  \mathcal O[T_p]\,[F_N]\quad\bmod M_N,              \tag{3}
$$
where brackets denote a class and $F_N$ is the truncation. Here and below local notation for $M_N$ is implicit.

First, all integers $x$ can be used without changing the global span. In degree $n$ in the additive coordinate the multiplier is
$$
         (x^2+3)^{3N}(x-\delta)^{N-n}(x+\delta)^n,
$$
of degree $7N$ in $x$. The same degree bound holds after changing frame. Newton interpolation by forward differences uses integral binomial coefficients at every integer.

At a place where $x^2+3$ is a unit the column is a unit multiple of the indicated rotation. The map $x\mapsto(x+\delta)/(x-\delta)$ from $\mathbf Z_p$ attains every norm-one unit $h$ with $h-1$ a unit, by the inverse $x=\delta(h+1)/(h-1)$. The corresponding $x^2+3$ is a unit. Replacing $h$ by $-h$ covers the remaining cases because $-1$ acts trivially. Approximation by rational integers suffices by continuity on each finite window. The orbit is bounded and its image modulo $M_N$ finite. This proves containment of (3) in the column group.

If $p\mid x^2+3$ the prime is split. For $n\le N$, $n>0$ a multiple of six, one has $v_p(1-g^n)<n$. Indeed $(2+\delta)^n-(2-\delta)^n$ is a nonzero integer multiple of $\delta$ of absolute value at most $2\cdot 7^{n/2}$, and $p>13$. The powers of $x\pm\delta$ outside the factor $(x^2+3)^{3N}$ are integral. Thus the ordinary Euler moments of this column are divisible by $p^{2N}$, including the zero mass. They are representable by an integral unit measure since $e_p(N)=\lfloor N/r\rfloor+v_p(\lfloor N/r\rfloor!)\le2N$ suffices for any integral tuple, by the interpolation bound in [the prime-rotation comparison](../notes/2026-12-11-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md). Such a column is zero in the quotient. This proves (3). The same argument and stability of the first lattice under unit rotations prove that the columns formed from $P$ lie in $M_N$. Multiplication by $1-\rho(g)$ is invertible on the positive-degree rational window and gives the asserted equivalent description.

Truncation on the right in (3) is surjective onto the preceding image. At a split prime the lengths at conjugate places agree since conjugation inverts the rotations and takes $F$ to $P-F$. At an inert prime the residue field has degree two. Therefore $I_N$ is an integer and $v_pJ_N$ is the nonnegative difference of the two lengths at **one** place. This proves integrality of $J_N$ too.

## The one character at a jump

In (3) average by the tame group $\mu_r$ to split the orbit module into character components. This is legitimate integrally since $r$ is prime to $p$ and $\mathcal O$ contains the character values. For $r\mid N$ the kernel of truncation in the rational window is a line with trivial tame character. The projection on lattices is surjective by the first-lattice comparison, and projection onto any tame component is exact. On every nontrivial tame component the lattice and its rational space therefore map isomorphically to the preceding ones. The whole difference of lengths comes from the trivial component, even if $g$ misses many tame characters.

Take a topological generator $u$ of the principal norm-one group and put $T=\rho(u)-1$, $\mathscr R=\mathcal O[[T]]$. On the ordinary side take $u=1+p$ under the chosen projection. On the inert side take $u=(1+p\delta)/(1-p\delta)$. Write $d=\lfloor N/r\rfloor$ and
$$
            Q_d(T)=\prod_{i=1}^d(T-(u^{ri}-1)).
$$
The trivial tame part of the first lattice is $\mathscr R/(Q_d)$ with a choice of generator independent of $d$. In this presentation $P$ has a single compatible coordinate $b_0(T)$ satisfying
$$
           b_0(0)\ne0\quad\Longleftrightarrow\quad
                   \#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty .      \tag{4}
$$

Here are details to fix the factor at zero. In the inert case the full invariant lattice including constants is $\mathscr R/(TQ_d)$, with generator the tame projection of $U$, by the cyclic jet comparison. Constant zero is its ideal $(T)$, freely presented by $\mathscr R/(Q_d)$ times $T$. In that generator $b_0$ is the full formal coordinate divided by $T$, so $b_0(0)$ is the original derivative up to a unit. On the ordinary side, pass to the actual unit-measure coordinates with the fixed physical Euler factor. The tame-invariant measures identify with $\mathscr R$ by the principal generator $u$. Their moments in degrees $0,r,\ldots,dr$ are evaluations at $0,u^r-1,\ldots,u^{dr}-1$. The kernel is $(TQ_d)$ by successive division at these distinct points. Mass zero again gives $(T)$ and the generator just described. For the actual section $b_0(0)$ is the first coefficient of the zero-mass measure, equal to its normalized logarithmic moment up to a unit since $r$ is a unit. The two identifications give (4) by the original comparisons. On the full trivial component, polynomials in $T$ generate the same orbit span as the principal group, by continuity and Weierstrass division.

The principal part of $g$ equals $u^s$ with $v_p s=a$. Thus $1-\rho(g)$ acts on this component by a unit times
$$
                 G(T)=(1+T)^{p^a}-1.
$$
Indeed the remaining exponent $s/p^a$ is a $p$-adic unit. By the equivalent description of $L_N$ its trivial component has length equal to that of the ideal generated by $b_0$ in $\mathscr R/(G,Q_d)$. The relation polynomial $G$ includes $T$ even for $a=0$.

## The exact formula before stabilization

Factor $G$ over $\mathcal O$ as $T$ times the Eisenstein factors $\Phi_{p^i}(1+T)$ for $1\le i\le a$. Let $H$ be the product of the factors dividing $b_0$ and put
$$
       G'=G/H,\qquad b'=b_0/H,\qquad B'=\mathscr R/(G').
$$
Use the zero ring if $G'=1$. Put $\varepsilon_p=1$ if $T\mid G'$ and zero otherwise. Let $c_p$ be the number of nontrivial cyclotomic factors of $G'$. Equivalently $c_p$ counts the levels $1\le i\le a$ with $b_0(\zeta_{p^i}-1)\ne0$. The coefficient ring is unramified, so each such level is a single factor. By (4), $\varepsilon_p$ is the indicator in (2).

In $B=\mathscr R/(G)$, multiplication by $H$ identifies $B'$ with $HB$. Moreover
$$
                      HB\cap Q_d B=Q_d HB .
$$
In fact multiplication by $Q_d$ is injective on $B/HB=\mathscr R/(H)$, since it is a free $\mathcal O$-module and none of the numbers $u^{ri}$ for $i>0$ is a root of unity. This proves the intersection assertion without assuming that the various cyclotomic factors are relatively prime over the integers. It follows that the desired image length is
$$
 \begin{aligned}
  \ell((b_0 B+Q_d B)/Q_dB)
       &= \ell(B'/Q_dB')-\ell(B'/(b',Q_d))\\
       &= \varepsilon_p\big(d+v_p(d!)\big)+c_p d-\eta_d,\qquad
                   \eta_d=\ell(B'/(b',Q_d)).
 \end{aligned}                                                       \tag{5}
$$
The first line uses the image of the ideal $(b_0)$ modulo $Q_d B$. For the determinant in the second, the factor $T$ gives $\sum_{i=1}^d(1+v_p i)$. At a primitive $p^j$-th root $\zeta$, $j>0$, the valuation of $\zeta-u^{ri}$ is exactly $1/\varphi(p^j)$, so the conjugates give one per node and level.

The sequence $\eta_d$ is nondecreasing and eventually constant. Indeed $B'/b'B'$ has finite length by the choice of $H$ and $Q_d\in(p,T)^d$. The maximal ideal acts nilpotently on this finite-length module. In particular if its length is $l$, stabilization holds by $d=l$. Subtraction of (5) at successive $d$ gives the exact formula, for $r\mid N$,
$$
              v_pJ_N=\varepsilon_p(1+v_p N)+c_p
                               -(\eta_d-\eta_{d-1}).                 \tag{6}
$$
This proves both parts of (2). Notice that the contribution from the nontrivial wild characters to the eventual jump is bounded even along the highly divisible subsequence.

## Simultaneous separation

For every retained $p\le m$, $r=p\pm1$ divides $(m!)^m$. This follows at once for $r\le m$, and for $r=m+1=p+1$ use $2$ and $(p+1)/2$ in the factorial. Also $a<m-1$ for $p\le m$ by the bound on $(2+\delta)^r-(2-\delta)^r$ above. Indeed $2\cdot7^{(p+1)/2}<p^{p-1}$ for $p>13$. When $\varepsilon_p=0$ we get $v_pJ_n\le a<(m-1)v_p(m!)$, so this prime cancels in (1) even before stabilization. For fixed $\varepsilon_p=1$ and large $m$, (6) gives $v_pJ_n=1+m v_p(m!)+c_p$. The numerator and denominator in (1) then use their full factorial exponents. Excluded primes do not occur at all. The assertions about $D_m$ follow.

The use of an orbit index in (3) permits the entire nontrivial tame contribution to cancel between adjacent windows. The argument gives no lower bound on how many distinct primes divide the numbers (1). The independent lower bound for the denominators of the single series $F$ also counts contributions that have been removed here.
