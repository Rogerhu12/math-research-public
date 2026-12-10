# A fixed Kloosterman sum and the exact phase of the marked ordinary tangent

Let $p=\pi\bar\pi$ be a sufficiently large split prime. Use the original coefficient-225 section $C$ of degree 90 on $y^2=x^3+1$, the Euler scalar $\kappa$, $\alpha=\pi/\bar\pi$, and the actual unit-ball measure $\nu$ from [the middle-annulus expansion](2026-12-10-the-middle-annulus-trace-of-the-native-tangent-in-unramified-tame-samples.md). Write $I=\int\log_p(x)\,d\nu(x)$. Dividing $I$ by $\log_p(1+p)$ recovers the marked ordinary tangent in that normalization. The mass of $\nu$ is zero. Set $z_*^2=\alpha^{-1}$. The genuine values of $F(X)=H_p(z_*X)$ on the unit circle are given by its convergent Laurent series with constant $-I$. The two coefficients at positive and negative indices divisible by six are
$$
 F_n=\kappa\alpha^{n/2}D^nC(0)/n,\qquad
 F_{-n}=\alpha^{n/2}\Omega^n I_{-n}/n,\qquad
 I_j=\int x^j\,d\nu(x).
$$
The other nonconstant coefficients vanish by the six rotations. All displayed coefficients belong to $\mathbf Q_p$. The Igusa marking gives $v_p(F_{\pm 6j})\ge3j-v_p(j)$ for $j\ge1$. Thus the series converges on a strict annular neighborhood of the circle.

## Four evaluations with one known first harmonic

Let $Y=X^6$ and define
$$
 G(Y)=\frac{64(F(2X)+F(2/X))-(F(X)+F(1/X))}{126}.
$$
Its constant is $-I$. The coefficient of either $Y^j$ or $Y^{-j}$, $j>0$, equals
$$
 g_j=\frac{(64\cdot 2^{6j}-1)F_{6j}
               +(64\cdot 2^{-6j}-1)F_{-6j}}{126}.
$$
At $j=1$ the multiplier of the entire unknown negative moment is zero in characteristic zero. Consequently
$$
 d_p=g_1=\frac{65}{12}\kappa\alpha^3D^6C(0),\qquad
 G(Y)=-I+d_p(Y+Y^{-1})+p^6R_p(Y).                         \tag{1}
$$
Here $v_p(d_p)=3$ because $D^6C(0)=35\cdot6!$, the Euler scalar is a unit, and $v_p(\alpha)=1$. The coefficients of $R_p$ are integral and tend to zero exponentially in both directions. In particular the integer $t_0\in[0,p^3)$ representing $G(1)\bmod p^3$ satisfies $I+t_0\in p^3\mathbf Z_p$. Put $c_p=(I+t_0)/d_p$.

Take positive integers $j,r$, set $q=p^j$, and let $[y]$ denote the multiplicative Teichmüller representative of a nonzero residue $y\in\mathbf F_q$ in the unramified local ring $O_j$. Use the ordinary field trace $\operatorname{Tr}_j:O_j\to\mathbf Z_p$. For a fixed primitive complex $p^r$-th root $\xi_r$ and a $p$-adic integer exponent we take its class modulo $p^r$. For $r=1,2,3$ form from the actual uncentered values the algebraic integer
$$
 S_{r,j}(u)=\sum_{y\in\mathbf F_q^\times}
   \xi_r^{\,u\operatorname{Tr}_j((G([y])-t_0)/d_p)},\qquad
 u\in\mathbf Z_p^\times .
$$
A sixth root of $[y]$ needed for evaluation of $F$ can be taken in a finite unramified extension. The result $G([y])$ is independent of that choice and belongs to $O_j$. By (1),
$$
 S_{r,j}(u)=\xi_r^{-u j c_p}
    \sum_{y\in\mathbf F_q^\times}
       \xi_r^{\,u\operatorname{Tr}_j([y]+[y]^{-1})}.                 \tag{2}
$$
The sum on the right is real since $y\mapsto-y$ negates every exponent. It is a unit at the cyclotomic prime over $p$ since its reduction is $q-1$. At $r=1$ it is the classical Kloosterman sum with parameter $\bar u^2$, by the change of variables $x=\bar u y$. At $r=2,3$ equation (2) gives its stated Teichmüller lift with the actual unramified trace. In particular
$$
 \frac{S_{r,j}(u)}{\overline{S_{r,j}(u)}}=\xi_r^{-2ujc_p}.          \tag{3}
$$
If $p\nmid j$, the complex conjugation ratio and $t_0$ determine $I\bmod p^{r+3}$. There is no division by a possibly vanishing sum. The data with $j=1,r=3$ already determine six digits of the original integral.

## An exact reality test at every precision

For arbitrary $r\ge1$, take a power $M=2^e$ with $3M\ge r+3$. Use the following finite average on the same Laurent series:
$$
 G^{[M]}(Y)=\frac{G(Y)-G(-Y)}2+
               \frac1M\sum_{\epsilon^M=1}G(\epsilon Y).
$$
It preserves the full constant and all odd frequencies. The remaining nonconstant frequencies are multiples of $M$. Each has valuation at least $3M$ since $v_p(g_{Mb})\ge3Mb-v_p(b)$ for $b\ge1$. The roots used in this formula all lie in unramified extensions, and their full average belongs to $O_j$ at $[y]$. It follows that, modulo $p^r$,
$$
 (G^{[M]}([y])-t_0)/d_p=-c_p+O([y]),\qquad O(-[y])=-O([y]).
$$
Here $O$ is the evaluation of the integral odd part divided by $d_p$. Thus (3) holds at every precision with $S_{r,j}$ formed using $G^{[M]}$. Conjugation of the centered sum is the permutation $y\mapsto-y$ and reduction at $1-\xi_r$ again gives $q-1$. For $p\nmid j$ one obtains a criterion using only uncentered evaluations:
$$
  I=0\quad\Longleftrightarrow\quad
  t_0=0\ \text{ and }\ S_{r,j}(1)\ \text{is real at every depth }r .
$$
For the implication from right to left, (3) gives $c_p\equiv0\bmod p^r$ for every $r$. One may use $j=1$ throughout. The criterion compares the specified native phase with an actual involution on the full finite sum. General nonvanishing of a Kloosterman sum only controls the real factor in (2).

## Evaluation using a linear number of global jets at a fixed prime

There is also a way to replace every local period used for a specified precision by actual global algebraic coefficients of $C$. Set $m=p-1$, $b=\bar\pi$, and $w=x/\Omega$ for $x\in\mathbf Z_p^\times$. The Frobenius action on the Igusa period gives $\Omega^{p-1}\equiv b^{-1}\bmod p$, so $z=w^m/b-1\in p\mathcal O$ throughout the support. For $k\ge0$ put
$$
  E_k=\int w^k\,d\nu=(1-\kappa\alpha^k)D^kC(0).
$$
For $k=0$ both the integral and the displayed right side vanish. Let the linear evaluation on polynomials take $w^k$ to $E_k$, with coefficients in $K$ at the specified embedding. Then $\log_p x=\log_p\Omega+(\log_p b+\log_p(1+z))/m$; the two constant terms have zero integral. In particular, to precision $p^d$, $d\ge1$,
$$
 I\equiv\frac1m\sum_{1\le l<2d}\frac{(-1)^{l-1}}l
                       \int (w^m/b-1)^l\,d\nu \pmod {p^d}.          \tag{4}
$$
Every omitted term has valuation at least $l-v_p(l)\ge d$. For a negative index $n>0$, take $0\le k<m$ with $k+n=tm$. On the same support,
$$
 \Omega^n I_{-n}=\int w^{-n}\,d\nu
 \equiv b^{-t}\sum_{0\le l<d}\binom{-t}{l}
                    \int w^k(w^m/b-1)^l\,d\nu \pmod {p^d}.          \tag{5}
$$
The binomial coefficients are integers and the omitted powers all lie in $p^d$. Thus (4) uses jets of index below $2d(p-1)$ and (5) uses indices below $d(p-1)$, independently of $n$. For the complete sums at precision $p^r$ it suffices to evaluate $G$ modulo $p^{r+3}$. Only frequencies with $3j-v_p(j)<r+3$ enter; they have $j=O(r+1)$. Taking the precision $d=r+3$ in (5) suffices even after division by $6j$, since $\alpha^{3j}/(6j)$ is integral. The same precision in (4) gives the constant. All entries consequently use fixed-section jets of index $O((r+3)p)$ and the specified algebraic CM Euler scalars. Equations (2) and (3) concern roots of unity determined by these finite algebraic operations. They give no nontrivial native phase across infinitely many primes without an arithmetic input on those jets.
