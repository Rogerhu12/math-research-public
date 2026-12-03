# R51. Fixed rational traces and the original ordinary first digit

Put $E=E_1$, $\omega=dx/(2y)$ and $D=d/\omega$. Fix one of the two original functions $R=R_d$, $d\in\{137,219\}$, with exactly the marks and normalization of R17, R28 and R46. Write
$$
 f=D\log R,\qquad \operatorname{div}(R)=\sum_{T\in S}n_T[T].
$$
The fixed support has order prime to every sufficiently large study prime. Its multiplicities satisfy $n_{-T}=-n_T$. The original rank-two central identity gives $f(O)=0$, and $f$ is even.

We prove an exact characteristic-zero trace formula and then an order-$p$ formula for the original pure quadratic coefficient. The latter retains its original weights. Nonconstancy of the fixed functions in this formula is not a proof of nonvanishing of its finite sum.

## 1. A finite collection of fixed rational functions

Use the coordinate $U$ on the fixed universal vector extension from R49, evaluated on the unique torsion lift whenever its argument is torsion. In the complex uniformization it is
$$
 U(z)=\zeta(z)-c\bar z,\qquad c=\pi_{\rm real}/\operatorname{area}(\mathbf C/\Lambda).
$$
This expression specifies the algebraic coordinate and its values. A combination below whose residues sum to zero is an elliptic rational function on $E$.

The logarithmic derivative with the displayed divisor is
$$
 f(Z)=\sum_T n_T U(Z-T).                                    \tag{1}
$$
The two sides have the same simple poles and residues, so their difference is constant. The right side has mean zero on the complex torus. So does the left side: it is twice the holomorphic derivative of the periodic locally integrable function $\log|R|$, whose derivative has integral zero. The constant is zero. Evaluating at $O$ gives
$$
                 \sum_T n_TU(T)=0.                         \tag{2}
$$
This is also the fixed marked-function identity of R12.

Let $p>3$ be a sufficiently large ordinary prime. Use the R46 convention $p=\pi\bar\pi$, with $\pi$ a local unit and $[\pi]$ the degree-$p$ etale isogeny. It permutes $S$; denote the permutation by $\sigma$. Put $\epsilon=\chi_d(p)$. The original norm relation gives
$$
 n_{\sigma^{-1}T}=\epsilon n_T,\qquad
                       [\pi]_*f=\epsilon\pi f.             \tag{3}
$$
Only finitely many permutations $\sigma$ occur as $p$ varies, since the marks are fixed.

For $a,b\ge0$ with $a+b\le2$, define $F_{a,b}^{\sigma}$ to have at most simple poles at $S$, residue
$$
                         n_TU(T)^aU(\sigma^{-1}T)^b
$$
for $F_{a,b}^{\sigma}\omega$ at $T$, and value zero at $O$. These conditions define a unique rational function. The residue sum is zero: for degree zero use $\sum n_T=0$; for degree one use (2) and the permutation in (3); for degree two pair $T$ with $-T$. The residue exact sequence on a genus-one curve gives existence, and its one-dimensional holomorphic kernel gives uniqueness after fixing the value at $O$.

Explicitly it is
$$
 F_{a,b}^{\sigma}(Z)=
 \sum_T n_TU(T)^aU(\sigma^{-1}T)^b
                             \bigl(U(Z-T)+U(T)\bigr).       \tag{4}
$$
The zero sum of the coefficients cancels the antiholomorphic part; the expression is elliptic with the required residues and value at $O$. All torsion values of $U$ are algebraic, so it is defined over a fixed field of tame marks. Its parity is $(-1)^{a+b}$. In particular
$$
 F_{0,0}^{\sigma}=f,\qquad F_1=F_{1,0}^{\sigma},\qquad
                              F_2=F_{2,0}^{\sigma}
$$
are independent of $\sigma$. The functions (4) form a finite collection independent of $p$. Outside a finite set of primes their coefficients are integral and their indicated poles remain disjoint.

## 2. Exact trace and derivative identities

Let $\psi_\pi$ be the division function in the R49 normalization. Set
$$
 u_\pi=D\log\psi_\pi=\pi U(\pi Z)-pU(Z),\qquad
                    Du_\pi=p x-\pi^2x\circ[\pi].            \tag{5}
$$
These are rational-function identities: the antiholomorphic terms cancel since $\pi\bar\pi=p$. For any rational $g$ put $\mathcal{T}_j[g]=[\pi]_*(u_\pi^j g)$, the ordinary field trace, with no division by $p$.

For $j=0,1,2$,
$$
 \mathcal{T}_j[f]
 =\epsilon\pi\sum_{k=0}^j {j\choose k}\pi^{j-k}(-p)^k
                             F_{j-k,k}^{\sigma}+C_{j,p},
 \qquad C_{0,p}=C_{1,p}=0.                                 \tag{6}
$$
The remaining $C_{2,p}$ is an integral constant.

Here is a verification at every possible pole. At nonzero $A\in E[\pi]$, the principal part of $u_\pi$ is $1/z$ in the invariant parameter centered at $A$; at $O$ it is $(1-p)/z$. The possible pole coefficient at $O$ in $\mathcal{T}_1[f]$ is
$$
 \pi\left(\sum_{A\in E[\pi]}f(A)-pf(O)\right)=0
$$
by (3). The possible double-pole coefficient for $\mathcal{T}_2[f]$ is
$$
 \pi^2\left(\sum_{A\in E[\pi]}f(A)+((1-p)^2-1)f(O)\right)=0.
$$
This trace is even, so its possible simple pole also vanishes. The fixed support is disjoint from $E[\pi]$.

At $\pi T$ the residue relative to $\omega$ is
$$
 \pi n_Tu_\pi(T)^j=\pi n_T\bigl(\pi U(\pi T)-pU(T)\bigr)^j.
$$
Relabel by $\pi T$ and use (3). These are precisely the residues of (6), so the difference is constant. Equation (3) gives $C_{0,p}=0$, and oddness gives $C_{1,p}=0$. The integral local expansions for the finite etale isogeny show that cancellation of the principal parts at $O$ leaves an integral constant $C_{2,p}$; the other functions have only fixed tame denominators. Hence
$$
 \mathcal{T}_0[f]\equiv\epsilon\pi f,\quad
 \mathcal{T}_1[f]\equiv\epsilon\pi^2F_1,\quad
 \mathcal{T}_2[f]\equiv\epsilon\pi^3F_2+C_{2,p}\pmod p.       \tag{7}
$$

For every $j\ge1$ there is also the exact identity
$$
 \mathcal{T}_j[Dg]
 =\pi D\mathcal{T}_j[g]+j\pi^2x\,\mathcal{T}_{j-1}[g]
                                  -jp\,\mathcal{T}_{j-1}[xg]. \tag{8}
$$
Differentiate each inverse branch of $[\pi]$, which multiplies its derivative by $\pi^{-1}$, and apply the product rule with (5). The last term is retained in characteristic zero: it cannot first be dropped modulo $p$ and then divided by $p$.

## 3. The original pure coefficient on points of order p

For $A\in E[\pi]\setminus\{O\}$ set
$$
                M(A)=pU(A),\qquad
                L(A)=\frac{\log U(A)}{\log(1+p)}.           \tag{9}
$$
Use the unramified logarithm with $\log p=0$ and logarithm zero on Teichmuller roots. R49 proves that $M(A)$ is a unit and $L(A)$ is integral. These are values at the original torsion lift, not at an arbitrary section. Fixed tame extensions are unramified after the finite exclusions above.

Let $a_d$ be the coefficient of $X^2$ in the actual original local class of R45, in the axes and integral Coates--Wiles coordinate of R46. Then
$$
 \boxed{\displaystyle
 \operatorname{CW}_d(a_d)\equiv
 \frac{(p-1)\epsilon}{2\pi}
 \sum_{A\in E[\pi]\setminus\{O\}}
 \left(
 f(A)L(A)^2-\frac{2F_1(A)L(A)}{M(A)}
                       +\frac{F_2(A)}{M(A)^2}
 \right)\pmod p .}
                                                               \tag{10}
$$
The accompanying first-moment identity is
$$
 \sum_{A\ne O}f(A)=0,\qquad
 \sum_{A\ne O}\left(f(A)L(A)-\frac{F_1(A)}{M(A)}\right)=0\pmod p.
                                                               \tag{11}
$$
The functions $f,F_1,F_2$ are fixed independently of $p$. Only the actual order-$p$ torsion arguments and their values in (9) vary.

Here is the proof, including the constants in the original logarithmic weights. Choose the actual primitive point $Q_2\in E[\pi^2]$ of R46 and put
$$
              W=\pi Q_2,\qquad T=pQ_2=\bar\pi W.
$$
On reduction, $u_\pi(Z+T)-u_\pi(Z)$ is the nonzero constant $\kappa_T$ from R49. The addition formula for $U$ and $\pi T=0$ give
$$
 u_\pi(Z+T)-u_\pi(Z)
       =-p\bigl(U(T)+\text{the addition slope at }(Z,T)\bigr).
$$
Choose a generic integral $Z$ away from the poles on reduction. Its slope is integral, so
$$
               \kappa_T\equiv-pU(T)\equiv-\pi M(W)\pmod p. \tag{12}
$$
For the last equality, put $a_p=\pi+\bar\pi\in\mathbf Z$. On $E[\pi]$, $[\bar\pi]=[a_p]$. R49 gives $M([a_p]W)\equiv a_pM(W)$, while $a_p\equiv\pi\bmod p$.

Write each unit modulo $p^2$ uniquely as $v=r+ps$ with $1\le r<p$ and $s\bmod p$, and set $\ell(v)=\log(v)/\log(1+p)$. The exact first-digit identity of R49 is
$$
 \ell(v)\equiv\frac{u_\pi(vQ_2)}{r\kappa_T}
                +A_r-\frac{u_\pi(Q_2)}{\kappa_T},\qquad
 A_r=\ell(r)-\frac{\pi D\log\psi_r(W)}{r^2\kappa_T}.        \tag{13}
$$
It follows from $\ell(r+ps)=\ell(r)+s/r\bmod p$, translation by $sT$, and the commuting division-function identity
$$
 r\,u_\pi(rZ)-r^2u_\pi(Z)
       =\pi D\log\psi_r(\pi Z)-pD\log\psi_r(Z).
$$
At $Z=Q_2$, the last logarithmic derivative is integral: its reduction is away from $r$-torsion and $O$. This proves (13) directly.

The identity $D\log\psi_r(W)=rU(rW)-r^2U(W)$, (12), and R49's congruence $U(rW)/(rU(W))\equiv1\bmod p$ give
$$
 \begin{split}
 A_r&\equiv\ell(r)+\frac{U(rW)/(rU(W))-1}{p}\\
    &\equiv L(rW)-L(W)\pmod p.                            \tag{14}
 \end{split}
$$
The last equality uses $\log(1+px)/\log(1+p)\equiv x\bmod p$; all displayed divisions are integral.

At $m=2$, R46's formula for this same original coefficient is
$$
 \operatorname{CW}_d(a_d)\equiv
 (p-1)\pi^{-2}\sum_{v\in(\mathbf Z/p^2)^\times}
                 J(\ell(v))f(vQ_2)\pmod p,\qquad
                           J(X)={X+2\choose2}.             \tag{15}
$$
Here $(\epsilon/\pi)^2=\pi^{-2}$. The original local class belongs to $I^2$. The zero and first moments in R49, for this actual function and frame, give
$$
       \sum_v f(vQ_2)=\sum_v\ell(v)f(vQ_2)=0\pmod p.        \tag{16}
$$
Thus $J(\ell)$ in (15) may be replaced by $\ell^2/2$, and the common constant $-u_\pi(Q_2)/\kappa_T$ in (13) may be removed from the squared weight.

For fixed $r$, the $p$ points $(r+ps)Q_2$ are exactly the $[\pi]$-fiber over $rW$. Squaring the remaining part of (13) and summing on this fiber gives
$$
 \frac{\mathcal{T}_2[f](rW)}{r^2\kappa_T^2}
 +\frac{2A_r\mathcal{T}_1[f](rW)}{r\kappa_T}
                             +A_r^2\mathcal{T}_0[f](rW).  \tag{17}
$$
In the subsequent sum on $r$, $C_{2,p}$ disappears because
$\sum_{r\in\mathbf F_p^\times}r^{-2}=0$ for $p>3$. Also $M(rW)\equiv rM(W)\bmod p$. Hence (7), (12) and (14) turn the complete sum (17) into
$$
 \epsilon\pi\sum_{A\ne O}
 \left(
 f(A)(L(A)-L(W))^2
 -\frac{2F_1(A)(L(A)-L(W))}{M(A)}
 +\frac{F_2(A)}{M(A)^2}
 \right).                                                \tag{18}
$$
The unsquared fiber calculation and (16) give
$$
 \sum_{A\ne O}\left(f(A)(L(A)-L(W))
                            -\frac{F_1(A)}{M(A)}\right)=0\pmod p.
$$
Equation (3) evaluated at $O$ gives $\sum_{A\ne O}f(A)=0$ exactly. These prove (11), and remove both terms containing $L(W)$ in (18). Multiplication by $(p-1)/(2\pi^2)$ from (15) proves (10). No discrete representative term $\ell(r)$ or undetermined period remains.

## 4. Consequence and remaining question

A nonzero right side of (10), for either original $d$, makes its actual pure quadratic coefficient a unit modulo $p$. The integral usual-Selmer comparison of R34 then gives $\Sha(E_d/\mathbf Q)[p^\infty]=0$ at that prime, with the original ordinary Kummer conditions.

The converse is not asserted. A finite nonzero coefficient can have positive $p$-adic valuation, and R45's mixed coefficient can detect finiteness when the pure coefficient vanishes. Formula (10) has not been proved nonzero for infinitely many $p$. In particular (6) does not replace one weighted sum by a pointwise identity on all torsion. The remaining horizontal question is the nonvanishing of the actual sum (10), or of the complete all-depth pure/mixed expression in R46 and R49.

