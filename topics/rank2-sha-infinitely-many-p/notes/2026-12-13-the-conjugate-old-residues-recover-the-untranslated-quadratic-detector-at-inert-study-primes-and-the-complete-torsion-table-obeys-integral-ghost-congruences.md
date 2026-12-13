# The conjugate old residues recover the untranslated quadratic detector at inert study primes and the complete torsion table obeys integral ghost congruences

Put $A:y^2=x^3+225$, $f=90$ and let $t(d)=\overline{\epsilon(d)}$ be the [original old character](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). For $e=\pm1$ write $G_e$ for the fixed old function with residue $t(d)^e/f$ at $-T_d$ and zero total trace under the old translations by $A[f]$. It exists by using these weights in the completed-zeta sum. The nontrivial weights add to zero, killing the nonelliptic term, and the residues and old trace determine the function. All data can be taken over the fixed old number field; $G_1=G$ is the original function. Use $\partial$ in $dz=dx/(2y)$.

For every sufficiently large inert study prime $p$, the actual rational-function identity over the algebraic closure of its residue field is
$$
                    \partial^{p-1}\overline G_{-1}
                                  =-\overline G_1^{\,p}.                \tag{1}
$$
Consequently, on every ordinary angular group attached to auxiliary split conductors prime to $90p$, the weight-$p$ table for $G_{-1}$ is the negative coefficientwise $p$th power of the original untranslated table, after reduction modulo $p$. Neither the angular group variable nor its exponents are raised to the $p$th power. On the [retained split conductors with large angular order](2026-12-13-elliptic-addition-gives-an-integral-jacobi-transform-of-the-original-angular-coproduct-and-a-large-rank-for-the-translated-mixed-first-derivatives.md) this gives
$$
 [X^2]\mathcal G_{-1,p-1}
        =-\big([X^2]\mathcal G_{1,0}\big)^p\pmod p .                    \tag{2}
$$
In particular the unit test at this stated grade for triviality of the whole usual primary works also at inert study primes with a single positive-weight derivative of a fixed source. For split $p$ use the [unit Euler factor and $G_1$](2026-12-13-one-weight-p-derivative-and-a-period-free-linear-window-recover-the-entire-untranslated-angular-table-on-the-original-curve.md). The finite residues in the source for both types are exactly $t(d)^p/f$. In the absolutely convergent lattice formula the angular characters are trivial on the six units; the matching condition is $t(u)^p=u^p$, as required for the inverse $p$th powers of lattice elements.

To prove (1), the restricted $p$-power of the invariant derivation is zero at supersingular reduction. Thus $\partial^{p-1}\overline G_{-1}$ is a $p$th power. Its leading coefficient at each old pole of order $p$ in the translated normalized parameter is $-t(d)^{-1}/f$, by Wilson's theorem. Since $p\equiv-1\bmod6$, this is precisely the negative $p$th power of the residue of $G_1$. The sum on subtracting these principal poles is a $p$th power of pole order strictly less than $p$ everywhere and hence constant. The full old trace annihilates both functions and the number $f^2$ of translations is a unit. This proves (1). At a kernel of the angular labeling, the $p$-power map is additive on residue coefficients, so it passes through the full sum in each angular class. This proves the coefficient assertions. For the original $K$-rational table the unramified coefficient field at an inert study prime can already be taken to be $\mathbf F_{p^2}$ after reduction: Frobenius over this field acts on auxiliary division by $[-p]$, a scalar that preserves every angular ratio.

## Cartier on every old translate

For every good $p$ in either splitting type and every $s\ge1$ there is also the identity of meromorphic differentials
$$
        C^s(\overline G_{e p^s}\,dz)=\overline G_e\,dz,                \tag{3}
$$
where the subscript is reduced modulo six and $e=\pm1$. Indeed Cartier takes residues to their $p$th roots, preserves simplicity of poles, and commutes with translations. The difference for one application is therefore holomorphic and has old trace zero; a holomorphic invariant differential of trace zero is zero. Iterate. At any integral auxiliary label $S$ reducing away from the poles and any translated parameter $w$ with $dz/dw=1$ at the origin, (3) recovers each coefficient of the differential at $S$ from the coefficient with exponent $p^s(r+1)-1$, followed by the inverse $p^s$-power. The case $r=0$ recovers the actual function value. In particular this coefficient extraction at arbitrary depth has no factorial denominators and works in supersingular characteristic.

## An integral congruence along every prime-power column

Use an integral local parameter at the origin on the original curve that has leading derivative one. For every $S$ on the prime-to-$p$ auxiliary division, write
$$
    W_{e,j}(S)=[w^{j-1}]\big(G_e(S+Z(w))\,dz/dw\big).
$$
After removing fixed bad primes all these coefficients belong to unramified integers at $p$. Let $\sigma$ be coefficient Frobenius on their common complete unramified ring. For $s\ge1$ and every integer $r\ge1$ coprime to $p$ the congruence is
$$
          W_{ep,p^s r}(S)
                  \equiv \sigma W_{e,p^{s-1}r}(S)\pmod {p^s}.          \tag{4}
$$
The same holds after summing over any actual angular class or taking any prescribed row of rational integer weights. In particular the first reduction of this law recovers the original quadratic detector. At higher precision (4) compares consecutive coefficients of the column.

Here are the integral details. For each old pole $T=-T_d$ take a Miller function $h_T$ with divisor $f[T]-f[O]$. It is defined over a fixed old number field. The product of all $A[f]$-translates of $h_T$ is constant because its divisor is zero. Therefore the equality of differentials
$$
                G_e\,dz=\sum_{d}\frac{t(d)^e}{f^2}\,d\log h_{-T_d}
$$
follows from the residues and the old trace, with no remaining holomorphic term. At a nonzero auxiliary section $S$, the normalized germ $h_T(S+Z(w))/h_T(S)$ is an integral unit with constant one away from fixed bad primes. The prime-to-$p$ section stays disjoint from both the old torsion pole or zero and the origin. At $S=O$ instead normalize the unit germ obtained by multiplying $h_T$ by $w^f$; the added $f\,dw/w$ cancels in the weighted sum.

For an integral series $V(w)$ with constant one, write its unique formal factorization $\prod_{i\ge1}(1-b_iw^i)$ in integral coefficients, obtained by removing one degree at a time. Its $j$th logarithmic coefficient is $-\sum_{i\mid j}i b_i^{j/i}$. At $j=p^sr$ and $j/p=p^{s-1}r$, the new divisors give multiples of $p^s$. For each old divisor with $v_p(i)=k<s$, $b_i^p\equiv\sigma b_i\bmod p$ gives equality of its two powered contributions modulo $p^{s-k}$ before multiplication by $i$, by repeated powering. This proves the congruence of the logarithmic coefficients. Since $\sigma$ acts on the old sixth roots of unity by the exact $p$th power and fixes the rational $f^{-2}$, summing the congruences gives (4). No identification of a characteristic-zero full table with its derivative, or nonvanishing of its specified quadratic component for infinitely many distinct primes, follows solely from these congruences.
