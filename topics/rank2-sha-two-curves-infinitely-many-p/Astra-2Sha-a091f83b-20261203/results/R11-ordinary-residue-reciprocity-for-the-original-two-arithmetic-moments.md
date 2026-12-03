# R11：原二、三阶分点迹的任意精度有理留数公式

**已证明（中间结论）。** 2026-12-03。下文只证明原矩的精确有限留数表达；无穷多个研究素数的非消失尚未证明。

This gives a finite algebraic expression, including the moving terms, for the original low arithmetic coefficients modulo $p^A$ for every sufficiently large inert $p$. It does not establish that the resulting residues have a nonzero sum for infinitely many $p$.

Use the complete norm-fixed $R_*$, its unaveraged $f=(d\log R_*)/\omega$, and $M_f(U)=\mu_f(1_{\mathcal O^\times}\exp(NU\log\langle x\rangle))$, $N=p^2-1$. Write $H=H_1,J=J_1$ for the fixed rational functions in [the original trace formula](R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md), $M$ for the fixed integer annihilating all markings, and $k_0=-iM$. The fixed primitive $Q$ satisfies $dQ=-x\omega$, principal part $1/t$, and $Q(P)=E_1^*(P)$ on nonzero $p$-power torsion. Valuations below are normalized by $v(p)=1$; a congruence modulo $p^A$ means valuation at least $A$.

## A rational kernel and a uniformly small logarithm

For $m=p^n$ set $h_m=1+mM$ and define the elliptic rational functions
$
 U_m(Z)=\frac{\zeta(h_m Z)-h_m\zeta(Z)}{1-h_m},\qquad
 Y_m(Z)=\frac{(k_0m U_m(Z))^N}{p^p}.
$
If $P$ is any nonzero point in $E[mM]$, then $h_mP=P$ and $U_m(P)=E_1^*(P)$, by replacing $\zeta$ with the completed zeta in the multiplication difference. In particular $U_m(P)=Q(P)$ at primitive division points. The poles of $U_m$ are $E[h_m]$; the pole at any nonzero point in this set is simple. Its pole at $O$ also has order one. The apparent definitions in terms of the transcendental uniformizer give algebraic rational functions by the zeta multiplication formula.

Let $c_0=v(\Omega)=p/N$, $e_n=Np^{2(n-1)}$, $\epsilon_n=\nu/e_n$, $\nu=\operatorname{ord}_OH$, with the primitive dual period $\Omega$ used to define $M_f$. Increase the fixed exceptional set so that $c_0+\epsilon_1<1/2$, $2c_0+\epsilon_1<1$, and $p\ge7$. If $P_a$ corresponds to a unit $a\bmod p^n$, put
$
 z_a=k_0mQ(P_a)/\Omega,\qquad
 \eta_p=\Omega^N/p^p.
$
The exact center formulas of R8 give, for any integral lift $a$ and its local first-moment center $x_a^*$,
$
 \alpha_a=(-p)^{-n}H(P_a),\qquad
 z_a=x_a^*-\frac{mJ(P_a)}{\Omega H(P_a)},\quad
 v(z_a-a),v(x_a^*-a)\ge n-c_0-\epsilon_n .
$
Here $J$ is integral on the formal disk, as proved in the second-kind formula. Write $\delta=1-c_0-\epsilon_1>1/2$.
At level one, $v(z_a^N-1)\ge\delta$ since $v(z_a-a)\ge\delta$ and $a^N\in1+p\mathcal O$.
At every level $n\ge2$ one even has $z_a^N\in1+p\mathcal O_{\mathbf C_p}$.
Consequently $Y_p(T)/\eta_p$ differs from $1$ by valuation at least $\delta$ at every nonzero $p$-division point $T$.

In fact $Y_p(T)\equiv1$ in the residue field for each such $T$. To check this, set $t_1=t(T)$, of valuation $1/N$. On the good special fiber $[p](t)=-t^{p^2}$ because the $p^2$-Frobenius is $[-p]$ and $t$ is odd. Dividing the integral series $[p](t_1)=0$ by $pt_1$, and using its exact linear coefficient $p$, gives $t_1^N/p\equiv1$ in the residue field. Also $v(t_1^p)=p/N$ and
$
                 L(t_1^p)/t_1^p\equiv1
$
in that field. Indeed the coefficient of $t^b$ in the elliptic logarithm has valuation at least $-v_p(b)$. For $b\ge2$ with $p\nmid b$, the term after division by $t_1^p$ has strictly positive valuation. The $b=p$ coefficient is zero: on this square model $i^*\omega=i\omega$ and $t(iP)=it(P)$, so $L(t)$ has degrees $1\bmod4$, whereas $p=3\bmod4$. For all other $b$ divisible by $p$, $(b-1)p/N>v_p(b)$: if $v_p(b)=1$ use $b\ge2p$, and if $v_p(b)\ge2$ use $b\ge p^{v_p(b)}$. Formula (6) of [the second-kind calculation](R10-one-universal-second-kind-logarithm-for-the-original-two-arithmetic-moments.md), and $L(t_1)=0$, now give $pQ(T)/t_1^p\equiv-A_2$ in the residue field, with $A_2\in\mathbf Z_p^\times$. The residual values of $k_0,A_2$ belong to $\mathbf F_{p^2}^\times$. It follows that
$
       Y_p(T)=(k_0pQ(T)/t_1^p)^N(t_1^N/p)^p\equiv1 .
$

There is a simple way to strengthen this positive valuation uniformly to $\delta$. The average $y_p=N^{-1}\sum_{0\ne T\in E[p]}Y_p(T)$ lies in $\mathbf Q$: $U_p$ is in $\mathbf Q(E)$ by the zeta multiplication formula, $k_0^N\in\mathbf Q$, and the finite set is rational. The reduction just proved puts $y_p$ in $1+p\mathbf Z_p$, and the uniform level-one center estimate, averaged with unit denominator $N$, gives $v(y_p/\eta_p-1)\ge\delta$. Therefore
$
        v(\eta_p-1)\ge\delta,\qquad
        v(Y_m(P_a)-1)\ge\delta\quad(n\ge2).
$
No division-point choice or auxiliary algebraic scalar enters the rational test. Set $C_p=N^{-1}\log_p\eta_p$; it has valuation at least $\delta$, since $\delta>1/(p-1)$. The actual shifted moment
$
     I_{s,p}=\mu_f(1_{\mathcal O^\times}(C_p+\log\langle x\rangle)^s)
$
equals $M_f''(0)/N^2$ for $s=2$; for $s=3$ it equals $M_f'''(0)/N^3+3C_p M_f''(0)/N^2$. Thus if the second coefficient vanishes, the cubic evaluation is precisely the specified third derivative divided by $N^3$.

## Explicit accuracy

For $A\ge1$ take
$
        n=2A+2,\qquad J_0=4(A+n+3)=12A+20,\qquad
        L_{J_0}(X)=\sum_{j=1}^{J_0}(-1)^{j+1}X^j/j .
$
For $s=2,3$ set
$
               F_{s,A,p}(Z)=H(Z)
             \left(\frac{L_{J_0}(Y_m(Z)-1)}{N}\right)^s.
$
Then
$
             I_{s,p}\equiv(-p)^{-n}
                         \sum_{P\ {\rm of\ exact\ order}\ m}
                                 F_{s,A,p}(P)\pmod{p^A}.                    \tag{1}
$

To verify the uniform constants, first integrate the Taylor series of $(C_p+\log_p x)^s$ at the centers $x_a^*$ on each unit ball. The linear moments integrate to zero. Both $C_p$ and $\log_p x_a^*$ are integral for $n\ge2$. For $j=2,\ldots,p-1$ the $j$th Taylor coefficient is integral; in general its valuation is at least $-s\log_p j$. The centered-moment bound $n(j-1)-jc_0-(j-1)\epsilon_n$ of R8 therefore puts all higher terms in valuation at least $n-1$. For $j\ge p\ge7$ use $(j-2)(n-c_0-\epsilon_n)\ge3\log_p j$. The expansion converges on the whole addressed ball, allowing integration term by term.

On replacing $x_a^*$ by $z_a$, all terms quadratic or higher in their difference still have valuation at least $n-1$ after multiplication by $\alpha_a$: the difference has valuation at least $n-c_0-\epsilon_n$, the mass has valuation $-n+\epsilon_n$, and all logarithmic coefficients of degrees below $p$ are integral. The degree-one terms sum, modulo the same error, to
$
 (-1)^n(s/\Omega)\sum_a J(P_a)
                    (C_p+\log\langle a\rangle)^{s-1}/a .
$
Indeed replacing $x_a^*$ by its integral lift $a$ in this last bounded Lipschitz function costs valuation at least $n-c_0-\epsilon_n$ before division by $\Omega$. Partition $a$ modulo $p^k$, $k=\lfloor n/2\rfloor$. The test $g(a)=(C_p+\log\langle a\rangle)^{s-1}/a$ has integral values and Lipschitz constant at most one on each unit residue disk. Replacing $g$ by a representative value on the small class thus costs valuation at least $k$ in the unnormalized sum. The remaining sum of $J(P_a)$ on each class is a complete $[p^{n-k}]$-fiber trace of an integral analytic function, hence has valuation at least $n-k$ by the integral trace computation. We obtain precision at least $\lfloor n/2\rfloor-c_0$ after division by $\Omega$, in particular at least $A$.

Finally $N^{-1}\log_p(Y_m(P_a))=C_p+\log_p z_a$. The difference between $\log(1+X)$ and $L_{J_0}(X)$ for $v(X)\ge\delta>1/2$ has valuation at least $(J_0+1)/2-\log_p(J_0+1)$: the function $j/2-\log_p j$ is increasing for $j\ge2$. Taking powers costs nothing since both series values are integral. Subtracting $n$ to allow for the mass leaves precision at least $A$, since $\log_p(J_0+1)\le(J_0+1)/4$ for $p\ge7,\ J_0+1\ge 4$. This proves (1).

## All the local terms as ordinary algebraic residues

Let $D_m=\psi_m/\psi_{m/p}$ be the ratio of the odd multiplication division functions on $E$. Its finite nonzero divisor consists of simple zeros precisely at primitive $m$-division points, and its only pole is $O$. With $\mathscr S$ the fixed poles of $H$, (1) becomes
$
 I_{s,p}\equiv-(-p)^{-n}
     \sum_{T\in\mathscr S\,\cup\,E[h_m]}
           \operatorname{res}_T(F_{s,A,p}\,d\log D_m)\pmod {p^A}.          \tag{2}
$
This is the ordinary residue theorem for a meromorphic algebraic 1-form on the proper curve. The supports $\mathscr S$, $E[h_m]\setminus\{O\}$, and the primitive $m$-division points are disjoint by coprimality. At a fixed $T\in\mathscr S$ the residue uses only the regular value of $Y_m$, the residue of $H\,dz$, and the logarithmic derivative of $D_m$. At an $h_m$-division point other than $O$ the pole order of $F_{s,A,p}$ is at most $sNJ_0$; use the Laurent expansion through the residue coefficient. At $O$, include the actual logarithmic pole of $D_m$. In this algebraic calculation zeroes of $U_m$ create no additional poles, and no replacement of a rigid annulus by individual Coleman indices is assumed. Grouping the algebraic residues over Galois orbits is equivalent to taking their finite field traces. The sums of moving terms, though now explicitly included, need not vanish.

At $T\in E[h_m]$ write $T=[pM]B$, a permutation of this finite group because $(pM,h_m)=1$. Then $[m]T=-[p]B,\ [m/p]T=-B$. For instance the exact derivative formula
$
  \partial\log D_m(Z)
  =mE_1^*(mZ)-(m/p)E_1^*((m/p)Z)
                       -(m^2-(m/p)^2)E_1^*(Z)
$
shows that the two high-level translated inputs of this derivative at a nonzero moving point become $-[p]B,-B$. Its jets follow by differentiating this identity in a local analytic parameter; the almost-holomorphic terms cancel in the displayed combination. On the good special fiber the same moving group has the description
$
            E[h_m]=\operatorname{Fix}
                 \big((-1)^{n+1}[M]\operatorname{Fr}_{p^2}^{\,n}\big),
$
since $\operatorname{Fr}_{p^2}=[-p]$. This is a genuine moving correspondence, not an assertion that the high-order residual test is the trace of a fixed sheaf.

If vertical denominators in $Y_m$ are inconvenient, the following optional interpolation is exact on the primitive input set. Let
$
 \mathcal P_p(X)=\prod_{0\ne T\in E[p]}(X-t(T))=X^N+pK_p(X).
$
The primitive $t(T)$ have valuation $1/N$ and are distinct (their possible deck partners $T_0-T$ are not $p$-torsion). Galois invariance over $\mathbf Q_p$ and this valuation make $\mathcal P_p$ Eisenstein; thus $K_p\in\mathbf Z_p[X]$. For $T_1=t([m/p]P)$ at a primitive $P$ one has
$
        p^{-p}=\left(-K_p(T_1)/T_1^N\right)^p .
$
Using this rational expression in $Y_m$ removes the explicit $p^{-p}$ at integral loci where it is defined. Its pole support can now also meet $[m/p]^{-1}\{O,T_0\}$, the zero fibers of $t$. If this optional version is used in (2) its full added pole support must be included. At $T=[pM]B$ in the moving group, $T_1=t(-B)$. Formula (2) as originally written needs no such modification.

Even if the sum in (2) can be evaluated for any one prime and any prescribed $A$, the argument supplies no nonvanishing of that sum as $p$ varies. To complete the infinite-prime problem one still needs arithmetic information on this aggregate for the two specified rank-two projections.

