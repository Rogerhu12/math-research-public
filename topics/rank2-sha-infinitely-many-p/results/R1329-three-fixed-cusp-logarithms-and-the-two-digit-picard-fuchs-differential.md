# R1329 — 三个固定尖点对数与两位 Picard–Fuchs 微分

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-three-fixed-cusp-logarithms-and-the-two-digit-picard-fuchs-differential.md)。以下保留全部证明正文。

# A two-digit rational Picard–Fuchs differential with only three logarithmic residues

Use the two original modular maps for the cubic packet of $E_{-648}$ on the common fixed marked disk of $y^2=x^3+tx+1$. In the coordinates of [the uniform Picard–Fuchs lattice](R1299-the-uniform-picard-fuchs-jet-lattice-of-the-two-original-heegner-maps.md), write $f(t)\,dt=dL_B(t)$ for the full projected numerator. The eigenperiods are $A(0)=B'(0)=1$, $A'(0)=B(0)=0$, and $\tau=B/A$. Here one applies the full old toric projector before taking a jet. Its cubic stabilizer gives $f\in t^2\mathcal O[[t]]$. A six-term expression which agrees only in weights divisible by six need not have this order term by term or as a raw germ. The indices $p-\varepsilon$ used below are all divisible by six. The fixed nonmaximal return permits the same calculation after pulling back by the actual reverse three-isogeny and its fixed tangent scalar, as in [the conductor-three branches](../notes/2026-12-08-the-conductor-three-heegner-return-and-the-full-nonmaximal-first-shell.md).

For a sufficiently large $p$, put $\varepsilon=(\frac{-3}{p})$, $j_0=0$ for $\varepsilon=1$ and $j_0=1$ otherwise, and $\nu=1+j_0$. Put $c=-27/4$ and work over the fixed coefficient field enlarged by the roots of $r^3=c$, at a place over $p$. The following formulas are unchanged by unramified scalar extension. The two period solutions of
$$
 \mathcal P=(\Delta\,\partial_t)' +7t/4,\qquad \Delta=27+4t^3
$$
have Wronskian $27/\Delta$. Here $(\Delta\,\partial_t)'$ means the operator $v\mapsto (\Delta v')'$. Choose $D=A$ if $\varepsilon=1$ and $D=B$ otherwise. Then
$$
             d(\tau^\varepsilon)=\frac{\varepsilon\,27}{\Delta D^2}\,dt.       \tag{1}
$$
We give the complete logarithmic and rational pieces of the range of (1) entering the original two-digit criterion. Only the logarithmic piece has fixed pole support on the base line. The rational part and its product with the fully projected numerator remain in that criterion.

## A global polynomial solution to precision two

For the odd integers $n=p,7p$, set
$$
 H_n=[x^{n-1}](../notes/x^3+tx+1)^{(n-1)/2},\qquad
 d_n=n-1-3\lceil(n-1)/4\rceil .
$$
The degree of $H_n$ in characteristic zero is $d_n$. Indeed if its $t^j$ term has multiplicities $i,j,k$, necessarily $3i+j=n-1$ and $i+j+k=(n-1)/2$. To maximize $j$ one takes the least admissible $i=\lceil(n-1)/4\rceil$. All its exponents are $n-1\bmod3$. For $p$ the nonzero characteristic-zero multinomial coefficients of $H_p$ are units modulo $p$. In particular $h=[t^{j_0}]H_p$ is a unit. For $n=p$ and $7p$, $d_n=(n-1)/4$ when $n=1\bmod4$ and $d_n=(n-7)/4$ when $n=3\bmod4$.

Define $D_*=[D]_{\le d_{7p}}$ by truncating the actual characteristic-zero eigenperiod. Its coefficients are integral at $p$. More precisely
$$
 D_*\equiv H_p/h\pmod p,\qquad \mathcal P D_*\equiv0\pmod{p^2}
                       \quad\hbox{on the whole affine line}.                \tag{2}
$$
To see this, the ratio of the successive nonzero Taylor coefficients $u_j=[t^j]D$ is
$$
 \frac{u_{j+3}}{u_j}=-\frac{(4j+1)(4j+7)}{108(j+2)(j+3)},\qquad
 j\equiv j_0\bmod3,\quad u_{j_0}=1.
$$
No denominator here has $p$-valuation on this progression through $d_{7p}$ for sufficiently large $p$. The possible indices $j=p-2,p-3$ have the wrong residue modulo three, and $d_{7p}<2p-4$. If $4j+1$ or $4j+7$ is a multiple $bp$, then $b=1\bmod3$, and $b$ is odd. Through the last index $d_{7p}$ only $b=1,7$ occur. For each of these values exactly one of the two numerators is divisible by four after subtracting $1$ or $7$, and its corresponding $j$ is $d_{bp}$. Thus $u_j$ is integral throughout, and $p\mid u_j$ for $j>d_p$ in this range. The multinomial ratio for $H_p$ is
$$
 \frac{(p-1-j)(p-1-4j)(p-7-4j)}
 {108(j+1)(j+2)(j+3)}.
$$
Below $d_p$ its reduction agrees with the ratio for $D$. This proves the first identity in (2). In $\mathcal P D_*$ only the unmatched highest monomial remains. Its coefficient is $(4d_{7p}+1)(4d_{7p}+7)u_{d_{7p}}/4$. It contains both numerator factors at the two distinct steps, giving the second identity in (2). This argument bounds the actual low jet used below and does not assert integrality of all coefficients of $D$.

The reduction of $H_p$ is squarefree and has no zeros at the three cusps. For a repeated zero away from $\Delta=0$, the differential equation $\mathcal P H_p=0\bmod p$ with zero value and zero derivative forces every derivative up to its degree $d_p<p$ to vanish. At a cusp write $r=-3e^2$, $e^3=1/2$. Then the nodal cubic is $(x-e)^2(x+2e)$, and
$$
 H_p(r)=(3e)^{(p-1)/2}\pmod p.
$$
Indeed $(x-e)^{p-1}=\sum_{i=0}^{p-1} e^i x^{p-1-i}$ there. These are also true when $j_0=1$, for which the zero at the center $t=0$ is simple.

## Every finite residue, and the polynomial part at infinity

Put $R=\mathcal O/p^2$. After one unramified extension at this prime, Hensel lifting gives a root $s$ in $R$ of $D_*$ for each of the $d_p$ distinct roots of $H_p$. Write $W=\prod_s(t-s)$. Polynomial division by the pairwise comaximal monic factors gives $D_*=VW$, with $\bar V$ a nonzero constant. Thus $V^{-2}$ is a polynomial in $R[t]$, and reducing a constant lift $v$ of $\bar V$ gives the explicit inverse square $v^{-2}-2v^{-3}(V-v)$ there. In particular all the following partial fractions are over integral coefficient rings.

Take the rational differential $K_*\,dt=\varepsilon27\,dt/(\Delta D_*^2)$ over $R$. At a root $s$ its double-pole coefficient is
$$
 b_s=\frac{\varepsilon27}{\Delta(s)D_*'(s)^2}.
$$
The simple coefficient equals $-\varepsilon27\,(\mathcal P D_*)(s)/(\Delta(s)^2D_*'(s)^3)=0$ by (2). The formula includes all supersingular roots of $H_p$ and includes $s=0$ when $p$ is inert. At $r^3=c$ its simple coefficient is
$$
 \frac{\varepsilon27}{\Delta'(r)D_*(r)^2}=\gamma_p r^\nu,\qquad
 \gamma_p\in R^\times .                                                    \tag{3}
$$
Indeed $D_*(\omega t)=\omega^{j_0}D_*(t)$ for $\omega^3=1$. The left side transforms by $\omega^{-2-2j_0}=\omega^\nu$, so the same $\gamma_p$ occurs at every cusp. Modulo $p$ the residue is explicitly $\varepsilon h^2(2e^p)^{-1}=\varepsilon h^2(-r/3)^p$, using the nodal value above. Only the common multiplier in (3) need be calculated at precision two.

The complete partial fraction identity is therefore
$$
 K_*=\Pi_p(t)+\sum_s\frac{b_s}{(t-s)^2}
                 +\gamma_p\sum_{r^3=c}\frac{r^\nu}{t-r}.                 \tag{4}
$$
Here $\Pi_p$ is the polynomial part of $K_*$ at infinity. Its reduction vanishes and its degree is at most $d_{7p}-3d_p-3$: the numerator $V^{-2}$ has degree at most $d_{7p}-d_p$, while the denominator $\Delta W^2$ has degree $3+2d_p$ with unit leading coefficient. This bound is $p-4$ when $p=1\bmod4$ and $p+2$ when $p=3\bmod4$. A primitive of the full polynomial might thus require division by $p$ at $t^{p-1}$. In the original coefficient only a shorter primitive is used, as follows.

Define
$$
 \begin{split}
 C_\nu(t)&=\sum_{r^3=c}r^\nu\log(1-t/r),\\
 R_p(t)&=-\sum_s b_s/(t-s)+\int_0^t[\Pi_p(v)]_{\le p-4}\,dv-c_0 .
 \end{split}
$$
Choose $c_0$ to remove the Laurent constant term of the expression defining $R_p$. Logs in this identity mean Taylor coefficients through the indicated window, never evaluation at a pole. These coefficients are well defined modulo $p^2$ since none of their indices is a multiple of $p$. The construction descends to the original coefficient ring by Galois symmetry. The derivative of the right side of (4) after integration agrees with (1) through $t^{p-4}$: $D_*$ is the actual truncation up to $d_{7p}$, so replacing $D$ by $D_*$ affects no such coefficient even after division by its square, whose possible pole at the origin is of order two. Integrating coefficientwise, fixing the constant, gives
$$
 \tau^\varepsilon=R_p(t)+\gamma_p C_\nu(t)\pmod{p^2}
       \qquad\text{coefficientwise through degree }p-3.                   \tag{5}
$$
At the inert center $b_0=-1$, and the term $-b_0/t$ is the required $1/t$. Both true Laurent series have zero constant: their exponents are all $\varepsilon\bmod3$, which is nonzero.

## The original necessary condition

Write $V_p(t)=R_p(t)+\gamma_p C_\nu(t)$. The two positive-weight readings of the original quotient, or [their joint fixed-series form](../notes/2026-12-08-the-complete-third-digit-at-conductor-three-from-two-fixed-series.md), give for all sufficiently large $p$ with infinite usual primary group
$$
 [t^{p-1}]\, f(t) V_p(t)
       \bigl(1-\varepsilon p\log(t^{-\varepsilon}V_p(t))\bigr)=0
                                                      \qquad\bmod p^2.     \tag{6}
$$
Indeed $m=p-\varepsilon$ gives $m h_{B,m}=\operatorname{Res}_{t=0}\tau^{-m}f\,dt$. In this expression $t^{-p}$ selects coefficient $p-1$, and $(\tau/t)^{-p}\equiv1-p\log(\tau/t)$ to the required length. The physical numerator $f$ starts in degree at least two. For $\varepsilon=1$, $f V_p$ begins in degree at least three, so its logarithmic multiplier only uses terms through degree $p-4$, for which (5) supplies the extra degree of $V_p$ needed after division by $t$. For $\varepsilon=-1$, the product starts in degree at least one, and the multiplier uses terms through $p-2$ of $tV_p$, again supplied by (5). All such logarithms have integral coefficients in these ranges. In particular the possible term $t^p/p$ in the primitive at infinity can contribute to neither coefficient.

The same two-dimensional space of fixed logarithms records the cubic cusp orientations at both types of prime. The supersingular poles in $R_p$ are still present and are multiplied by the actual projected differential. Moreover the factor $p\log(t^{-\varepsilon}V_p)$ contains the complete regularized period, including its rational part. Thus (6) gives a specified rational-function and three-cusp calculation at each prime. It has not established nonvanishing of that coefficient at infinitely many primes.

## The cusp scalar in the actual ordinary Frobenius normalization

The two-digit value of the common multiplier in (3) has a closed form. Set $n=\lfloor p/12\rfloor$, $m=\lfloor7p/12\rfloor$, $N=n+m$, $\alpha=p/12-n$, $\beta=7p/12-m$ and $w=\alpha+\beta$. These are the two hypergeometric numerator parameters of the solution $D$ in either order. They are $1/12,7/12$ in the split case and $5/12,11/12$ in the inert case. The series variable is $t^3/c$, so at $r^3=c$ the recurrence gives precisely
$$
 S=\frac{D_*(r)}{r^{j_0}}
    =\sum_{k=0}^{m}\frac{(\alpha)_k(\beta)_k}{(w)_k k!}.
$$
All these denominators are units, since $w\equiv-N\bmod p$ and $m\le N<p$. View the sum as a polynomial in its two numerator parameters with the denominator parameter held fixed. As $\alpha+n=p/12$ and $\beta+m=7p/12$, its mixed difference upon moving these arguments to $-n,-m$ vanishes modulo $p^2$. Apply the terminating Chu–Vandermonde identity at the other three vertices. This gives
$$
 S\equiv \frac{(\beta)_m}{(w)_m}+
           \frac{(\alpha)_n}{(w)_n}-\frac{(w+m)_n}{(w)_n}
 \equiv \binom{N}{n}^{-1}
 \left(1+\frac p{12}(8H_N-H_n-7H_m)\right)\pmod{p^2}.                 \tag{7}
$$
Here $H_j=\sum_{i=1}^j1/i$. For the second equality, divide the first two fractions by the common value $(w+m)_n/(w)_n=(w+n)_m/(w)_m$. Their ratios are respectively $1+pH_m/12$ and $1+7pH_n/12$ modulo $p^2$. The common value itself is $\binom{N}{n}^{-1}(1+\frac{2p}{3}(H_N-H_m-H_n))$.

The correction in (7) can also be computed entirely from fixed cyclotomic numbers. We have $H_N\equiv H_{\lfloor p/3\rfloor}+3\mathbf1_{p=2\bmod3}$ by reversing the indices modulo $p$. For $k=1,4,7$ the following elementary formula holds:
$$
 H_{\lfloor kp/12\rfloor}\equiv
 \sum_{\zeta^{12}=1}\sum_{b=0}^{k-1}\zeta^{bp}
       \frac{1-\zeta^p-(1-\zeta)^p}{p}\pmod p.
$$
Indeed each $12j$ in the sum equals $i+bp$ with $1\le i\le p-1$. The additive filter for $i=-bp\bmod12$ has the indicated sign. The binomial expansion identifies $\sum_{i=1}^{p-1}\zeta^i/i$ with the displayed divided difference modulo $p$. This evaluates a normalization factor; an individual cyclotomic logarithm in this expansion is not the full Heegner coefficient.

In fact these harmonic corrections exactly cancel against the shifts of the three factorials to their fixed Morita gamma arguments:
$$
 S\equiv-\frac{\Gamma_p(1-\alpha)\Gamma_p(1-\beta)}
                      {\Gamma_p(1-w)}\pmod{p^2},\qquad
 \gamma_p\equiv\frac{9\varepsilon}{4c^\nu}
 \left(\frac{\Gamma_p(\alpha)\Gamma_p(\beta)}{\Gamma_p(w)}\right)^2
                                                          \pmod{p^2}.       \tag{8}
$$
For a self-contained check of the congruence, let $C=\Gamma_p(1+p)/\Gamma_p(1)\in1+p\mathbf Z_p$. In each block of $p$ consecutive factors the product of the nonmultiples of $p$ agrees with that of the first block modulo $p^2$, since $\sum_{i=1}^{p-1}1/i=0\bmod p$. From the defining integer products of $\Gamma_p$, followed by continuity, we obtain
$$
 \frac{\Gamma_p(1+k+py)}{\Gamma_p(1+k)}
       \equiv C^y(1+pyH_k)\pmod{p^2},
       \qquad 0\le k<p,\quad y\in\mathbf Z_p .
$$
Use $y=-1/12,-7/12,-2/3$ at $k=n,m,N$. The factors $C^y$ cancel and the factorial identity has the one minus sign in (8). For the second assertion use the reflection formula $\Gamma_p(z)\Gamma_p(1-z)=\pm1$ and square; then $r^{-2-2j_0-\nu}=c^{-\nu}$.

Let now $p$ split in $K$. In the prescribed ordinary embedding let $\alpha_B$ be the unit root of $T^2-a_p(B)T+p$ for the actual curve $B:y^2=x^3-8$, and write $\omega$ for physical Teichmüller lift. We obtain the more precise formula
$$
 \gamma_p\equiv-\frac{\omega(2)^{(p-1)/3}}3\,\alpha_B^2\pmod {p^2}.
                                                                         \tag{9}
$$
Use $q=p$ if $p=1\bmod12$ and $q=p^2$ if $p=7\bmod12$. Let $\chi=\omega_q^{-(q-1)/12}$ on $\mathbf F_q$, $\phi=\chi^6$ its quadratic character, and $J=\sum_x\chi(x)\chi^7(1-x)$. For the usual Gauss sum without a prefixed minus sign the [Gross–Koblitz formula, Theorem 1.7](https://annals.math.princeton.edu/1979/109-3/p06) gives the following. For $q=p$, $J=-\Gamma_p(1/12)\Gamma_p(7/12)/\Gamma_p(2/3)$. For $q=p^2$ the same two numerator arguments are interchanged by Frobenius and the denominator $2/3$ is fixed, giving $J$ equal to the negative square of that quotient. There is no power of the Gauss uniformizer because at both embeddings $1/12+7/12=2/3<1$. Since $9/(4c)=-1/3$, (8) gives $-J^2/3$ for $q=p$ and $J/3$ for $q=p^2$.

One has the exact Jacobi identity $J=\chi(4)^{-1}J(\chi^4,\phi)$. In detail, $J(\chi,\chi)=G(\chi)^2/G(\chi^2)$; substituting $y=4x(1-x)$ gives $J(\chi,\chi)=\chi(4)^{-1}J(\chi,\phi)$, as $1+\phi(1-y)$ counts the fiber. Cancelling nonzero Gauss sums yields the quadratic duplication $G(\chi)G(\chi\phi)=\chi(4)^{-1}G(\chi^2)G(\phi)$. Divide by $G(\chi^8)$ to obtain $J=\chi(4)^{-1}J(\chi^2,\phi)$. For a multiplicative character $\xi$, the substitution $x=1/u$ gives $\phi(1-1/u)=\phi(-1)\phi(u)\phi(1-u)$ and hence $J(\xi,\phi)=\phi(-1)J(\xi^{-1}\phi,\phi)$. Here $\phi(-1)=1$ and $(\chi^2)^{-1}\phi=\chi^4$, as required. Counting the points on $E_1:y^2=x^3+1$ gives $a_q(E_1)=-J(\chi^4,\phi)-\overline{J(\chi^4,\phi)}$: every nonzero cubic value has multiplicity $1+\chi^4+\chi^8$, with the zero handled separately. This Jacobi sum has complex squared magnitude $q$. The specified embedding makes it a $p$-adic unit by the preceding Gauss formula. Hence $J(\chi^4,\phi)$ is the negative of the unit Frobenius eigenvalue of $E_1$ over $\mathbf F_q$. At $q=p^2$ this eigenvalue is the square of the unit root over $\mathbf F_p$. Finally $\chi(4)^{-2}=\omega(2)^{(p-1)/3}$ for $q=p$, and $\chi(4)^{-1}$ equals the same value for $q=p^2$ because $(p+1)/2=1\bmod3$. The quadratic twist by $-2$ from $E_1$ to $B$ preserves the square of the unit root. This proves (9), including both ordinary ray classes and the old curve's actual Frobenius normalization. In particular multiplying $\gamma_p$ by the slope-one ratio $p/\alpha_B^2$ gives $-p\omega(2)^{(p-1)/3}/3$ modulo $p^3$.

For inert $p$, (8) still applies, but the two arguments of the Frobenius conjugate Gauss formula belong to the other pair. No extraction of a single Frobenius root is used there. At either type of prime the rational term $R_p$ and the full logarithmic multiplier in (6) continue to enter the same coefficient.
