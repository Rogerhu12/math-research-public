# Ramified binary directions on the canonical order-three annulus

Use the annulus, marked family, toric lift and local coefficient basis of [the inert direction test](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md), §1 and the start of §2, now at the **ramified** parameters
$$
      s=4\tau^3,\qquad \tau^3\in\mathbf Q_2,\qquad
      \ell=v_2(\tau^3)>0,\qquad 3\nmid\ell .
$$
The marking is the nonsplit marking selected by the special order-three subgroup attached to the specified three-line. As before $p=-1\bmod3$. These hypotheses hold in particular at actual points with $v_2J>12$, $3\nmid v_2J$, and $v_2J-11$ prime to three. Indeed the inertia argument of the inert direction test gives the three-line and the marking, and $J=s(s-24)^3/(s-27)$ gives $v_2 s=v_2J-9$ in this case. The shell $\ell=1$ below requires the indicated marking separately.

Let $\varpi^3=2$, put $F_2=\mathbf Q_2(\varpi)$ and write $\tau=\varpi^e a$, with $e=1,2$ and $a=2^k b$, $k\ge0$, $b\in\mathbf Z_2^\times$. This is possible since cubing permutes the dyadic units. Use the branch in $F_2$ and the basis $(\varpi,\varpi^2)$ of its trace-zero plane. Denote the projective slope of the toric logarithm in this basis by $\rho$, with second coordinate divided by first. These are coordinates after extension to $K'=K_{f,\lambda_2}$, with valuation $v(2)=1$, integers $R$ and residue field $\kappa$.

**Claim.** Suppose the Laurent slope $m$ is a unit in $R$. For any one fixed comparison direction there are at most **four** parameters in this union of shells, and at most two unless its slope is $2\bmod8R$. More precisely,
$$
\begin{array}{c|c|c}
  \ell&\text{necessary condition}&\text{maximum on this shell}\\ \hline
  1&\rho\equiv2\bmod8R&2\\
  2&\rho\equiv0\bmod2R&1\\
  3k+1,\ k\ge1&v(\rho)=k-1&1\\
  3k+2,\ k\ge1&v(\rho)=-k&1
\end{array}
$$
Only one of the last two rows, with only one $k$, can occur for a prescribed direction. The logarithm is nonzero on every shell. In particular if its required comparison slope has valuation one then only $\ell=1,2,7$ are left.

## 1. A trace-zero expansion

Writing $u=2(1+T)$ gives $T^3=\tau^3(1+T)$. There is a unique integral series
$$
                     T=\tau(1+T)^{1/3}
$$
with zero constant term, convergent at every positive depth. Its three evaluations with the three choices of $\tau$ give distinct binary roots; the valuation of $T$ is $\ell/3$. Thus the distinguished binary point generates exactly the stated cubic field at nonspecial $J$ (the labels and corresponding $u$ are distinct). The argument also uses the marked analytic branches at special values.

For each integral torus coordinate divide $U(2(1+T))$ by $U(2)$ and take the series logarithm. From the Laurent bounds,
$$
        \log \frac{U(2(1+T))}{U(2)}
             =m\log(1+T)+L(T),\qquad L(T)\in 2T\mathbf Z_2[[T]].
$$
In this formula $m$ first means the integer slope in the individual coordinate. Indeed the second factor before taking logs belongs to $1+2T\mathbf Z_2[[T]]$, and modulo four is $1+2a_1T$. In particular
$$
           L(T)=2a_1(T-T^2)\pmod4,\qquad
           [\tau^2]L(T(\tau))=0\pmod4
$$
since $T=\tau+\tau^2/3+\cdots$. All these estimates may now be projected linearly to $R$.

Removing the trace part amounts to deleting the powers divisible by three. This gives the same direction as the normalized logarithm of $B(P)$: the trace-zero unit is formed by cubing and dividing by the product over the three embeddings, just as for the unramified field. This construction uses the embeddings in a normal closure and the constant period lattice, so it does not require the cubic to be Galois. Up to an overall nonzero scalar the logarithm is
$$
                     \tau f(\tau^3)+\tau^2 g(\tau^3).
$$
The coefficient of degree $n$ before removing the trace is
$$
           \frac{m}{n}\binom{n/3-1}{n-1}+l_n,\qquad
                       l_n\in2R,\quad l_2\in4R,                 \tag{1}
$$
by Lagrange inversion. Its valuation is at least $-v_2(n)$.

## 2. The separate shells

All reductions of power series here are coefficientwise in $b$, which ranges over odd rational integers in the dyadic sense. For $\ell\ge4$, (1) gives
$$
           f(2^\ell b^3)\equiv m,\qquad
           2g(2^\ell b^3)\equiv m\pmod{2R}.
$$
Indeed the first two coefficients from the logarithm are $m,-m/6$ up to the indicated errors, and for $j\ge1$ the terms have the extra depth $\ell j$ against at most $v_2(3j+1)$ or $v_2(3j+2)$. These estimates tend to infinity. For $e=1$ the ratio is $a g/f$, and for $e=2$ it is $f/(2a g)$. This proves the last two valuation statements. After the indicated scaling, the reduced rational functions are $b$ and $1/b$. Each is injective on odd arguments before reduction as well: cross-multiply the two restricted series quotients and divide by the argument difference, obtaining a unit because the reduced numerator of the cross product is the argument difference.

At $\ell=2$ the $n=4$ term $5m/324$ contributes, giving
$$
      f(4b^3)\equiv m(1+b^3),\qquad 2g(4b^3)\equiv m\pmod{2R}.
$$
All later terms vanish in these reductions by the same estimates. Now $\rho=f/(2b g)$ reduces to $b^{-1}+b^2$, zero at $1$ and with nonzero derivative there. The same divided difference proves injectivity.

At $\ell=1$ write $F=2f(2b^3)$ and $G=2g(2b^3)$. Formula (1) gives
$$
             F\equiv m(2+b^3)\pmod{4R},\qquad
             G\equiv m(5+4b^3+5b^6)\pmod{8R}.                    \tag{2}
$$
For the first congruence only $n=1,4$ contribute. For the second use $n=2,5,8$, with logarithmic coefficients after scaling
$$
              -1/3,\quad (4/5)\binom{2/3}{4},\quad
                              \binom{5/3}{7},
$$
respectively $5,4,5$ modulo eight. The error at $n=2$ uses $l_2\in4R$. For the omitted terms the lower bounds are $1+j-v_2(3j+1)\ge2$ for $j\ge2$, and $1+j-v_2(3j+2)\ge3$ for $j\ge3$, by direct inspection up to $j=7$ and then the logarithmic bound. Thus $\rho=bG/F\equiv2\bmod8R$ for every odd $b$, using $b^2=1\bmod8$ and (2). The denominator is a unit. Against any candidate slope $\rho_0$ in that congruence class the series $bG-\rho_0 F$ reduces to
$$
                             \bar m b(1+b^6).
$$
At $b=1$ the multiplicity is two. Translating to $b=1+z$ and then substituting $z=2x$ therefore gives at most two roots by Strassmann: the quadratic coefficient has valuation two and all higher ones have larger valuation. This completes the count.

## 3. Reading the first ramified unit coefficient

For comparison take a trace-zero point over $F_2$ on the same split quotient, represented by a torus lift $V$. Replace it by $V^3/NV$, of valuation zero in every coordinate. In each coordinate write this unit as $1+B\varpi\bmod\varpi^2$, $B\in\{0,1\}$. Project the resulting vector of bits to $R$ and call it $B_0$. If the two nonconstant coordinates of the logarithm of this unit are $L_1,L_2$ then
$$
                    2L_1\equiv L_2\equiv B_0\pmod{2R}.
$$
Indeed first factor out $(1+\varpi)^B$. In the logarithm of $1+\varpi$ the $n=4$ term gives $2L_1\equiv1$, and $n=2,8$ give $-1/2-1/2=-1$ in $L_2$. The remaining contributions in these two scaled slots vanish modulo two by the bounds $\lfloor n/3\rfloor-v_2(n)$ in each slot. For a unit $1+\varpi^2 h$, $h$ integral, the terms $n=1,2,4$ give $\varpi^2 h,-\varpi h^2,-\varpi^2 h^4$ respectively. The other terms have depth at least one by $2n/3-v_2(n)\ge1$ for $n=3$ and $n\ge5$. In the second slot the combined residue is $\bar h-\bar h^4=0$ in $\mathbf F_2$ since the coefficient at $\varpi$ in $h^2$ is even. The first slot after doubling is zero. These computations precede linear projection. Thus a unit $B_0$ forces valuation one for the comparison slope. The test applies to any nonzero CM direction provided by the rank-one comparison. Neither primitivity assumption here is automatic.
