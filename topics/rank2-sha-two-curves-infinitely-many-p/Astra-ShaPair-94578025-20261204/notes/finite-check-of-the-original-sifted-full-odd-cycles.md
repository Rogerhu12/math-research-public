# Exact full odd-modulus cycles at five primitive-norm auxiliaries

**有限精确计算（中间验证，不是无穷性结论）。**

Put $A=137\cdot219$, $n=(q-1)/2$, and use the two actual characters $\eta_+(a)=(137/a)$ and $\eta_-(a)=(-219/a)$ of R31/R39. Write $C_q=C_++C_-$ for the absolute cycle of R39 with the two weights $\eta_\pm(a)\binom{\operatorname{ind}_q a}{2}$. The generator $g$ is the least positive integer generating the quotient by $\{\pm1\}$. The following table gives integer residues in the absolute sign bases below.

| $q$ | Primitive $q-1=x^2+y^2$ | $n$ | $g$ | $c_+$ | $c_-$ | Order of $C_q$ |
|---:|---|---:|---:|---:|---:|---:|
| 59 | $3^2+7^2$ | 29 | 2 | 10 | 17 | 29 |
| 131 | $3^2+11^2$ | $5\cdot13$ | 2 | 60 | 5 | 13 |
| 251 | $9^2+13^2$ | $5^3$ | 3 | 70 | 25 | $5^2$ |
| 443 | $1^2+21^2$ | $13\cdot17$ | 2 | 7 | 145 | 221 |
| 9803 | $1^2+99^2$ | $13^2\cdot29$ | 2 | 2433 | 2391 | 4901 |

These examples disprove identical vanishing throughout the primitive-norm family. At $q=251$ both sign components reduce to zero modulo 5 although the full cycle has order 25. The Euler factor for the negative sign at 137 is $-20$, divisible by 5. This example therefore illustrates the distinction of integral orders in R39 without asserting a usual-primary conclusion at 5.

## The integral absolute sign lines

Represent the 48 right Manin symbols $e=\{\gamma0,\gamma\infty\}$ by the projective bottom rows modulo 32. Index $(c,1)$ by $c$ for $0\le c<32$, and index $(1,d)$ by $32+d/2$ for even $0\le d<32$. Impose $e_g+e_{gS}=0$, $e_g+e_{gU}+e_{gU^2}=0$, where the transformations on a row are $(c,d)\mapsto(d,-c)$ and $(c,d)\mapsto(d,-c-d)$. The Manin presentation computes the integral relative homology since $\Gamma_0(32)$ has no elliptic stabilizers in the projective modular group. Integer elimination in the script checks all pivots have magnitude one, producing the ordered free basis
$$
                      32,\ 36,\ 40,\ 41,\ 42,\ 44,\ 45,\ 46,\ 47.
$$
Each free symbol indexed by $32+d/2$ has boundary $[0]-[-1/d]$ using the matrix with top row $(0,-1)$. The cusp classification by $\gcd(d,32)$ and the numerator class modulo $\gcd(\gcd(d,32),32/\gcd(d,32))$ identifies the same cusp for $d=18,26,30$. The other six endpoints are distinct from it and each other. Thus in this relative basis the absolute submodule consists exactly of triples $(a,b,c)$ in slots $41,45,47$ with $a+b+c=0$. Complex conjugation replaces the bottom row by $(-c,d)$; integral Manin reduction sends those three basis symbols respectively to $e_{41},e_{41}-e_{45}+e_{47},e_{47}$. Since $n$ is odd, the sign generators of the absolute lattice modulo $n$ in these three slots are
$$
                        (1,0,-1),\qquad (1,-2,1).
$$
The coefficients $c_+,c_-$ above refer to these generators. The zero-boundary calculation for each character holds already integrally: all endpoints of denominator $Aq$ represent the same cusp, and the CRT sum of each nontrivial old character at fixed $a\bmod q$ is zero. Conjugation multiplies the two cycles by $+1,-1$, respectively. Consequently their sum has order $n/\gcd(n,c_+,c_-)$.

## Direct and old-conductor reconstructions

First sum the original Manin paths at all $(a,Aq)=1$. In the ordinary continued fraction for $a/(Aq)$ let $s_i$ be the denominators of its convergents, starting $s_{-2}=1,s_{-1}=0$. The oriented step from the previous convergent to the next has bottom row $(s_i,(-1)^{i+1}s_{i-1})$: changing the sign of the second column makes determinant one while preserving its endpoint. Adding these edges gives exactly $\{\infty,a/(Aq)\}$. CRT on the old factor can be implemented with $\eta_+=(a/137)$, $\eta_-=(a/3)(a/73)$, since these are the quadratic characters attached to the fundamental discriminants $137,-219$. The script independently checks both old-color zeroth moments and the exact absolute sign lines.

Second, start with the same weighted paths at $tq$ with $t=137$ or $219$. Write $C_i(m)$ for the order-$i$ binomial moment at $mq$ of this character. If $\ell\mid A/t$ is newly adjoined, the integral modular-symbol Hecke norm used in R31 gives, with $k=\operatorname{ind}_q\ell$ and $b_\ell=a_\ell(E_1)-2\eta(\ell)$,
$$
 C_0(m\ell)=b_\ell C_0(m),\qquad
 C_2(m\ell)=b_\ell C_2(m)-\eta(\ell)k^2 C_0(m).
$$
Indeed the two translations by $\pm k$ in the norm factor satisfy $\binom{j+k}2+\binom{j-k}2=2\binom j2+k^2$ in the full odd modulus. The classes at each stage are absolute and $T_\ell$ acts there by $a_\ell(E_1)$ because $X_0(32)$ has genus one. The original traces at $3,73,137$ are $0,-6,-22$, using Gaussian primary generators $-3+8i,-11+4i$ at the two split primes. The two scales for the positive sign multiply to $-16$; the negative sign has scale $-20$. The script retains the correction involving $C_0$ and verifies its zero value.

For the first four rows the script compares every coordinate of both orders on both signs from these two independent reconstructions. The largest row uses the old-conductor reconstruction. No numerical period normalization enters. Run from the session directory:

    node scripts/sifted-full-odd-cycles.cjs

Node v24.22.3 returned five newline-terminated JSON records. The SHA-256 of the program is 0db34411f90465493e6c50adc8578740990d9bdb7014e9f8f62ee4f7d0028a88 and that of the exact default standard output is f7be1fda85865da46031ca67169eb843923f646e2a6b24bac40402c6430a914f. Individual arguments such as 443:direct choose the same original full-conductor cross-check. The calculation gives finite examples and leaves nonvanishing after an arbitrary finite set of exclusions open.
