# A polynomial coprime central witness and the fifth-target bound with no base-rank hypothesis

**Proved.** In the notation of [the varying-support theorem](R2119-a-polynomial-lower-bound-for-the-varying-cubic-support-at-a-rank-one-fifth-eisenstein-target.md), put $x$ equal to the positive cube-free integer of the actual class $[zb]$, $S=\operatorname{rad}(6x)$, $B:Y^2=X_0^3+x^2$, $C=B^{(p^*)}$. Let the rotation field be $M=\mathbf Q(\sqrt{-3})$, $H=h(J)$ and $X=\log^+|J|$. There are **absolute** $A,\delta,c>0$, independent of both binary Selmer dimensions, the rank of $B$, its central value, and the number of primes of $x$, such that:

* If $C$ has analytic rank one and $p>S^A$, then
$$
 \operatorname{Reg} C\ll_\epsilon S^A p^{7/8+\epsilon},
 \qquad X\ll_\epsilon S^A p^{15/8+\epsilon}\log(2p(1+H)).
$$
* At integral $J$, analytic rank one on this target forces $S\ge c p^\delta$. Equivalently below this window $L(C,1)=L'(C,1)=0$, so a negative sign there forces order at least three.

The same assertions hold separately for each available $z=J,U,V$. No claim is made that a nonzero point alone gives analytic rank one. The improvement removes the bounded binary Selmer or nonzero central value assumption on the moving base curve. It includes bad dyadic reduction.

## 1. The witness we need

Write $N=N(B)$, $w=W(B)$. We prove that there is a fundamental discriminant $a$, with
$$
   a\equiv1\pmod {24},\qquad (a,6x)=1,\qquad
   \operatorname{sgn}(a)=w,\qquad |a|\le S^{O(1)},\qquad L(B^{(a)},1)\ne0.       \tag{1}
$$
We give the uniformity argument because qualitative quadratic-twist nonvanishing would not suffice here. Use unitary coefficients $\lambda(j)=a_j(B)/\sqrt j$, bounded by the divisor function. At primes $q\ge5$ dividing $x$ reduction is additive of conductor exponent two. At 2 the exponent is zero or two by the cubic twist of a good curve; at 3 it is positive and bounded (the binary discriminant field already ramifies there, and there are finitely many cubic classes). Thus $N\ll S^2$ and its square class is $1$ or $3$. At every bad prime the Euler factor is one. At a good 2 the trace is zero.

Use a fixed nonnegative smooth function $W$ supported inside $(1,2)$ with positive integral $I$. Average over $d>0$ square-free, $d\equiv w\bmod24$, $(d,S)=1$, with weight $W(d/Y)$. The fundamental discriminant $a=wd$ has twist sign $w\chi_a(-N)=+1$ and conductor $Nd^2$. Integrating the weight-two modular form on the imaginary axis, splitting at the reciprocal square root of the conductor and using the functional equation, gives
$$
 \tfrac12L(B^{(wd)},1)=
       \sum_{j\ge1}\frac{\lambda(j)}{\sqrt j}
          \left(\frac{wd}{j}\right)\exp\big(-2\pi j/(d\sqrt N)\big).             \tag{2}
$$
Use the right hand side as a definition for nonsquare-free $d$ in the same progression. We will show that the weighted sum of (2) over the stated square-free $d$ is
$$
                      Y\mathcal C_B+O(S^{C_0}Y^{1-\gamma}),
                 \qquad \mathcal C_B\gg S^{-C_0},                             \tag{3}
$$
for absolute $C_0,\gamma>0$. Constants written as fixed powers below may increase finitely many times. This gives (1) by taking $Y$ a sufficiently large fixed power of $S$.

## 2. Removing large square divisors

Insert $\sum_{b^2\mid d}\mu(b)$ and truncate at $b\le Z$, $1\le Z\le\sqrt Y$. The cost is
$$
                         \ll_\epsilon S^{O(1)}Y^{1+\epsilon}/Z.                \tag{4}
$$
Indeed write $d=b^2 c^2 t$ with $t$ square-free. In (2) use Mellin inversion of the exponential and shift the integration line to $\Re s=\epsilon'>0$. The Dirichlet series is the primitive twist by $wt$ at unitary argument $1/2+s$ with Euler factors at primes of $bc$ removed. The inverse local factors on this line have product $\ll_{\epsilon'}(bc)^{\epsilon'}$, and the other factors are $\Gamma(s)(d\sqrt N/(2\pi))^s$. There are no poles in the shift and the gamma function decays exponentially. For $U\ge1$ the bound used here is
$$
 \sum_{\substack{t\le U\ {\rm square\!-\!free}\\t\equiv w\ (24),\ (t,S)=1}}
 |L_{\rm un}(B^{(wt)},1/2+\epsilon'+iv)|
 \ll_{\epsilon'} (S(2+|v|))^{O(1)} U^{1+O(\epsilon')}.                         \tag{5}
$$
For clarity, this follows from [Heath-Brown, *A mean value estimate for real character sums*, Theorem 1](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/72/3/108575/a-mean-value-estimate-for-real-character-sums). We recall the details to account for nonsquare-free indices and weights. Dyadically restrict $t\asymp T$. The two sums of the standard approximate functional equation have length at most
$L=(S(2+|v|))^{C}T^{1+\epsilon'}$
up to negligible tails, by Deligne and arbitrary rapid decay. Their coefficients, after extracting the varying character and smooth weight, are bounded by $d(j)j^{-1/2+\epsilon'}$ where $d(j)$ denotes the divisor function. The dual prefactor is bounded up to polynomial factors in $S,2+|v|$. One can take the usual even cutoff $e^{s^2}$ in the contour formula. For $0<\epsilon'<1/10$ move each weight integral to $\Re s=\epsilon'$ (there are no gamma poles in this strip); the $t$ dependence there separates as $t^s$, costing $O(T^{\epsilon'})$, and the absolute integrals of the remaining gamma ratios cost at most $(S(2+|v|))^{O(1)}$. Here and in the tail estimate one uses Stirling's bound with the Gaussian cutoff.

In each remaining polynomial write $j=2^i h^2 m$ with $h,m$ odd and $m$ square-free. For fixed $i,h$ restrict to $(t,h)=1$ (the other terms vanish), and remove the fixed symbols and harmless dyadic character. The coefficients in $m$ have squared norm $\ll_{\epsilon'} L^{O(\epsilon')}2^{-i}h^{-2}$. The quadratic large sieve bounds the squared norm over $t$ by this times $(T+L)(TL)^{\epsilon'}$, since $m,t$ are odd and square-free and reciprocity or a fixed sign handles the order of the symbol. Summing the square roots over $i,h$ costs at most a logarithm apart from the displayed powers. Cauchy–Schwarz over $t$ proves (5). The same bound for $1/2+\epsilon'+iv$ follows with the actual imprimitive factors in (2) by the preceding absolute estimate. Sum with $U=2Y/(bc)^2$ and use $\sum_{b>Z,c\ge1}(bc)^{-2}\ll1/Z$, taking $\epsilon'$ sufficiently small. This proves (4).

## 3. Poisson and the nonzero frequencies

Put $S'=S/6$. For $b\le Z$ coprime to $S$ remove coprimality of $d/b^2$ with $S'$ by Möbius summation over $r\mid S'$. Write $d=b^2 r h$, $h\equiv h_0=w r^{-1}\pmod {24}$, and $D=Y/(b^2r)$. Write $j=2^i m$; $m$ is prime to $S b$, by the vanishing coefficients and the symbol. The character at 2 is one. Set
$$
 F_y(u)=W(u)e^{-2\pi y/u},\qquad y=2^i m/(Y\sqrt N).
$$
Poisson summation in $h$ modulo $24m$ gives
$$
 \sum_{h\equiv h_0(24)}\Big(\frac{h}{m}\Big)F_y(h/D)=
 \frac{D}{24m}\sum_{\ell\in\mathbf Z}
 e\Big(\frac{\ell h_0\bar m}{24}\Big)
 \Big(\frac{24}{m}\Big)\tau_\ell(m)\,
 \widehat F_y\Big(\frac{\ell D}{24m}\Big),                                    \tag{6}
$$
where $e(t)=e^{2\pi it}$, $\bar m=m^{-1}\bmod24$, the transform uses $e(-ut)$, and $\tau_\ell(m)=\sum_{v\bmod m}(v/m)e(\ell v/m)$. This is the Chinese remainder formula; the outside factor from the original symbol is $(wr/m)$. Define $\epsilon_m=1,i_{\mathbf C}$ for $m=1,3\bmod4$ respectively, $i_{\mathbf C}^2=-1$, and set $g_\ell(m)=\tau_\ell(m)/(\epsilon_m\sqrt m)$. Quadratic reciprocity makes $g_\ell$ multiplicative on odd integers. For a prime $q\nmid 2\ell$, $g_\ell(q)=(\ell/q)$, $g_\ell(q^v)=0$ for $v>1$. Indeed the higher-power symbol is induced modulo $q$ or trivial on units. In general $g_\ell(q^v)=0$ for $v>1+v_q(\ell)$ when $\ell\ne0$, and $|g_\ell(q^v)|\le q^{v/2}$ by the trivial bound.

For $\ell\ne0$, expand the phase depending on $m\bmod24$ and $\epsilon_m$ in the fixed Dirichlet characters $\rho$ modulo 24. The Dirichlet series for the resulting coefficients before the $1/m$ weight is
$$
 \mathcal D(s)=\sum_{(m,Sb)=1}
 \frac{\lambda(m)\rho(m)(24wr/m)g_\ell(m)}{m^s}.
$$
For $\Re s\ge3/4$ it continues holomorphically with bound
$$
                   (2Sb|\ell|(1+|\Im s|))^{O(1)} .
$$
Indeed away from $2\ell Sb$ its Euler factors agree to first degree with the unitary twist of $B$ by $\rho(\cdot)(24wr\ell/\cdot)$, of Dirichlet conductor $O(S|\ell|)$. Dividing by the primitive twisted $L$-function amounts locally to multiplication by its inverse Euler polynomials. The remaining product converges absolutely away from these exceptional primes by an $O(q^{-3/2})$ error. At the exceptional primes the preceding finite-sum bounds and the inverse Euler polynomials give the asserted polynomial loss. The twist is cuspidal with conductor at most $N$ times the square of the twisting conductor and has the needed polynomial bound by the functional equation and convexity.

Use a smooth dyadic partition $m\asymp T$, $T\ge1/2$. With the factor $1/m$ resulting from (2) and (6), Mellin inversion and the line $3/4$ therefore give the estimate
$$
 \ll_L (2Sb|\ell|)^C T^{-1/4}
       (1+2^i T/(Y\sqrt N))^{-L}
       (1+|\ell|Y/(24 b^2 rT))^{-L}                                         \tag{7}
$$
for this $m$ sum, before multiplication by $D\lambda(2^i)/(24\cdot 2^{i/2})$. Here $C$ is absolute independent of $L$: logarithmic differentiation of the weight in $m$ preserves arbitrary joint decay in its two arguments, by integration by parts in the Fourier transform and exponential decay on the fixed $u$ support. The Mellin transform thus has arbitrary vertical decay as well. The inequality comes from $T^{3/4}/T$.

Summing gives a total nonzero-frequency contribution
$$
                        \ll (SZ)^{C_1}Y^{3/4}                                 \tag{8}
$$
for some absolute $C_1$. Explicitly, with $t=T/Y$, the sum over $\ell\ne0$ of $|\ell|^C$ times the last factor in (7) is $\ll (24 b^2 r t)^{C+2}$ if $L>C+2$.
This pays for $t^{-1/4}$ at zero; increasing $L$ gives convergence at infinity from the other factor, with polynomial cost in $\sqrt N$. The $i$ sum converges by $(i+1)2^{-i/2}$. The finite $b,r$ sums cost only fixed powers, proving (8).

## 4. The diagonal and its lower bound

In (6) the zero frequency occurs precisely for $m=l^2$, where the complete sum is $\varphi(l^2)$. Extend the $b$ sum in this diagonal to infinity. The cost here is $\ll_\epsilon S^{O(1)}Y^{1+\epsilon}/Z$ directly by the $b^{-2}$ weight, Deligne and the exponential cutoff. Summing the Möbius factors gives
$$
 \frac{Y}{24}
 \prod_{q\mid S'}(1-q^{-1})\prod_{q\nmid S}(1-q^{-2})
 \sum_{i\ge0,\ (l,S)=1}
 \frac{\lambda(2^i)}{2^{i/2}}\frac{\lambda(l^2)}{l}
 \prod_{q\mid l}\frac{q}{q+1}
 \int W(u)\exp\!\left(\frac{-2\pi\,2^i l^2}{Y\sqrt N u}\right)du.              \tag{9}
$$
Indeed the eliminated $b$ primes dividing $l$ give $(1-q^{-2})^{-1}$ against $\varphi(l^2)/l^2$. All other fixed odd symbols equal one on these squares.

For $\Re v>1$ set
$$
 D_0(v)=\sum_{(l,S)=1}\lambda(l^2)l^{-v}\prod_{q\mid l}\frac{q}{q+1}.
$$
Without the weight this is $L^{(S)}(v,\operatorname{Sym}^2 B)/\zeta^{(S)}(2v)$ in unitary normalization by the good-prime recurrence. The unweighted local series is
$$
 U_q(v)=\frac{1+q^{-v}}{(1-\alpha_q^2 q^{-v})(1-\bar\alpha_q^2 q^{-v})},
$$
where the good Satake roots have modulus one.
The ratio of weighted to unweighted factors is $1+(U_q(v)^{-1}-1)/(q+1)$; for $\Re v\ge3/4$ its difference from one is $\ll q^{-7/4}$. At $v=1$ every factor is positive and at least $q/(q+1)$, so the entire product there is bounded below by an absolute constant using absolute convergence for the tail.

For clarity the remaining analytic facts about this symmetric square need only degree-one Hecke functions. Write $\psi$ for the unitary CM character of $B/M$. The symmetric square is the sum of $\chi_{-3}$ and the induction of $\psi^2$; this follows by taking the symmetric square of the dihedral parameter with trivial determinant. The conductor of $\psi^2$ has norm $\ll S^2$ and the infinity type is fixed and nonzero. In particular the functions are entire and polynomially bounded on $\Re v\ge3/4$ in $S(2+|\Im v|)$ by the Hecke functional equation and convexity. The removed Euler factors have polynomial cost in $S$ and their correction at one has reciprocal of polynomial size as well. We give the needed weak lower bound without any exceptional-zero assertion. For $1<\sigma<2$ the Euler logarithms and $3+4\cos t+\cos(2t)\ge0$ give
$$
        \zeta_M(\sigma)^3 |L_M(\sigma,\psi^2)|^4
                       |L_M(\sigma,\psi^4)|\ge1,
$$
taking the last function imprimitive at the primes omitted from $\psi^2$. At omitted primes the zeta term only helps. Both Hecke characters have nontrivial infinity type, so the last function and the derivative of the middle one on $[1,2]$ are $\ll S^C$ for some fixed $C$, by the same bounds and Cauchy's estimate. Thus
$|L_M(1+t,\psi^2)|\gg t^{3/4}S^{-C/4}$.
Take $t=S^{-C'}$ for $C'$ sufficiently large that the derivative error is less than half this lower bound (increase $C'$ for the fixed constants since $S\ge6$). The real value at one is positive: the Euler factors for conjugate primes pair, and the factors at fixed primes are real positive for $\sigma>1$. This proves $D_0(1)\gg S^{-O(1)}$.

Mellin invert the exponential in (9) and move to $\Re s=-1/8$: $D_0(1+2s)$ has just been controlled, and the dyadic series converges absolutely on that line. The only residue is at zero. The result is $Y\mathcal C_B+O(S^{O(1)}Y^{7/8})$ where
$$
 \mathcal C_B=\frac I{24}
 \prod_{q\mid S'}(1-q^{-1})\prod_{q\nmid S}(1-q^{-2})
 L_2(B,1)\,D_0(1).
$$
Here $L_2(B,1)$ is the classical local factor, $1$ or $2/3$. Hence $\mathcal C_B\gg S^{-O(1)}$. Choose $Z=Y^\theta$ with $0<\theta<1/(16(1+C_1))$, then $\epsilon<\theta/2$ in (4) and the diagonal truncation. Equations (4), (8), (9) prove (3) and (1).

## 5. Application to the original point

Use (1) in place of the auxiliary binary descent of §1 of the [varying-support theorem](R2119-a-polynomial-lower-bound-for-the-varying-cubic-support-at-a-rank-one-fifth-eisenstein-target.md). Its §§2–4 only need the polynomial bound on $|a|$, coprimality and nonvanishing. Explicitly, for $p>S^A$ we have $p\nmid a$; choose $d'=p^*$ or $-3p^*$ with $ad'<0$. The genus character of this coprime factorization is unramified and its two factors are $B^{(a)}$ and a curve isogenous to $C$. The integral test map and genus trace there give
$$
 \operatorname{Reg} C\ll S^{O(1)}\sqrt{|a|p}\,|L(B^{(a)},1)L'(C,1)|
               \ll_\epsilon S^{O(1)}p^{7/8+\epsilon}.
$$
The fixed class $x=1$ also follows directly from [the fixed-source theorem](R2119-fixed-heegner-curves-and-two-fixed-selmer-structures-for-every-original-eisenstein-cube-class.md).
Apply the original rational regulator theorem in rank one. At an integral point $\operatorname{Reg} C\gg p/\log(2p)$, giving the claimed radical bound on taking, for example, $\epsilon=1/32$ and reducing $\delta$ to include $p\le S^A$. The original nonzero point rules out analytic rank zero by the analytic rank-zero theorem. This proves both assertions.
