# A square-root lower bound for the actual first variation rank

**Theorem (proved).** Take all even $4\le a\le p-3$, $b=p+1-a$, $p>37$. Form $\Psi_a$ as in [the nonzero variation calculation](R2119-a-nonzero-first-deformation-form-in-every-characteristic-above-thirty-seven.md). Put
$$
              B=\left\lfloor\sqrt{(p-5)/2}\right\rfloor,\qquad
              M=\lfloor B/4\rfloor .
$$
The rank of the $\Psi_a$ as modular forms, and equally the rank of their evaluation matrix on geometric supersingular curves with an arbitrary frame at each invariant, is at least $\lceil M/2\rceil$. Thus at least this many distinct nonelliptic geometric supersingular invariants have some nonzero variation coefficient. The estimate holds with no regular-prime assumption.

## 1. Removing both Bernoulli terms by one recurrence

Work in $\mathbf F_p$. Write $z=a-1$ and $\sigma_z(m)=\sum_{d\mid m}d^z$. For $m<p$ all the divisors are units, and $b-1\equiv-z\bmod p-1$. Up to nonzero column scalings the forms have expansions
$$
             a e_a\vartheta e_b-b e_b\vartheta e_a,\qquad
      e_i=-B_i/(2i)+\sum_{j\ge1}\sigma_{i-1}(j)q^j,\quad
             \vartheta=q\,d/dq
$$
by the calculation just cited. The coefficient of $q^m$ multiplied by $2/m$ is the following row indexed by $z=3,5,\ldots,p-4$:
$$
 U_m(z)=B_b\sigma_z(m)-B_a\sigma_{-z}(m)
    +2\sum_{i=1}^{m-1}(a-i/m)\sigma_z(i)\sigma_{-z}(m-i).
                                                                    \tag{1}
$$
Indeed the factor in the convolution before normalization is $a(m-i)-bi=am-i$ in the residue field. The symbol $B_j$ with subscript denotes a Bernoulli number. Let $R$ be the dimension of the span of the forms. The rows $U_1,\ldots,U_B$ have rank at most $R$.

Put $L(z)=1+2^z+2^{-z}$. For **every** $1\le n\le M$, without a parity restriction, take
$$
     Z_n=U_{4n}-L U_{2n}+L U_n-\mathbf1_{2\mid n}U_{n/2}.           \tag{2}
$$
Omit the last term for odd $n$. Both Bernoulli terms disappear. In fact for $x=2^z$ or $2^{-z}$, the sums $S_d=1+x+\cdots+x^d$ with $S_{-1}=0$ obey
$$
                   S_{d+2}-L S_{d+1}+L S_d-S_{d-1}=0
                              \qquad(d\ge0).
$$
Taking successive differences gives $x^{d+2}-(L-1)x^{d+1}+x^d=0$. Apply this to the exact two-part of $n$ and use multiplicativity at its odd part. Equation (2) also bounds the rank of the $Z_n$ by $2R$, since all these rows are in the sum of the old row space and its coordinatewise multiple by $L$.

## 2. Independence via the largest rational frequency

Each remaining row in (2) is a linear combination of the functions
$$
                         t^z,\quad z t^z,\qquad
             t=c/d>0,\qquad c,d\in\mathbf Z_{>0},\quad c+d\le B.   \tag{3}
$$
Indeed the convolution frequencies at $m$ are $c/d$ with $c\mid i$, $d\mid m-i$, and multiplication by $L$ at most doubles one of the two entries. We distinguish the positive rational frequencies before reduction. If there are $s$ distinct such rationals, $2s\le B(B-1)<(p-5)/2$. Their residues have distinct squares: equality up to sign would make $p$ divide $cd'\pm c'd$, and $0<cd'+c'd\le(c+d)(c'+d')\le B^2<p$. The difference case is therefore equality as rationals.

The functions (3) are independent on the indicated $z$. There are $(p-5)/2$ odd arguments starting at $3$. On writing $z=3+2j$ and applying invertible operations within each pair, the first $2s$ evaluations give the columns $(t^2)^j$ and $j(t^2)^j$. The transpose evaluates polynomials of degree $<2s$ and their derivatives times the nonzero arguments at $s$ distinct points $t^2$. A polynomial killed by these evaluations has $s$ double roots and must be zero.

In $Z_n$ the largest positive rational frequency is $4n-1$. It comes only from $i=4n-1$ in the first term of (2), with coefficient polynomial
$$
                               2(z+1/(4n)).
$$
The other frequencies from $U_{4n}$ are smaller, and from $L U_{2n}$ the maximum is at most $4n-2$. The remaining terms have smaller maximum as well. In any nonzero linear combination, the row with largest index therefore contributes an uncancelled linear coefficient of its largest frequency. Independence of (3) proves that all $M$ rows are independent, giving $2R\ge M$.

Finally the forms belong to $S_{p+3}$ and its evaluation on the geometric supersingular locus is injective by [the first deformation theorem](R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation.md). Evaluation does not depend for its rank on any chosen frame, and the two elliptic invariants when supersingular contribute zero by their automorphisms. This proves the remaining statements. Neither a lower bound on the rank restricted to rational invariants nor a necessary higher Hilbert condition is deduced from this geometric rank alone.
