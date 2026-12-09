# An elliptic residue identity for all powers of the ordinary étale division logarithm

Let $F_s$, $0\le s\le3$, be the four fixed functions on $E_0:Y^2=X^3+1/4$ with the transferred conductor-$90$ marking of $E:y^2=x^3+225$ from [the finite sigma formula](2026-12-09-a-finite-sigma-expansion-for-the-etale-kernel-polynomial-and-the-two-complete-ordinary-angular-coefficients.md). Keep $D=d/dz$, $\beta=\bar\pi_0$, $a=\pi_0+\beta$, $p=N\beta$ and $p=1\bmod6$. The residue of $F_s\,dz$ at each old pole $B$ is $r_B Z(B)^s$. Define
$$
 N_{s,k}=\sum_{0\ne y\in E_0[\beta]} F_s(y)(-pZ(y))^k,\qquad k\ge0.
$$
The following identity evaluates every one of these characteristic-zero traces in terms of the fixed old divisor and the origin.

## A generating function with fixed remaining poles

Use the normalized equianharmonic sigma function and put
$$
 {\cal K}(w,z)=\frac{\sigma(\beta w+\beta z)}
                   {\sigma(\beta w)\sigma(\beta z)}e^{-p\zeta(w)z}
              =\Psi_{\beta w}(\beta z)e^{-pZ(w)z}.
$$
Each Laurent coefficient in $z$ is elliptic in $w$. In fact translating $w$ by a period changes the sigma quotient and the exponential by inverse multipliers since $N\beta=p$. At a nonzero $y\in E_0[\beta]$ the residue in $w$ is $\beta^{-1}e^{-p Z(y)z}$, by translation from the period $\beta y$ in the numerator and denominator. Apart from these points and the poles of $F_s$, only $O$ can contribute to the coefficientwise residue theorem. Consequently
$$
 N_{s,k}=-\beta k![z^k]\left(
       \sum_B r_B Z(B)^s\Psi_{\beta B}(\beta z)e^{-pZ(B)z}
        +\operatorname{res}_{w=0}F_s(w){\cal K}(w,z)\,dw\right).       \tag{1}
$$
The old arguments $\beta B$ range over fixed prime-to-$p$ torsion. All residues and coefficients in (1) use the given additive coordinate. The poles in $z$ have their ordinary Laurent interpretation.

## The actual precision of the origin term

Put $m_s=6-s$. One has $\operatorname{ord}_O F_s\ge m_s$: the assertion for $s=0$ uses the true degree-six zero, and for $1\le s\le3$ it follows from regularity and character $v^{-s}$ under $v\in\mu_6$. Write $\log(\sigma(z)/z)=\sum_{6\mid n,\ n\ge6} c_n z^n$. For $m,n\le4(p-1)$ one has
$$
 v_p(c_n)\ge-\lfloor n/(p-1)\rfloor,\qquad
 v_p([w^m]F_s(w))\ge-\lfloor(m-m_s)/(p-1)\rfloor\quad(m\ge m_s).
$$
Indeed in $u=X^{-1/2}$ the parameter is $z=uV(u^6)$ as in (1) of the finite sigma formula. The sole nonintegral coefficient of $V$ in this window is at $u^{p-1}$ and loses at most one digit. Products and unit inverses preserve the bound $-\lfloor n/(p-1)\rfloor$ in degree $n$, as does compositional inversion after removing the leading parameter, by successive substitution. The integral algebraic-parameter expansion of $u^{-m_s}F_s$ gives the second bound. Also $\sigma(z(u))/u$ has integral logarithm through this window: all possible $6i-1$ are prime to $p$ for $6i\le4(p-1)$, as are the $6i$. The additional logarithm in $u(z)/z$ uses denominators at most $4(p-1)/6<p$ because the unit has first possible positive degree six. This gives the first bound.

At the origin the generating kernel is
$$
 \beta^{-1}(w^{-1}+z^{-1})e^{-pz/w}
 \exp\sum_{6\mid n,\ n\ge6}c_n
   \left(\beta^n((w+z)^n-w^n-z^n)-pnzw^{n-1}\right).
$$
Every term of the last exponent is divisible by $wz$. Fix $j\in\{2,3\}$, $0\le s\le j$, $0\le l\le j-s$, and $k=(l+1)(p-1)-s$. For a term $[w^m]F_s$ contributing to $[z^kw^{-1}]$ one has $m+\sum n=k$ by homogeneity. Its index $i$ in $e^{-pz/w}$ satisfies $m_s\le i\le k+1$. All factorials in the other exponential are units by the total degree and the lower bound six. The possible remaining loss from $F_s$ and the $c_n$ together is at most $\lfloor(k-m_s)/(p-1)\rfloor=l$, exactly $v_p(k!)$. Since $i-v_p(i!)\ge m_s$ throughout the indicated window, this proves
$$
      v_p\left(k![z^k]\operatorname{res}_{w=0}
                 F_s(w){\cal K}(w,z)\,dw\right)\ge 6-s.                \tag{2}
$$
The bounds $m+\sum n=k$ and $i\le k+1$ also justify the finite coefficient extraction in this expansion.

## Summing the complete old terms

Set $G_t(z)=\sum_B r_B Z(B)^t\Psi_{\beta B}(z)$ and $A_{t,n}=n![z^n]G_t(z)$ for $n\ge0$. For fixed $t$ these are drawn from a finite family as $\beta$ varies modulo $90$. The functions are regular at zero for $0\le t\le3$ since the total residue of $F_t\,dz$ vanishes. This remains true at $t=4$ by the nontrivial sixth-root character of the sum of residues. In these cases all the derivatives $A_{t,n}$ are integral at good primes: rescaling the argument by $90$ makes each sigma quotient an elliptic function, and $[90]^{-1}$ is integral on the formal curve. For all other $t$ its possible simple pole costs at most one digit in $A_{t,n}$ in the range $0\le n\le4(p-1)$. This follows from the same parameter bound for a Laurent series with a simple pole, giving a loss $\lfloor(n+1)/(p-1)\rfloor$ before multiplying by $n!$. The fixed old powers $Z(B)^t$ are integral.

The polynomial regularization of [the return-kernel calculation, (3)](2026-12-09-a-cm-isogeny-of-degree-linear-in-p-for-the-full-ordinary-scheme-traces.md) gives the following expression before reduction, with $v_l=(l+1)(p-1)$:
$$
   a^{-1}\sum_{s=0}^j\sum_{l=0}^{j-s}
       {j\choose s}{j-s\choose l}(-1/a)^l p^{s-j} N_{s,v_l-s}.
$$
The origin terms vanish modulo $p$ by (2). In the old terms of (1) let $t=s+i$ where $i$ is the index in the exponential $e^{-pZ(B)z}$. Combining the contributions at each $t,l$ uses
$$
 \sum_s(-1)^s{j-l\choose s}{v_l-s\choose t-s}
     ={v_l-j+l\choose t},
$$
by extracting a coefficient of $(1+X)^{v_l}(1-X/(1+X))^{j-l}$. Terms $t\ge j+1$ vanish modulo $p$ after their factor $p^{t-j}$: at $t=j+1\le4$ the derivatives are integral and all later terms lose at most one digit. A bare $z^{-1}$ term at the last exponential index has valuation at least $k+1-v_p(k+1)$ before division by at most $p^j$, so does not affect this truncation. Accordingly the $j$th power trace equals modulo $p$ the value of
$$
 -\frac{\beta}{a p^j}\sum_{l=0}^j {j\choose l}(-1/a)^l\beta^{v_l}
     \sum_{t=0}^j(-p/\beta)^t
               {(l+1)p-j-1\choose t}A_{t,v_l-t}.                    \tag{3}
$$

Every $t\ge1$ in (3) in fact disappears after summing $l$. On the ring of integral formal elliptic germs the invariant derivation satisfies $D^p=aD\bmod p$, by the restricted power of that derivation and the Hasse invariant of its dual differential. Rescaling by the integral formal isomorphism $[90]^{-1}$ above preserves the congruence, since $90^{p-1}=1\bmod p$. Put $L=(\beta^{p-1}/a)D^{p-1}$. Thus $D(1-L)$ is divisible by $p$ on the entire integral local germ ring and commutes with $D,L$. For $0\le t\le j<p$, the coefficient of $l^u$ in the binomial polynomial of (3) is divisible by $p^u$. Expanding the monomial in falling factorials gives $l$-sums which are multiples of $L^d(1-L)^{j-d}$ for $d\le u$. The spare factor $D^{p-1-t}$ supplies the $j-d$ required powers of $D$. The full sum at fixed $t$ is therefore divisible by $p^j$ before the factor $p^{t-j}$. It follows that the actual residue is
$$
            -\frac{\beta^p}{a}
            \left.D^{p-1-j}
                 \left(\frac{D(1-L)}p\right)^jG_0\right|_O
                                                   \pmod p.          \tag{4}
$$
The simultaneous quadratic and cubic test is unchanged, using the two unconditional lower zeros. Formula (1) gives the full power sums in characteristic zero, and (2)–(3) quantify the disappearance of the origin and the higher old weights at the target precision. The final derivative (4) involves the ordinary moment sequence of [the common-denominator criterion](2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md). Nonvanishing of the original residue for infinitely many ordinary primes remains open.
