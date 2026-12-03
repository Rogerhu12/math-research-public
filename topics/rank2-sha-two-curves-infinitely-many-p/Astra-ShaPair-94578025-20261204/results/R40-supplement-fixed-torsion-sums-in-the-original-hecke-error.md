# R40 supplement — Fixed torsion sums in the original supersingular Hecke error

**已证明（中间结果）。** The original marked usual-primary nonvanishing and the main objective remain unproved.

Retain the source CM elliptic curve and enhanced point $x_0$ of [the divided Ramanujan identity](R40-the-original-divided-ramanujan-value-and-exact-hecke-propagation.md), together with the two actual differentials $f_d$ there. The prime $p\equiv3\bmod4$ is sufficiently large and good. Put the **source elliptic curve at the mark**, with the Hodge differential of this frame, in the short model
$$
        E_0:y^2=x^3-bx,\qquad \omega=dx/(2y),\qquad
        dF=(D F)\omega .
$$
This is the unique short coordinate pair with this differential (over the fixed marking field, with 6 invertible); $b\ne0$. It is the elliptic curve on the modular source at the CM point; the two maps to the conductor-800 **target** provide the scalar forms $f_d$. A rescaling of the source differential must rescale these coordinates as well.

For every fixed good auxiliary prime $\ell$, every $C\subset E_0[\ell]$ of order $\ell$, and all sufficiently large such $p$, let
$$
 s_C=\sum_{P\in C\setminus0}x(P),\qquad
 c_p=D^{p-1}x\in k^\times .
$$
The second expression is a nonzero constant after reduction to the perfect residue field $k$, as shown below. With the transported invariant differential on $E_0/C$, the actual Hecke error in (5) of the divided Ramanujan identity satisfies
$$
     \boxed{\qquad
     \overline{\epsilon_\ell}(x_0,C)=\frac{s_C^p}{\ell\,c_p} .
     \qquad}                                                              \tag{1}
$$
The $s_C$'s are fixed characteristic-zero algebraic numbers, reduced in the chosen marking. In particular on any fixed Frobenius conjugacy class with a chosen prime of a fixed finite Galois field containing all these data, the factors $s_C^p$ are reductions of the corresponding $\sigma(s_C)$. The equality uses only one scalar $c_p$ for all fixed auxiliaries and all subgroups at the same prime and mark.

**Eisenstein normalization.** Write $k_0=p-1$, and use the lattice of the chosen differential. For any even $k_0>2$ the normalized modular Eisenstein value equals
$-k_0!\,G_{k_0}(\Lambda)/B_{k_0}$, where $G_s(\Lambda)=\sum_{\lambda\ne0}\lambda^{-s}$; this follows at the Tate differential by $2\zeta(k_0)/(2\pi i)^{k_0}=-B_{k_0}/k_0!$. Passing to $E_0/C$ adds the nonzero lattice cosets indexed by $C$. Summing their absolutely convergent series, or differentiating the defining convergent series of $\wp$, yields exactly
$$
  \epsilon_\ell(x_0,C)=
    -\frac{p-1}{p B_{p-1}}\sum_{P\in C\setminus0}D^{p-3}x(P).             \tag{2}
$$
Here $x=\wp$ for this source lattice; for even $k_0$, $D^{k_0-2}\wp(z)=(k_0-1)!\sum_\lambda(z+\lambda)^{-k_0}$. By von Staudt–Clausen, $pB_{p-1}\equiv-1\bmod p$; the scalar in (2) consequently reduces to $-1$.

**Integration on the fixed supersingular special fibre.** The invariant derivation on $E_0$ satisfies $D^p=0$: its $p$-th power is invariant and is zero because the Hasse invariant vanishes. Alternatively $[i]$ acts on $D$ and $D^p$ with conjugate eigenvalues, while all invariant derivations span the same line. Thus $D^{p-1}x$ is a $p$-th power in $k(E_0)$, with its only possible pole at zero of order at most $p+1$. Its root could have at most one simple pole, so is constant by genus one. It is nonzero. Indeed $D$ acting on the degree-$p$ vector space $k(E_0)/k(E_0)^p$ (meaning $k(E_0)$ as a vector space over $k(E_0)^p$) has one-dimensional kernel. It is therefore one nilpotent Jordan block of size $p$. If $D^{p-1}x=0$ then $x\in D(k(E_0))$ and $x\,\omega$ is exact. But its Cartier image is a nonzero multiple of $\omega$. In the hyperelliptic formula its coefficient is that of $x^{p-1}$ in $x(x^3-bx)^{(p-1)/2}$, a unit since the required binomial index is $(p-3)/4$. No higher Cartier slot occurs.

Put $F=D^{p-3}x/c_p,\ U=DF$. Then $DU=1$. In $t=-x/y$ the leading terms of $x,D$ are $t^{-2}$ and $\partial_t$. The sole pole of $U$ has order $p$, with leading coefficient $a=-(p-1)!/c_p=1/c_p$; $F$ has sole pole of order $p-1$. Since $D(F-U^2/2)=0$, the difference is a $p$-th power of a function with pole order at most two at zero. Its leading coefficient and value at $T=(0,0)$ give
$$
                 F=U^2/2-(a^2/2)x^p .                                   \tag{3}
$$
For the constant at $T$, $F$ is odd under $x\mapsto-x,y\mapsto iy$, and $U$ is odd under group inversion. Both are regular and vanish at $T$.

**Prime-to-$p$ torsion.** Fix an odd integer $n>1$ with $n\equiv1\bmod\ell$; omit primes dividing $n(n-1)$. The odd order-$n$ division polynomial $\psi_n(x)$ has simple zeros at $E_0[n]\setminus0$ and a pole of order $n^2-1$ at zero. In the rational function field one has
$$
          [n]^*U-nU=\frac{a}{n}(D\log\psi_n)^p .                         \tag{4}
$$
The left side is killed by $D$. At a nonzero $n$-torsion point its $p$-th root, in the translated parameter $t$, has principal coefficient $a^{1/p}/n$. The right side has the same root principal coefficient since the zero of $\psi_n$ is simple. At zero the left coefficient before taking the root is $a(n^{-p}-n)$; on the right it is $a(1-n^2)^p/n$, the same in $k$. There are no further poles, and pole orders of the roots are at most one. The resulting constant is zero by inversion oddness. This proves (4) including the factor of $n$.

For $P\in C\setminus0$, define the fixed, characteristic-zero algebraic number $S(P)=D\log\psi_n(P)/(n(1-n))$. The evaluation is regular because $nP=P\ne0$. Equations (3) and (4) give
$$
        U(P)=a\,S(P)^p,\qquad
        D^{p-3}x(P)=\frac{1}{2c_p}\big(S(P)^2-x(P)\big)^p .              \tag{5}
$$
Only the fixed values on these finitely many points are needed.

To sum (5), $S$ is odd and satisfies the characteristic-zero addition law $S(P+Q)-S(P)-S(Q)=m(P,Q)$ when $P,Q,P+Q\ne0$, where $m(P,Q)$ is the chord or tangent slope. For details let $P=z\bmod\Lambda$ in the fixed complex uniformization. The identity between the division polynomial and $\sigma(nz)/\sigma(z)^{n^2}$ up to a constant follows from their equal divisors and ellipticity. Taking a logarithmic derivative gives
$$
       S(P)=\zeta(z)-\eta((n-1)z)/(n-1),
$$
where $\eta$ is the additive quasiperiod on $\Lambda$. The usual zeta addition law follows from cancellation of the simple poles of its difference with the chord slope (and the expansion at zero); it applies equally to a tangent by taking the limit. The linear quasiperiod correction cancels in the addition law for $S$. Now sum
$$
       (S(P+Q)-S(P)-S(Q))^2=x(P+Q)+x(P)+x(Q)
$$
over all ordered $P,Q\in C\setminus0$ with $P+Q\ne0$. On the right each of the three summands contributes $(\ell-2)\sum x(P)$. On the left the square terms contribute $3(\ell-2)\sum S(P)^2$. The pairs $(P,P+Q)$ run through distinct nonzero pairs and $\sum S(P)=0$, giving $+2\sum S(P)^2$ for each of the first two cross terms. The third cross term also gives $+2\sum S(P)^2$ since the omitted pairs $Q=-P$ contribute $-\sum S(P)^2$. Thus $\ell\sum S(P)^2=(\ell-2)\sum x(P)$. Combining this equality with (2) and (5) proves (1).

**The two original Hecke errors.** Let $f_d(C)$ be the value of the original weight-two section at $(E_0/C,\omega',\text{transported tame mark})$. In the normalized trace the right-hand side of (6) of the divided Ramanujan identity at $x_0$ is exactly
$$
   -\frac{2(RA)(x_0)}{\ell c_p}
              \sum_{|C|=\ell} s_C^p f_d(C)\pmod p .                      \tag{6}
$$
The factor $RA(x_0)$ is nonzero: the Hasse divisor is simple, and the Kodaira–Spencer value on $R$ is a unit. The two sums in (6) are reductions of fixed algebraic sums after selecting Frobenius on the fixed data. This calculation removes the varying Eisenstein weight from the *propagation term*. It does not equate this term with the primary marked value $(RG_{p,d})(x_0)/p\bmod p$. Even the equality of $T_\ell RG_{p,d}$ with a specified multiple of $RG_{p,d}$ fails by (6) unless the displayed error vanishes. The unknown neighbouring values have to be controlled at the extra Witt digit to infer a result about the original usual groups.

