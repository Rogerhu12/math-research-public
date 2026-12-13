# A single low-weight old companion gives both hypergeometric coefficient truncations of the rational adjacent critical ratio at the moving prime

For the original $E:y^2=x^3+225$, $f=90$, let $B=fE_1^*G+R$ be the [pure opposite companion](2026-12-13-the-opposite-fourier-companion-has-one-pure-principal-part-and-every-lower-critical-weight-cancels-from-the-genuine-four-digit-formula.md), with $R$ a fixed old elliptic rational function. At $O$ take $B_{\rm hol}(z)=f\zeta(z)G(z)+R(z)$, setting the antiholomorphic variable to zero in the completed zeta. For every $r\ge5$, $r\equiv5\bmod6$, the old opposite coefficient satisfies
$$
                     b_r=f^{-r}\partial_z^r B_{\rm hol}(0).            \tag{1}
$$
In particular, for every $m\ge1$ the [positive rational approximation](2026-12-13-the-adjacent-critical-ratio-is-a-positive-rational-approximation-to-the-inverse-circular-period-and-reads-the-primitive-numerator-when-its-opposite-test-is-a-unit.md) has the fixed Taylor formula
$$
                  Q_{6m+1}=\frac{[z^{6m}]G(z)}
                                      {f[z^{6m-1}]B_{\rm hol}(z)}.     \tag{2}
$$
All varying factorials and all varying powers of the old conductor cancel. The functions in (2) are independent of $m$.

## An absolutely convergent partial fraction with one conjugate numerator

The only local principal parts of $B$ are $-f g_P\bar z/(A_\Lambda z)$ at the old poles $P$, with $g_P$ the residues of $G\,dz$. On differentiating $r$ times away from the poles, the corresponding parts are $(-1)^{r+1}r!f g_P\bar z/(A_\Lambda z^{r+1})$. All remaining terms are regular. For $r>2$ the lattice sums with local term $\bar z/z^{r+1}$ are absolutely convergent at infinity. Subtracting their indicated translates gives a smooth polyanalytic function on the compact torus, hence a constant by Fourier expansion. This constant is zero: the trace of $B$ under all old translations is smooth because the old residues sum to zero, thus constant and, by oddness, zero. The differentiated old trace and the old trace of the lattice sum both vanish. At the origin the antiholomorphic variable is zero, and $f g_{-T_d}=t(d)$. Therefore
$$
 \partial_z^r B_{\rm hol}(0)
     =(-1)^{r+1}\frac{r!}{A_\Lambda}
          \sum_d t(d)\sum_{\gamma\in\Lambda}
                     \frac{\overline{T_d+\gamma}}{(T_d+\gamma)^{r+1}}.
$$
Writing $T_d=\Omega d/f$ and combining the old classes gives exactly $f^r b_r$, since $r$ is odd and the [original old Gauss transform](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md) is $-f t(d)$. This proves (1). Substitution into the rational ratio cancels $(6m)!/((6m)(6m-1)!)$, proving (2).

## Two fixed hypergeometric primitives

Take $w=x^{-1/2}$ with $y=-w^{-3}\sqrt{1+225w^6}$ near $O$, put $v=w^6$, and use the fixed series
$$
 \begin{aligned}
 g(v)&=(1+225v)^{-1/2},\\
 F(v)&=\sum_{k\ge0}\frac{[v^k]g}{6k+1}v^k
       ={}_2F_1(1/6,1/2;7/6;-225v),\\
 L(v)&=\sum_{k\ge0}\frac{[v^k]g}{1-6k}v^k
       ={}_2F_1(-1/6,1/2;5/6;-225v).
 \end{aligned}
$$
The identities $dz=g(v)\,dw$ and $d\zeta=-x\,dz$ show $z=wF(v)$ and $\zeta(z)=w^{-1}L(v)$, with the latter constant fixed by oddness. Write $G=P(v)\in K(v)$ and $R=w^{-1}U(v)$. Here $U$ is a rational function of $v$ times $g(v)^{-1}$: indeed $R$ has unit weight $-1$ and division by $y/x$ gives a unit-invariant rational function. Both $P$ and $U$ vanish at zero by the actual old orders. The two Taylor coefficients in (2) are consequently
$$
 \begin{aligned}
 N_m&=[v^m]P(v)g(v)F(v)^{-(6m+1)},\\
 V_m&=[v^m]\big(fL(v)P(v)+U(v)\big)g(v)F(v)\,F(v)^{-(6m+1)} .
 \end{aligned}                                                        \tag{3}
$$
This follows by changing variable in the two coefficient residues; the exponent in the second original residue is $6m$, which accounts for the extra factor $F$. Thus $Q_{6m+1}=N_m/(f V_m)$ exactly.

For any fixed precision $h\ge1$, put $\mathcal D=1+6v\,d/dv$ and for either input $A=Pg$ or $A=(fLP+U)gF$ form the fixed series
$$
           \mathcal T_h(A)=\sum_{j=0}^{h-1}
                         \frac{(-1)^j}{j!}\mathcal D^j
                                      \big(A(\log F)^j\big).            \tag{4}
$$
For all sufficiently large split primes $p=6m+1$ the two coefficients $[v^m]\mathcal T_h(A)$ give respectively $N_m,V_m$ modulo $p^h$ at both primes of $K$. In fact the old algebraic inputs have integral coefficients outside a fixed finite set and $6k-1<p$ for $k\le m$. For $F$ the lone potential $p$ denominator through this degree occurs at $k=m$, which is never used because $A(0)=0$, including when it contains the extra factor $F$. All formal logarithm and exponential denominators required to degree $m-1<p$ are units. Expanding $F^{-p}$ to the stated precision gives (4), since $\mathcal D$ acts by $p$ on the requested coefficient.

In particular, already $[v^m](fLP+U)gF\bmod p$ tests the genuine étale condition $v_{\lambda^c}D_\omega(T)=0$: by (1), $b_{p-2}=f^{2-p}(p-2)!V_m$, and its prefactor is a $p$-unit. If this condition holds, division of the two truncations in (4) gives the rational $Q_p$ modulo $p^h$ at the selected place. Valuation below four then suffices for finiteness of the original usual primary by the adjacent critical ratio theorem. The two fixed series describe exactly which simultaneous coefficients are needed; the infinitely many prime indices with the required valuations remain unproved.
