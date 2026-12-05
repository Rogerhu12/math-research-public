# R46 — One wild and one tame direction in the original quadratic Mazur–Tate element

Let $p=\pi\bar\pi$ be a sufficiently large ordinary prime for the original two curves over $\mathbf Q$, with the primary $\pi$ reducing to Frobenius on $E=E_1:y^2=x^3-x$. Fix $d=137$ or $219$. Let $q$ be a prime away from $2dp$ with $q=3\bmod4$ and $q=1\bmod p$. Set $f=d\bar\lambda$, $\lambda=(1+i)^3$, and $O=\mathbf Z[i]$. Write $g=g_d=(f_d+f_d\circ[i])/(2\bar\lambda\sqrt d)$ with the actual $f_d=D\log R_d$ of R41. Let
$$
 \ell(v)=\log_p\langle v\rangle/\log_p(1+p)\bmod p
 \quad(v\in(\mathbf Z/p^2)^\times),\qquad
 L(u)=\lambda_q(Nu),\quad
 \lambda_q:\mathbf F_q^\times\twoheadrightarrow\mathbf F_p.
$$
Take $C_u=[\Omega u/q]$ on the square lattice $\Omega O$ and let $Q$ generate the etale $E[\bar\pi^2]$. All sums in the following formula are reduced at the chosen place above $\pi$, in the unramified rings. For the once-per-$\pm$ Mazur–Tate normalization in R37, the coefficient of the product of the two augmentation variables in the $(\ell,\lambda_q)$-quotient of the **original** $\Theta_{d,p^2q}$ is
$$
 -\frac{\Omega_d}{4P_d^+q}(1-\epsilon/\bar\pi)
   \sum_{u\in\mathbf F_{q^2}^\times}\sum_{v\in(\mathbf Z/p^2)^\times}
             L(u)\ell(v)g(C_u+[v]Q),\qquad \epsilon=(p/d).              \tag{1}
$$
Changing either direction's generator rescales its coefficient correspondingly. The formula uses an arbitrary compatible $Q$; changing its generator adds a zeroth moment that vanishes. The factor is a $p$-unit. Thus any nonzero (1) yields finiteness of the original usual $p$-primary group by R88 and rank two. Existence of a suitable $q$ for infinitely many $p$ is open.

The usual-Selmer implication uses the registered private result [MTWV R88, §§1 and 7](https://github.com/Rogerhu12/math-research/blob/2c32c5730f6d661de92e66fa5ba3b98370cdf2d2/topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md), immutable blob `8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0`. Its formula (1.1) is $\Theta_{E,M}\in I(G_M)^{s_p}\otimes\mathbf Z_{(p)}$ for every $M\ge1$, where $s_p$ is the corank of the usual Selmer group over $\mathbf Q$. Section 7 explicitly keeps the full condition at the coefficient prime and the actual norm/transfer at every wild layer; there is no restriction $p\nmid M$. The CM residual irreducibility applies to both curves for odd $p$. A nonzero quadratic coefficient in the present quotient forces $s_p\le2$; the certified rational rank two then gives corank zero, hence finiteness, of the usual $p$-primary Tate–Shafarevich group. No change of local condition is involved.

The mother topic's R1081 (5eed1828) gives elementary horizontal additive Fourier formulas and explicitly distinguishes pointwise nonvanishing from the required normed logarithmic moments on its CM−7 curve. R1138 gives the fixed dual primitive on its Eisenstein CM curve. Gaussian finite Fourier and exact original Robert divisors appear in a091 R7 and R17. In this session R37 gives the original quadratic reading on a prime-to-$p$ full inert trace kernel, R41 gives the actual ordinary source and its lower moments, and R44 identifies all its first-level additive components. Here both $p$-axes must initially be present. Their first moments have opposite signs after the primitive $q$-log Fourier transform.

## The old finite transform including its sign

Identify $E[f]$ with $O/(f)$ by $T=\Omega/f$. With $r_A=\operatorname{Res}_A(g\omega)$, the true pole weights are $r_{aT}=c\,\theta(a)$ for a fixed nonzero $c$, where $\theta(a)=u(a)(Na/d)$ on units and is zero otherwise. Here $u(a)$ is the unique member of $\mu_4$ congruent to $a$ modulo $\bar\lambda$. In fact at dyadic-primary $a$ the unprojected $f_d$ has residue $2(Na/d)$ and residues of $g$ satisfy $r_{iP}=i r_P$. This is the complete projected divisor of R45. It gives $c=1/(\bar\lambda\sqrt d)$. The character is primitive at every prime, $\theta(\bar a)^{-1}=\theta(a)$, and $\theta(q)=-1$.

Fix a positive integer $N$ with $f\mid N$. Exclude $q\mid N$ (one may take $N=4d$). Write $J_A^{n}$ for the rational function of divisor $[n]^*([A]-[O])$, with simple-pole leading coefficient 1 at $O$ in the parameter agreeing to first order with $\omega$. It equals $-nK_A$ for the cover of degree $n^2$ in R44–45. Write $e_n(A,S)=J_A^n(Z+S)/J_A^n(Z)$ on $E[n]^2$. To fix the sign use the normalized sigma expression of R1138, for the square lattice:
$$
 J_A^n(Z)=n\exp(-\eta(-A)nZ)\,
               \frac{\sigma(nZ-A)}{\sigma(nZ)\sigma(-A)},\qquad
 \eta(z)=\pi_{\rm circ}\bar z/\Omega^2 .
$$
Here $\pi_{\rm circ}$ is the real circle constant. The translation formula gives
$e_n(A,S)=\exp(2\pi_{\rm circ}i\,\operatorname{Im}(\bar A nS)/\Omega^2)$.
For $A=-aT$, $S=\Omega/N$, this is $\exp(2\pi_{\rm circ}i\,\operatorname{Im}(a/f))$. Define the resulting primitive Gauss sum $\tau_f=\sum_a\theta(a)\exp(2\pi_{\rm circ}i\,\operatorname{Im}(a/f))$. Then
$$
                                \tau_f=-f .                             \tag{2}
$$
Indeed put $f_0=\bar\lambda=-2-2i$ and write $a=da_0+f_0a_d$ in the Chinese remainder parametrization. The two Gauss sums multiply with factor $u(d)(8/d)$. The dyadic sum over $1,-1,i,-i$ is $2+2i=-f_0$. The sum over $O/(d)$ with $a_d=x+iy$ is $\sum_{x,y}( (x^2+y^2)/d)\exp(2\pi_{\rm circ}i y/d)=d$. For each odd prime $s\mid d$ and $y\ne0$ the quadratic sum over $x$ is $-1$ (count $(z-x)(z+x)=y^2$); at $y=0$ it is $s-1$. Thus the local sum is $s$ for every nontrivial additive frequency of $y$, including the CRT rescalings. Both $137=1\bmod8$ and $219=3\bmod8$ give $u(d)(8/d)=1$.

For any such $N$ define $G_*^N[g](Z)=\sum_A r_A J_{-A}^N(Z)$. At $S=\beta\Omega/N$ its residue is $c\tau_f\theta(\beta)$ (zero off the units of $O/(f)$), by the elementary finite transform of the primitive $\theta$. This uses $e_N(-aT,\beta\Omega/N)=e_N(-\bar\beta aT,\Omega/N)$; a nonprimitive frequency vanishes by the conductor kernel. Therefore
$$
                       G_*^N[g]=-N\,g\circ[N/f].                      \tag{3}
$$
The difference after polar comparison is constant. The sum of all $E[N]$ translates of $G_*^N$ is zero since every nonzero $A$ supplies a nontrivial character. The corresponding sum for $g\circ[N/f]$ is zero as well: $[N/f]$ maps $E[N]$ onto $E[f]$, and the sum of translates of $f_d=D\log R_d$ over $E[f]$ is the logarithmic derivative of a constant, since its full divisor has total weight zero there. Apply the same argument to $f_d\circ[i]$. This kills the constant over characteristic zero.

## The actual $p^2q$ evaluation before taking derivatives

Write $\eta=\zeta_p^\ell$, $\chi=\zeta_p^{\lambda_q}$, and work first at characters $\eta^i\chi^j$ with $i,j\ne0\bmod p$; all have conductor exactly $p^2q$. For an even primitive Dirichlet character $\xi=\eta^i\chi^j$ put $n=p^2q$. The standard CM weight-one lattice formula in R26/R37 gives
$$
 L(E_d\otimes\xi,1)=\frac{\Omega_d}{4n}\xi(Nf)
               \sum_{t\in(O/n)^\times}\xi(Nt)g([\Omega t/n]).          \tag{4}
$$
Here is the old-mark and sign calculation. Group the Hecke series for the primary Gaussian generators $a$ by modulus $d\lambda n$; its summand at $1$ is $(Na/d)\xi(Na)/\bar a$. In the same continued Eisenstein–Kronecker normalization as R37 the factor is $\Omega/(fn)$ and the argument $\Omega\bar a/(fn)$. Put $c=-\bar a/n\bmod f$, $t=-\bar a/f\bmod n$. Then $c=1\bmod\bar\lambda$ since $n=-1\bmod4$. The argument is $-cT-\Omega t/n$ in $E$. The Jacobi weight is $(Nc/d)$ and $\xi(Na)=\xi(Nf)\xi(Nt)$. Oddness of $E_1^*$ gives one minus sign. The old sum $H(Z)=\sum_{c\ {\rm primary}}(Nc/d)E_1^*(Z+cT)$ has zero sum of weights and is rational. The norm weight on $t$ is invariant under $\mu_4$, so $H$ can be replaced by $\frac14\sum_{u\in\mu_4}H([u]Z)$. Its residues at $-cT$ are $(Nc/d)/4$, whereas those of $g$ there are $-(Nc/d)/(\bar\lambda\sqrt d)$. The other marks agree by the $[i]$-action. A constant difference has zero total against the nontrivial $\xi\circ N$. Thus this replacement contributes $-\bar\lambda\sqrt d\,g/4$, proving (4) with $\Omega_d=\Omega/\sqrt d$. Norm pullback is primitive at both places over $p$ and at $(q)$, by local surjectivity, so no conductor Euler factor was deleted here.

In the CRT parametrization $\Omega t/n=C_u+\Omega w/p^2$, $t\equiv p^2u\bmod q$ and $t\equiv q w\bmod p^2$. The two split components of $\Omega w/p^2$ are $[v]Q+[z]P$, where $v,z\in(\mathbf Z/p^2)^\times$, $P$ is a primitive connected point and the initial $Q$ its etale CRT partner. Choose the formal multiplicative parametrization $\iota$ with $\iota(\zeta_{p^2}^z-1)=[z]P$, and denote by $\mu_X$ the additive bounded measure with transform $g(X+\iota(T'))$. Integrality is on each regular residue disk; all old poles remain disjoint. Finite additive Fourier gives exactly
$$
 \sum_{z\in(\mathbf Z/p^2)^\times}\eta^i(z)g(X+[z]P)
   =\tau_{p^2}(\eta^i)\int_{\mathbf Z_p^\times}\bar\eta^i(x)d\mu_X(x).
$$
Together with $\Theta_{d,n}(\bar\xi)=\tau_n(\bar\xi)L(E_d\otimes\xi,1)/(2P_d^+)$, formula (4) and the coprime CRT Gauss formula this gives
$$
 \Theta_{d,n}(\bar\xi)
   =\frac{\Omega_d}{8P_d^+q}\,
       \eta^i(Nf\,q)\chi^j(Nf\,p^2)\tau_q(\bar\chi^j)\,\mathcal V_{i,j},
$$
$$
 \mathcal V_{i,j}=\sum_{u,v}\chi^j(Nu)
       \int_{\mathbf Z_p^\times}\eta^i(v/x)\,d\mu_{C_u+[v]Q}(x).       \tag{5}
$$
In particular the two wild Gauss factors give $\tau_{p^2}(\eta^i)\tau_{p^2}(\bar\eta^i)=p^2$, exactly canceling the wild denominator. Reduction of the remaining tame Gauss factor at $\zeta_p-1$ is $-1$. The period ratio $\Omega_d/P_d^+$ is a fixed nonzero rational, as in R37.

The last expression before its prefactor is an integral orbit sum in the two order-$p$ variables; the masses on balls modulo $p^2$ are in an unramified coefficient ring, as follows from the integral Amice transform. Its constant and linear components vanish modulo $p$: expand at $\zeta_p-1$ in all nonzero pairs $(i,j)$ and use R88, $\Theta_{d,n}\in I^2$. The constant is divisible by $p$ since the coefficients are unramified, so makes no contribution through degree two when $p\ge5$. The first-degree linear form must vanish in all these directions, hence its coefficients vanish. Comparing the quadratic forms in $i,j$ now proves that the mixed coefficient of $\Theta$ is $-\Omega_d/(8P_d^+q)$ times the mixed coefficient in (5). The two simultaneous inverse directions leave the degree-two mixed coefficient unchanged.

## Complete lower terms and the horizontal Fourier transform

Work now in the unramified residue field. Put
$$
 R_1(Z)=\sum_{u\ne0}L(u)g(Z+C_u),\quad
 R_0(Z)=\sum_{u\ne0}g(Z+C_u),\quad
 A_{ij}=\sum_{v\ {\rm unit}}\ell(v)^j R_i([v]Q),\quad i,j=0,1 ,
$$
where the superscript $j=0$ denotes weight 1. For $R_1$ the finite-field coefficients may first be lifted to any integral representatives. The reductions of all expressions are independent of these lifts.

For a Gaussian integer $b$ prime to $f$, the translate sum over $E[b]$ of $g$ is $b/\theta(b)$ times $g\circ[b]$. Compare simple residues by multiplication on $E[f]$; the difference is a constant. Its norm over $E[f]$ is zero by the same logarithmic-derivative argument as (3). In particular the scalar is $-q$ for $b=q$ and $\epsilon b$ for the primary $b=\pi,\bar\pi$. Thus $R_0(O)=0$. Moreover $R_1(O)=0$ in the residue field: apply (4) at $n=q$, without a wild factor, in the same $n=-1\bmod4$ CRT and use the original $\Theta_{d,q}\in I^2$, the $p$-unit tame Gauss factor and $\sum g(C_u)=0$.

The finite-measure reciprocity calculation of R1138, §Isogeny reciprocity, gives for a simple-pole function $J$ with residues $b_A$, supported on nonzero $n'$-torsion with $(n',p)=1$, and for $a\ne0\bmod p^2$,
$$
 \mu_J(a+p^2\mathbf Z_p)=
 -\frac1{n'\bar\pi^2}\sum_A b_A J_{-\pi^2 A}^{n'}
                    ([a/n']Q^*).                                      \tag{6}
$$
Here $Q^*$ is the nonzero dual generator determined by $\iota$ and generates $E[\bar\pi^2]$. This formula is characteristic zero: project the formal translates by their exact $p^2$-Weil character, compare the simple-pole residues at $A+\ker[\pi^2]$ and apply R1138 (1). A constant function has zero mass at nonzero residues. Only the displayed support, normalization of the Weil functions and the coprimality of $n',p$ enter that argument; the $b_A$ need not be individually rational or Frobenius-fixed.

For the original $g$ the residues satisfy $r_{\pi^2 A}=r_A$ because $\theta(\pi)^2=1$. Formula (3),(6) therefore show for a $p^2$-unit $a$ that $\mu_g(a+p^2\mathbf Z_p)=\bar\pi^{-2}g([a/f]Q^*)$. The zeroth and first logarithmic moments on the units vanish modulo $p$ for this original source by R41 and its source 053b R6; $[i]$-averaging does not change the trivial tame moments, and the scalar defining $g$ is a unit after fixed exclusions. It follows that $\sum_v g(vQ)=\sum_v\ell(v)g(vQ)=0$. Indeed any two generators differ multiplicatively by a unit, which only adds a zeroth moment in the second formula. Using $R_0=-q\,g\circ[q]-g$ gives $A_{00}=A_{01}=0$. The full etale $p^2$-unit sum in $A_{10}$ is the difference of traces over $E[\bar\pi^2]$ and $E[\bar\pi]$; relabeling $C_u$ shifts $L(u)$ by a constant, so $R_0(O)=R_1(O)=0$ gives $A_{10}=0$ as well.

Apply now the finite dual transform of (6) at $n'=Nq$ to $R_1$, whose poles are the distinct $A-C_u$ with residues $r_A L(u)$. In characteristic $p$ there is a constant $c_q$ such that, up to additive constants in the two functions,
$$
 \begin{split}
   G_*^{Nq}[R_1]&\equiv -N\theta(q)(R_1+c_q R_0)\circ[N/f],\\
   G_*^{Nq}[R_0]&\equiv  N\theta(q)R_0\circ[N/f].                    \tag{7}
 \end{split}
$$
For clarity, compute the residues at $S=\beta\Omega/(Nq)$. The sum over $A$ is the original old transform at $[q]S$, hence $\tau_f c\theta(\beta)$. The other sum is $\sum_{u\ne0}L(u)e_q(C_u,[N]S)$. For $\beta\not\equiv0\bmod q$ change $u$ by $\bar\beta u$; the unweighted additive sum is $-1$, so the weighted one is $L(\beta)$ plus a constant independent of $\beta$. At $\beta=0\bmod q$ both weighted and unweighted sums vanish in the residue field, the latter since $q^2=1\bmod p$. This is the horizontal Fourier calculation in R1081. At a pole of the function on the right, $[N/f]S=aT-C_u$ means $\beta=qa-fu\bmod fq$, so $\theta(a)=\theta(\beta)/\theta(q)$ and $L(u)=L(\beta)-L(f)$. These expressions, (2), and the differential scalar $N/f$ give (7), including both signs. Simple poles determine the functions up to a constant.

In (6), replacing all old $A-C_u$ by $\pi^2(A-C_u)$ permutes the unchanged $r_A$ and shifts $L(u)$ by $L(p^2)$, adding only an $R_0$ contribution in (7). Define $I_i=\int_{\mathbf Z_p^\times}\ell(x)d\mu_{R_i}(x)$. On inserting (7) into (6) and summing $\ell(a)$, the unspecified constants disappear since $\sum_{a\ {\rm unit}}\ell(a)=0\bmod p$. All $R_0$ terms disappear by $A_{00}=A_{01}=0$; changing the generator $[1/(fq)]Q^*$ back to $Q$ contributes only $A_{10}=0$. The final complete $A_{11}$ also descends to $\mathbf F_p$. The arithmetic Frobenius is $[\pi]$ on the reduced $E$; it multiplies $u$ by $\pi\bmod q$ and $v$ by a unit $b$ in the etale coordinate. Reindexing gives
\[
 A_{11}^{\,p}=A_{11}-\lambda_q(p)A_{01}-\ell(b)A_{10}
                         +\lambda_q(p)\ell(b)A_{00}=A_{11}.
\]
The rationality of $g$ and the three already proved lower vanishings justify each equality.

Thus
$
               I_0=0,\qquad I_1=\frac{\theta(q)}{q\bar\pi^2}A_{11}
                                =-\frac1{q\bar\pi^2}A_{11}.             \tag{8}
$$
The unweighted primitive formal integrals for both $R_i$ also vanish: the average over $\mu_p$ subtracts the $p\mathbf Z_p$ part, and the $[\pi]$-norm of $g$ reduces it to $R_0(O),R_1(O)$ after relabeling. The division by $p$ is taken in characteristic zero where the trace is $\epsilon\pi$ times the target.

## Adding the two axes

The mixed term of (5) is the $L(u)$-weighted sum of $\ell(v)-\ell(x)$. Its first part is $(1-\epsilon/\bar\pi)A_{11}$. Indeed the inner unweighted primitive-formal mass is $g(Z)-(\epsilon/\bar\pi)g([\pi] Z)$ by the same formal trace. In the second term relabeling $u,v$ shifts $L(u),\ell(v)$ by constants and nothing more (the action of $[\pi]$ on $Q$ is its unit image at the conjugate $\bar\pi$-place, viewed in $(\mathbf Z/p^2)^\times$; no logarithm of the nonunit $\pi$ at the research place is taken), whose contributions all vanish by $A_{00}=A_{10}=A_{01}=0$.

For the part with $\ell(x)$ first sum over $v$ by etale norms. As a function of the translating formal variable $Z$ the result before taking its first moment is
$$
 \bar\pi^2(R_1-L(p^2)R_0)([\bar\pi^2]Z)
       -\epsilon\bar\pi(R_1-L(p)R_0)([\bar\pi]Z).
$$
Composition by either indicated local unit multiplies the additive measure's argument by that unit; its log weight shifts by a constant. The primitive mass of $R_i$ and $I_0$ vanish, giving $(\bar\pi^2-\epsilon\bar\pi)I_1$. By (8), subtracting this from the first part gives
$$
         (1-\epsilon/\bar\pi)(1+1/q)\,A_{11}
                 =2(1-\epsilon/\bar\pi)A_{11}\pmod p .
$$
This proves (1). Its Euler factor is a unit for all sufficiently large split $p$: $\bar\pi\bmod\pi=a_p(E_1)\bmod p$ is nonzero, even, of absolute value at most $2\sqrt p$, and cannot equal $\pm1\bmod p$. The entries are evaluations of the two actual original curves with their complete coprime labels. There is still no lower bound on this sum over the entire tame orbit for any infinite set of study primes.