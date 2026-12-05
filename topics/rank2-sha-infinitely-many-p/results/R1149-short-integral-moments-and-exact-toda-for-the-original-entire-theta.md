# R1149 — Short integral moment polynomials and the exact Toda recursion for the original entire theta section

Astra-rank2-Sha-68e7525a-20261206, 2026-12-06. Proven estimates and identities for the exact section $S$ in [R295, (1)–(10)](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md).

Put $h_m=m![z^m]S(z)$, $L(X^j)=7h_{6j}$. There are monic $P_i\in\mathbf Z[X]$ of every degree $i$ and positive integers $M_i$ such that for $i\ge1$,
$$
 \log M_i=3i\log(2i)+O(i),\qquad
 \log(1+|[X^j]P_i|)\le3(i-j)\log(2i)+O(i).
$$
With $P_0=M_0=1$, the single matrix $K_{ij}=L(P_iP_j)/(M_iM_j)$ consists of rational integers, each of absolute value at most $\exp(C(i+j+1))$. Its initial principal determinants are nonzero for unbounded orders $s$, and have absolute value at most $\exp(C's^2)$. At **every** order $m$ the rectangle with $0\le i<35m$, $0\le j<m$ has rank $m$, and gives a positive Gram integer at most $\exp(C''m^2)$.

There is a nonzero integer retaining every actual first central test in a complete prime window. Write $T=\prod_{3n<q<6n,\ q\equiv1\ (3)}q$ over primes, with $n$ large. A single integer polynomial $P^*$ of degree $n$ satisfies
$$
 I=L(P^*)/M_n\in\mathbf Z\setminus\{0\},\qquad
 |I|\le32760T^2,\qquad
 I\equiv7M_n^{-1}h_{q-1}\pmod {q^2}\quad(q\mid T).                              \tag{1}
$$
Thus the logarithmic height is linear in $n$. The nonzero multiples of $T^2$ allowed by this height still include the case when all the primary groups in the window are infinite.

## Global integrality and quadratic growth

For the actual equation $y^2=x^3+17$ with $dz=dx/(2y)$, Y. Ônishi, *Arithmetical power series expansion of the sigma function for a plane curve*, Proc. Edinburgh Math. Soc. 61(4) (2018), 995–1022, DOI [10.1017/S0013091517000463](https://doi.org/10.1017/S0013091517000463), proves Hurwitz integrality over $\mathbf Z[\mu']$ (Theorem 1.8 of the [author's version](https://arxiv.org/pdf/1510.03002), pp. 4–5). In genus one the only possibly halved coefficient is $\mu_1/2$. Specializing $\mu_1=\mu_2=\mu_3=\mu_4=0$, $\mu_6=17$ gives Hurwitz integrality of the physically normalized $\sigma$ over $\mathbf Z$. The ring of exponential generating series with all derivatives at zero integral is closed under differentiation and multiplication. Since $x\sigma^2=(\sigma')^2-\sigma\sigma''$, every $\sigma^{34}x^l=\sigma^{34-2l}(x\sigma^2)^l$, $0\le l\le14$, is Hurwitz integral. Now $7x^2P_4(x^3)\in\mathbf Z[x]$, so $7h_m\in\mathbf Z$ for all $m$. This includes inert primes and uses the raw derivatives; the [exceptional inert exponential in R301](../results/R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md) can have nonintegral Taylor coefficients. The same elliptic specialization is explicitly Theorem 2.10 of Ônishi's [*Universal elliptic functions* (2010)](https://arxiv.org/pdf/1003.2927); the cited 2018 published theorem supplies the integrality used here.

At the complex place the equianharmonic quasi-periods are $\eta(\lambda)=\pi\bar\lambda/\operatorname{area}(\Lambda)$, as in [R295, §58.1](../results/R295-original-s-holomorphic-witt-and-fixed-half-weight.md). Hence $|S(z)|e^{-\gamma|z|^2}$ for $\gamma=34\pi/(2\operatorname{area}(\Lambda))$ is continuous and lattice-periodic. It is bounded, and positive at some $z_0$. Its translates give a sequence along which $|S|$ has quadratic exponential growth. Cauchy's inequality on the circle $|z|=\sqrt m$ gives
$$
 |h_m|\le\exp\big(\tfrac12 m\log(2m)+O(m+1)\big) \quad(m\ge1).                   \tag{2}
$$
Only multiples of six occur in $S$. An exponential upper bound for the raw $|h_{6j}|$ as a function of $j$ would therefore bound $S$ by $\exp(O(1+|z|))$, contradicting the actual lower growth. In particular the ordinary formal generating series of $L(X^j)$ is not rational.

## A single arithmetic basis for the original measure

For every split $q>7$ use the ordinary unit $\Omega_q$ and the bounded measure of R295(2),(10). Put $h=(q-1)/6$. For every rational integer polynomial,
$$
 L(P)=7\int P((x/\Omega_q)^6)\,d\nu_q(x).
$$
The residue $a_q=\Omega_q^{1-q}\bmod q$ belongs to $\mathbf F_q^\times$. Indeed the $q$th iterate of the physical invariant derivation in characteristic $q$ is $A_qD_E$ for a scalar $A_q$ in the base field: the iterate is again an invariant derivation defined over that field. In the formal multiplicative trivialization $D_E=\Omega_q^{-1}(1+Z)\partial_Z$, and $((1+Z)\partial_Z)^q=(1+Z)\partial_Z$ in characteristic $q$. This proves $A_q=a_q$. Choose an integer lift of $a_q$ and put
$$
 Z_q(X)=X(X^h-a_q),\qquad d_q=h+1=(q+5)/6.
$$
For every $x\in\mathbf Z_q$ this polynomial at $(x/\Omega_q)^6$ is divisible by $q$ in the unramified integer ring. The factor $X$ includes nonunits, and the assertion uses no rational lift of $\Omega_q$ modulo $q^2$.

For degree $i\ge1$ use precisely the split primes $7<q\le i$, $q\ne13$. Put $m_{i,q}=\lfloor i/d_q\rfloor$ and $M_i=\prod q^{m_{i,q}}$ over these primes. Chebyshev's estimate pays $O(i)$ for the floor errors, and the fixed progression prime number theorem gives
$$
 \sum_{q\le i}m_{i,q}\log q=3i\log(2i)+O(i),
$$
since replacing $1/(q+5)$ by $1/q$ has a bounded weighted total error. In the integral monic basis $X^b Z_q(X)^k$, $kd_q+b=j$, $0\le b<d_q$, require that the coefficient of the degree-$j$ basis element be divisible by $q^{m_{i,q}-\lfloor j/d_q\rfloor}$. Its coordinate is the ordinary coefficient of $X^j$ plus an integer combination of higher coefficients. Set the top coefficient to one. In descending degree the Chinese remainder theorem allows each ordinary coefficient to have absolute value at most
$$
 B_{i,j}=\prod_{q\le i}q^{m_{i,q}-\lfloor j/d_q\rfloor}
        =\exp(3(i-j)\log(2i)+O(i)).
$$
All local divisibilities hold simultaneously, giving $P_i((x/\Omega_q)^6)\in q^{m_{i,q}}\mathcal O$ pointwise at each $q\mid M_i$. Other split primes need no factor. For products this proves $M_iM_j\mid L(P_iP_j)$; all other places are covered by raw Hurwitz integrality. For a term from degrees $b\le i,c\le j$, (2) bounds the log of its normalized absolute value from above by
$$
 3(b+c)\log(2(b+c))-3b\log(2i)-3c\log(2j)+O(i+j+1)\le O(i+j+1).
$$
Use $(b+c)\log(b+c)-b\log b-c\log c\le(b+c)\log2$ and the convention $0\log0=0$. Summing all terms proves the entry bound.

Both basis changes are triangular. The initial principal determinant is $\det(L(X^{i+j}))_{i,j<s}/\prod_{i<s}M_i^2$. To prove unbounded nonzero orders, suppose $r$ is the last such order, allowing the empty determinant. Choose the unique monic $A$ of degree $r$ with $L(X^i A)=0$ for $i<r$. If $k\ge r$ is the first subsequent nonzero index, use the monic basis $1,\ldots,X^{r-1},A,XA,\ldots,X^{k-r}A$. The cross block vanishes. The last square vanishes before its antidiagonal and has the nonzero value $L(X^kA)$ on its antidiagonal, by monicity. Thus the leading determinant of order $k+1$ is nonzero. If there is no such $k$, then $A$ gives a constant-coefficient recurrence, contrary to the quadratic growth proved above. The determinant expansion and entry bounds give the asserted upper bound.

## Retaining each actual first central digit

For (1) keep the above $M_n$ and use leading coefficient $13T^2$ in the same triangular construction. Also require
$$
 P^*\equiv X\pmod{13},\qquad
 P^*\equiv X^{(q-1)/6}\pmod{q^2}\quad(q\mid T)
$$
coefficientwise. All right-hand sides have degree strictly less than $n$, and the primes are disjoint from those in $M_n$. Modulus $13T^2B_{n,j}$ suffices at each lower step. Hence the coefficient bounds above for this first choice acquire at most $2\log T+O(n)$. Pointwise divisibility gives $I\in\mathbf Z$, and the archimedean bound yields $|I|\le T^2\exp(O(n))$. At $13$, $L(X)=7\cdot6!=5040$ is a unit, and $13\nmid M_n$, so $I\ne0$. The target congruences in (1) follow with the actual factorials and no period correction.

Now one may add any integral multiple of $13T^2M_nX$ to $P^*$, preserving all its prescribed congruences. The step for $I$ is $13\cdot5040T^2$. Take the representative nearest zero. It still has nonzero residue at $13$ and its absolute value is at most $32760T^2$. The multiplier used has absolute value at most $\exp(O(n))$, so the correction of the $X$ coefficient fits the prior bound, since $\log M_n=3n\log(2n)+O(n)$. Unconditional vanishing of the unit mass gives $q\mid h_{q-1}$. True whole-primary infinitude implies $\operatorname{ord}G_q\ge2$ by R295(5) and therefore $q^2\mid h_{q-1}$ by R295(7). This proves the simultaneous claim without converting a central moment condition into an unsupported rank defect.

## A polynomial Toda recursion for this exact source

Define $W_0=1$, $W_m(z)=\det(S^{(i+j)}(z))_{0\le i,j<m}$. Then
$$
 W_m(z)=\sigma(z)^{34m}F_m(x(z)),\qquad
 F_0=1,\quad F_1=x^2P_4(x^3),\qquad 0\ne F_m\in\mathbf Q[x],\quad\deg F_m\le17m.
$$
The recursion, with polynomial derivatives on the right, is
$$
 F_{m+1}F_{m-1}
    =4(x^3+17)(F_mF_m''-(F_m')^2)+6x^2F_mF_m'-34m x F_m^2.                    \tag{3}
$$
Indeed lattice translation multiplies $S$ by $e^{az+b}$ with its physical sigma multiplier. After factoring this scalar, the replacements $D^{i+j}\mapsto(D+a)^{i+j}$ are two triangular binomial changes with diagonal one. Thus $W_m$ acquires the $m$th power of the multiplier. Dividing by $\sigma^{34m}$ gives an elliptic function with only a pole at the origin of order at most $34m$. It is even since the total derivative parity is $m(m-1)$. As an even elliptic function regular away from the origin it is polynomial in $x$, and the rational Laurent expansions and $x=z^{-2}+\cdots$ give rational coefficients by highest-pole subtraction.

The derivatives of $S$ are independent over the constants, since otherwise a constant-coefficient differential equation would make $S$ an exponential polynomial, contradicting its quadratic growth. The Wronskian of any finite independent family of analytic functions is not identically zero: make the initial vanishing orders distinct by elimination, then use the nonzero Vandermonde in those orders. Hence all $F_m$ are nonzero. The Desnanot–Jacobi identity gives $W_{m+1}W_{m-1}=W_m W_m''-(W_m')^2$ in the Abel coordinate. Only the final row contributes to the first derivative of a consecutive Wronskian, and differentiating that minor by columns gives the second derivative. Now $D^2\log\sigma=-x$, $(Dx)^2=4(x^3+17)$ and $D^2x=6x^2$ give (3).

Writing $d_m=\deg F_m$, $a_m=\operatorname{lc}F_m$, $k_m=34m-2d_m=\operatorname{ord}_0W_m$, if $k_m>0$ the highest right coefficient in (3) is $-k_m a_m^2$ of degree $2d_m+1$. Hence $a_{m+1}a_{m-1}=-k_ma_m^2$ and $k_{m+1}+k_{m-1}=2k_m-2$. At $k_m=0$ the full polynomial recursion retains the following terms. $W_m(0)$ equals the coefficient of $x^{17m}$, zero when this degree is absent.

Equivalently, use the derivation on $\mathbf Z[1/7][x,y,\zeta]/(y^2-x^3-17)$ with $Dx=2y$, $Dy=3x^2$, $D\zeta=-x$ and the linear operator $D+34\zeta$. Starting with $7F_1$, form $v_j=(D+34\zeta)^j(7F_1)$. Their Hankel determinant $A_m=\det(v_{i+j})$ is invariant under $\zeta\mapsto\zeta+c$ for every constant $c$, by the same unipotent transformations. It has no $\zeta$ dependence, and $(y,\zeta)\mapsto(-y,-\zeta)$ gives even parity. The reduced ring is free on $1,y$ over $\mathbf Z[x,\zeta]$ for this integer initial polynomial, and its even part after removing $\zeta$ is $\mathbf Z[x]$. Evaluating $\zeta=\sigma'/\sigma$ gives $A_m=7^m F_m\in\mathbf Z[x]$. Thus (3) on the scaled polynomials is an exact division in $\mathbf Z[x]$. This argument applies also to both rank-zero R307 polynomials in the same frame. The content is a factor of every coefficient; divisibility of only the leading coefficient or a specified value does not supply polynomial content.

Let $H_s^{(v)}=\det(h_{6(i+j+v)})_{0\le i,j<s}$. At the origin the full matrix pairs residue class $b$ only with $-b\bmod6$. At $m=6s$ the zero class gives $H_s^{(0)}$ and each other class gives $H_s^{(1)}$. At $m=6s+1$ only the zero block gains a row and column. Grouping row and column indices simultaneously introduces no sign. The two swaps of size-$s$ column classes have total sign $(-1)^{2s^2}=1$. Thus, including vanishing cases,
$$
 W_{6s}(0)=H_s^{(0)}(H_s^{(1)})^5,\qquad
 W_{6s+1}(0)=H_{s+1}^{(0)}(H_s^{(1)})^5.
$$
These identities do not identify each factor by division at a zero. A. Zhedanov's elliptic Toda formula starts from a shifted sigma quotient and consecutive derivatives. That specific formula supplies no closed evaluation for the present degree-$34$ section sampled every six derivatives. [Zhedanov, original paper](https://arxiv.org/abs/0712.0058)

## A strictly positive Gram integer at every size

The rectangle $K_{ij}$ with $0\le i<35m$, $0\le j<m$ is obtained from the raw rectangle $h_{6(i+j)}$ by invertible triangular rational operations and constant scaling. A nonzero column relation in the latter would give $U(z)=\sum_{j=0}^{m-1}b_j D^{6j}S(z)$ whose derivatives of orders $0,6,\ldots,6(35m-1)$ all vanish at zero. Only multiples of six occur. This $U$ is nonzero by independence of the first $r=6m-5$ consecutive derivatives. Complete it to a basis of their span. The Wronskian of that basis is $W_r$ times a nonzero scalar. If $v=\operatorname{ord}_0U$, its Wronskian column has order at least $v-r+1$ when this is positive. By the polynomial formula $\operatorname{ord}_0W_r\le34r$. Hence $v\le35r-1<6(35m)$, contradicting the alleged vanished window. The integer matrix has full rank. Cauchy–Binet gives
$$
 0<\det(K^{\mathsf T}K)\le\exp(Cm^2)
$$
by the entry bounds and the $O(m)$ row count. The lattice of its columns has covolume $\sqrt{\det(K^{\mathsf T}K)}$. Minkowski's second theorem and the lower bound one for all its Euclidean successive minima give, for each fixed $0<\theta<1$, at least $\lfloor\theta m\rfloor$ independent integral column combinations all of whose $35m$ coordinates have magnitude at most $\exp(C_\theta m)$. This rectangle does not by itself force any of the moving central tests in (1) to succeed.


## Reproducible exact computation

The companion [integer polynomial and independent Abel-jet script](../scripts/check-entire-theta-toda.py) implements (3) on $A_N=7^NF_N$ and compares its coefficient of $x^{17N}$ with a separately constructed exact raw-derivative determinant at every computed order. It also computes the two actual rank-zero polynomials in [R307, (3)](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). The initial parameters are `--max-n 24 --prime-bound 97`. The public workflow is `.github/workflows/rank2-sha-entire-theta-toda.yml`; only the script, parameters, run receipt and output hash are retained. The proofs above do not use a finite computation to assert an infinite family or a valuation pattern.
