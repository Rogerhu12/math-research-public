# Exact multiplicative descent throughout the noncyclic tower

Assume the noncyclic second local projective field and take $p$ sufficiently large independently of the level. Use the action on the multiplicative marking space in [the good multiplicative theorem](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), §1, and the notation of [the additive tower](R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower.md) and [the coefficient test](R2119-the-last-coefficient-test-for-the-iterated-additive-descent.md). Choose compatible second leaves as there and any higher lifts. Write $\beta_x$ for the multiplicative projection at the resulting leaf of level $m$, and $\beta_0$ for the root. Use the unweighted moments
$$
                          M_i(c)=\sum_x c_x r_x^i
$$
in this paper. As before $r_x$ are the normalized second-leaf labels in $\mu_n$, $n=p+1$, and $d=n-j$. The finite test for $h$ with kernel $\mu_p$ is applied over $H_m$ at all places over $p$ on the full indicated simple sibling copy.

For $m\ge2$ set $q=m-1$, $s=p^q$, $A=s/p$, $t=s^2$, and
$$
 \begin{split}
 B&=(j+dp^2)(s^3-1)/(p^3-1),\qquad W=ps+B/t,\\
 L&=\lfloor W/n\rfloor,\qquad N=L-\lfloor L/p\rfloor,\qquad k=N-A .
 \end{split}                                                               \tag{1}
$$
For the following table use **$q+2$** modulo six.
$$
\begin{array}{c|ccc}
 q+2\bmod6&r&R&I\\ \hline
 1&d-2&j+1&[j+3,n-j-3]\\
 2&j&p&\varnothing\\
 3&p-1&d+1&[d+2,n-d-2]\\
 4&d&j-1&[j+1,n-j-1]\\
 5&j-1&1&[d+2,n-d-2]\\
 0&1&d-1&\varnothing
\end{array}                                                               \tag{2}
$$
Put $b=\min(R,p-r)$, $S=\{0\}\cup[b+1,n-b-1]$, with reversed intervals empty. Let $P_m$ denote the sphere-$m$ span in the multiplicative projection.

**Theorem.** All the multiplicative descents fixed over $H_m$ and finite for $h$ at $p$ are
$$
                \mathbf F_p\beta_0+T^{k+1}P_m+
                    \left\{T^{k-1}\sum c_x\beta_x+
                             T^k\sum c'_x\beta_x\right\},
$$
where the moment supports for $c,c'$ are contained in $I,S$ respectively. The total dimension per sibling multiplicity is
$$
                             n(s-k-1)+|I|+|S| .
$$
In particular at $m=2$ the dimension is $2p+\max(0,n-2d-3)$. These assertions concern the multiplicative condition and do not assert the existence of a finite lift to full residual cohomology.

## 1. Invariants and the first cutoff

The full multiplicative module is the direct sum of the root line and the boundary functions modulo constants by [the elementary divisors](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md). The result on $H_m$-invariants of the second summand is exactly the sphere permutation space modulo constants. Indeed for a representative of an invariant class the difference under any element of the $m$-th principal projective group is constant. These constants define a character which vanishes on stabilizers of individual ends. It factors through the first quotient of that group, since the next principal group consists of $p$-th powers by fullness and the congruence rule. The images of the stabilizers span this quotient: the upper and lower triangular trace-zero subspaces already suffice, with the corresponding ends chosen as coordinate axes. Thus the character is zero, and the orbits on the boundary are the balls of level $m$. Here the full principal group acts even after fixing the auxiliary projective field by independence. By [the multiplicative sphere relations](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md) the sum with the root is therefore precisely $\mathbf F_p\beta_0\oplus P_m$, and $P_m$ has just the one constant relation. Descent is unique by the absence of $p$-th roots of unity. The root is already finite.

Work at $p$ in $L_m$ with unramified enlargement as usual, and write $v_q=v_{L_m}/t$ so $v_q(p)=ns$. On a single branch this is the leaf valuation. The local $h$ image is given by unit depth $>ps$ in these units by §2 of the good multiplicative theorem. Thus for a unit it suffices to test vanishing of its logarithmic differential through that cutoff. The cutoff has exponent divisible by $p$ in $L_m$.

The sphere has $n$ regular $T$-blocks of length $s$ before its single bottom relation. As in the additive calculation it suffices to test $T^{k'}$ on the specified leaves for $k'=k-2,k-1,k,k+1$, with the first two omitted when the critical support is just $\{0\}$. Let $N'=k'+A$. At $m\ge3$ the most significant digit of each such $N'$ is $p-2$, as shown below. Use on the units the lifted representative of $T^{k'}$ obtained by replacing a digit operator $T^{p^i}$ by $\tau^{p^i}-1$ and taking the product of the indicated powers of these operators. This is legitimate modulo $p$-th powers. At the top the multiplicative difference $\tau^A-1$ raises the single-leaf unit depth by at least
$$
                             b_q=n(s-1)/(p-1)
$$
by the cyclic terminal jump. Initially the units differ from a common residue lift in positive integral order on each branch. Thus the representative $U$ has depth at least $(p-3)b_q+1$ for $m\ge3$. At $m=2$ the same reasoning gives depth at least $(p-4)n+1$ for the needed powers, using $k=p-2$ and $A=1$. These bounds also hold for products of such representatives. The lifted operators for lower digits amount to products of translates, which preserve the lower bounds.

On $L_m$ the terminal axis has lower jump $B$ by [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). In expanding $(\tau^A-1)U$ additively, exponents divisible by $p$ contribute at orders at least
$$
             (p-4)b_q+1+\min(pB/t,B/t+ns)> W .
$$
Indeed $pB/t\ge ds$ and $d\ge n/3$ in the cases considered, and $B/t<s$ for large $p$. Exponents prime to $p$ are shifted exactly by $B/t$. Because the logarithmic coefficient is obtained by multiplying the ordinary differential by a unit, the multiplicative finite criterion is consequently
$$
                                v_q(\tau^A U/U-1)>W.                        \tag{3}
$$
As in the additive calculation this only concerns orders below $ns$. There is no carry in adding the top digit to $k'$ for $m\ge3$. At $m=2$, $T^{p-1}P_2$ consists of first-sphere differences and is finite by actual evaluation. We need only $k'\le p-2$ there.

## 2. The numbers and the precision at the top

Write $W_C$ for (1) of the additive tower evaluated at $q+2$ instead of $q$. Direct subtraction gives
$$
          W_C-W=n(p-1)(d-1)s+
              \frac{(j+dp^2)(1-p^{-6})}{s^2(p^3-1)} .
$$
The last small positive term does not affect the integer part. Indeed $ps+(j+dp^2)s/(p^3-1)$ has fractional part at least $1/(p^3-1)$, and the subtraction in (1) is $(j+dp^2)/(s^2(p^3-1))$. More explicitly, according to $q\equiv0,1,2\bmod3$ the positive fractional tails before subtraction have numerators
$$
                         j+dp^2,\qquad jp+d,\qquad jp^2+dp
$$
over $p^3-1$. Each numerator exceeds $(j+dp^2)/s^2$ for large $p$. This gives $r=L\bmod p$, $R=\lfloor W\rfloor-nL$ exactly as in (2), and
$$
                    N_C-N=(p-1)^2(d-1)s/p .
$$
For $q=1$ this gives $N=p-1$. For $q\ge2$ the digits below the most significant digit of $N$ agree with those of $N_C$ in the corresponding positions. The leading digit is $p-2$: in fact
$$
                   N=\frac{p-1}{pn}\left(p+\frac{j+dp^2}{p^3-1}\right)s
                                      +O(1)
$$
and on division by $A$ the main term is $p-2+(2+(p-1)(j+dp^2)/(p^3-1))/n$, separated from both endpoints by a fixed positive amount. This proves the digit assertions, also for the bounded shifts of $N$ in use.

We employ the effective weights $P(N')$ and offsets $M$ of §§1 and 3 of the additive tower. At $q\ge2$, $W-P(N)=R+\{W\}$ and $P(N')+M\le W$ in all the tests used for $N'\le N$. For $N+1$ the argument may use the additive offset or stop already at $W$, whichever is lower. The absolute cutoff $W$ is less than $(p-1)b_q-2$ for $q\ge2$, since $(p-1)b_q-W=s-n-B/t$ and $B/t\le(3/4)s$ for large $p$. Also $W<ns-5$ for all $q\ge1$.

## 3. Taylor expansion of the multiplicative difference

Use the same successive Frobenius coordinates as in §2 of the additive tower. With $s_*$ the variable of the outgoing generator in the source chart and $z=s_*^{p-1}$, the multiplicative value on a leaf is a common formal unit $G(z)$ through order $ns-5$. This follows by the identical transverse-branch quotient argument there, now evaluating the modular-unit ratio giving $\beta$ at the quotient. The prime-to-$p$ marked ratio is a unit at the supersingular endpoint. There is a path with nonzero linear coefficient by the last-pair calculation in §1 of the multiplicative sphere relations and the comparison of the leading coefficient in §3 of [the second-field multiplicative calculation](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md). Equivalently the quotient deformation coordinate has order one in $z$, and the endpoint logarithmic derivative is nonzero on some sibling input. The same argument applies at every Frobenius twist of the special endpoint. The variations of the source parameter through $s_*+\beta s_*^p$ as in §2 of the additive tower give leading degree $i-1$ in $\beta$ for the coefficients $g_i$ of $\log G$ for $1\le i\le n/2$. Here the logarithm is only the ordinary truncated expansion to degrees below $p$ after division by the constant. The coefficient of highest degree is a nonzero multiple of $g_1\binom{p-1}{i-1}$, with $g_1$ fixed and nonzero on the chosen varying inputs. No characteristic-$p$ logarithm in unrestricted degree is required.

Let $\mathcal D,D_0$ be the invariant derivation and tangent pairing on the transverse branch. Define
$$
     H_1=\mathcal D G/G,\qquad H_b=\mathcal D^{b-1}H_1,\qquad
                             U_b=D_0^{-b}H_b\quad(b\ge1).                   \tag{4}
$$
For a multiplicative difference of degree $b<p$ along the terminal translation of parameter $y$, its first possible term after subtracting one is
$$
                               y^b H_b .
$$
Indeed expand in the added parameter first and take the logarithm of the ratio to its value at zero through degree $b$. For translation by the $i$-th multiple the coefficient of degree $l$ with $1\le l\le b$ is $i^l H_l/l!$ by the invariant Taylor formula of §3 of the coefficient test. The binomial weights of the $b$-th difference kill all lower terms and give the stated term. This is an integral calculation in these degrees. As earlier the scalar multiples can use the integer $i$ in the residue formula and the coefficients differing by multiples of $p$ do not affect the test.

At $q\ge2$ use $b=p-2$. All terms of degree at least $p-1$ have order at least $(p-1)b_q$, beyond (3), by the expansion of units at the identity, or the Laurent estimate of the coefficient test. The tangent pairing comparison now gives
$$
                y^b H_b=(\zeta-1)^b\ell_x(J)^b U_b
                                      \pmod{\text{orders }>W} .            \tag{5}
$$
The relative error in replacing $yD_0$ by $\ell_x(J)(\zeta-1)$ is at least $b_q-1$, and $y^bH_b$ has order at least $b b_q$, sufficient by §2. Products of two first changes have order at least $2(p-2)b_q>W$. Thus every remaining digit acts by ordinary additive summation of translates of (5), also on mixtures of adjacent powers. The common factor $(\zeta-1)^b$ can be removed as in (7) of the additive tower since the terminal increments and initial pairing identification are the same over each first subtree. At $q=1$ we instead keep the multiplicative expansion through degree $p-1$ for the final test in §5.

## 4. Carrying the logarithmic derivative to level two

There is a difference from the ordinary meromorphic series when the total number of derivatives is congruent to one. In fact
$$
                U_{b+p-1}=U_b \quad(b\ge2),\qquad U_p=U_1-U_1^p.           \tag{6}
$$
The first identity follows from $\mathcal D^p=D_0^{p-1}\mathcal D$ of §2 of the coefficient test, since $\mathcal D D_0=0$. For the second use
$$
           \mathcal D^p G/G=\mathcal D^{p-1}H_1+H_1^p .
$$
To verify this, successive differentiation gives the sum over partitions of a set of $p$ letters of the products of $\mathcal D^{i-1}H_1$ over blocks of size $i$. This follows inductively by adding a singleton or enlarging a block. Cyclically permuting the $p$ letters cancels all but the partition into singletons and the one-block partition in characteristic $p$. This proves the identity and (6).

For a positive number of derivatives $u$ write $r(u)$ for the positive representative modulo $p-1$ as in the additive tower. In the descent after the first digit we can use $U_{r(u)}$ for $r(u)\ge2$ and $U_p$ for $r(u)=1$, since the original first digit is $p-2>1$. The pole orders are uniformly bounded. Indeed $U_b$ for $1\le b\le p-1$ has weight at least $1-nb/(p-1)$ by the first term of the unit, and $U_p$ has weight at least $-2p/(p-1)=-1-n/(p-1)$. In particular the same lower bound $-1-nr(u)/(p-1)$ used in the additive tower applies, including for the exceptional residue.

The recursion of §§2–4 of the additive tower now applies from (5) onward, with the scalar exponent $u$ on $\ell_x(J)$ in place of $u+1$. In detail, the new series after removing the constant is evaluated at the next branch using its coefficientwise Frobenius twist and (6) of that paper. The comparison of consecutive parameters and the pole bounds are unchanged. For an additional digit $a_0$ the degree-$a_0$ invariant Taylor term uses
$$
                   \mathcal D^{a_0} U_u=D_0^{a_0} U_{u+a_0},
$$
by (4), so (7) of that paper holds with the adjusted scalar exponent and (6) here. All its Taylor errors are bounded by the same pole estimate. At the first digit the required precision after removing the common factor is exactly (9) there. The remaining digits agree with the suffix at index $q+2$ in that calculation. Hence the bounds on their sizes and on the reduced precisions in its §4 apply, including when the last digit is $0$ or $p-3$. This does not use the bound on nonfinal digits of that paper for the first digit $p-2$, which was treated separately in §§2–3 above.

For $q\ge2$ the final test is therefore on
$$
                   \sum_x c_x\ell_x(J)^u T^l U_u(s_x),
        \qquad u=\lfloor N'/p\rfloor,\quad l=N'\bmod p .                   \tag{7}
$$
Only the residue of $u$ matters in (7) with convention (6). The precision is $E_l+M$ for $E_l=n(pl-r(u+l))/(p-1)$, exactly as in the coefficient test. Common scalar factors and twists have been suppressed as before. The upper digits used in an adjacent mixed test agree.

## 5. The last coefficient calculation

We verify explicitly that the coefficient test gives the same rules on the unweighted moments for (7). In the last coordinate put $z=s_*^{p-1}$ as above. For $u+l$ of residue $r$, the leading Taylor term after replacing the reverse parameter by $D s_*^{p^2}$ is
$$
                     D^l s_*^{p^2l} D_0^l U_{u+l}.
$$
The single-column estimates and the treatment of the next Taylor degree are the same as in §3 of that test by the bounds in §4 above. In particular degree $l+1$, if needed, has additional shift $n$, or $2n$ when the next residue is one. Removing $D^l s_*^{(p-1)E_l}$ leaves for $r\ge2$ the series
$$
                        d_0(z^p)^{l-r} s_*^r H_r,\qquad
                                  D_0=s_*^p d_0(z^p).                     \tag{8}
$$
When $r=1$ the first term of $U_p=U_1-U_1^p$ gives (8) as well. The second term gives a pole at relative index $-1$ for some input since $g_1\ne0$ and $U_1$ starts in exponent $-2$ in $s_*$. Its subsequent relative indices can only be $-1+ip$ with $i\ge1$, because the powers in $U_1$ differ by multiples of $p-1$. The row with $r=1$ has $R=d-1<p-1$ and no earlier finite row. In using the argument to exclude an earlier row, the term at $r=1$ is displaced by $2n$ and is beyond the required precision.

For clarity write the ordinary logarithmic differential as
$$
                   s_*\partial_{s_*}G/G=\sum_{h\ge1} a_h z^h .
$$
For $p\nmid h$ put $g_h=a_h/((p-1)h)$ in the residue field. These agree with the previous $g_h$ for $h<p$. When the invariant derivatives in (8) act on that term of the logarithmic differential, they are exactly the same as the $r$ invariant derivatives of $g_h z^h$. In fact the first derivative of this monomial supplies its term in $H_1$, including the invariant multiplier. Thus formula (4) of the coefficient test holds through the indices $1,\ldots,p-2$. There is no term of index zero. At index $p-1$ the ordinary factor vanishes when $r=p-1$, as required there. A coefficient $a_p$ need not be obtained by differentiating a Laurent monomial, but the term of index $p$ is paired with $-1$ and its coefficient is immaterial for the ordinary vanishing test.

The test at $n+h$ for $p-r+1\le h\le n/2$ is unchanged as well. The ordinary index $n+h$ is prime to $p$, and that of a possible shift by $p$ from $d_0$ is $h+1$, also prime to $p$. Corrections from the invariant multiplier add at least $n$, so their source indices are at most $h$. Thus all terms in this test use the same derivative calculation as §4 of the coefficient test. Its highest power in the input variation still has nonzero coefficient since $g_h$ has degree $h-1$. Any term at index $p$ is immaterial here too: it cannot contribute at $n+h$ by the stated shifts, and in summing across lines the moment at $p$ is zero in the indicated support interval, with at most a shift to zero affordable there, as in §5 of that test.

Finally the angular factor from the initial power of $s_x$ is $(a'_x)^{n(pl-r)}$. Multiplying by $\ell_x(J)^u$ cancels it up to a common factor, since $pl-r+u$ is a multiple of $p-1$. The term at relative index $i$ therefore gives exactly the unweighted moment $M_i$. The correction estimates of §5 of the coefficient test use only the scalar exponent and the index, so they hold unchanged. In particular the new pole for residue one still has scalar exponent divisible by $p$ and no correction in the required range.

For $q=1$ we have $N=p-1$ and (3) requires the original multiplicative difference through orders $W< pn$. Use the same Taylor calculation directly at the final leaf, with $l=N'$ and no $u$ or $D_0$ factors. Through the required orders the product of the units minus one equals a sum of the invariant logarithmic derivatives of degrees $l,\dots,p-1$ with the finite-difference coefficients of §3. Indeed all omitted degree-$p$ terms have order at least $pn$ and products of two first changes already exceed the cutoff since $l\ge p-3$. The leading series is (8) with $r=l$, and the extra shift for degree $l+1$ when present is $n$. For $l=p-1$ the ordinary test is used only through $R=d+1<p-1$. For $l=p-2,p-3$ the extended test needs at most $3n/2$ past $ln$, so degrees beyond $l+1$ are harmless. This proves the same coefficient rules for the second sphere without requiring a further derivative at degree $p$.

## 6. Finishing the descent

All the row exclusions and all the sufficiency arguments in §§5–6 of the additive tower now apply with (2). Indeed $P(N')$ and its increments are the same functions of the numerical index, the coefficient tests have exactly the stated ordinary and extended ranges, and all the powers needed in a mixed test share the upper digits when there are any. At $N+1$ the increment from residue $p-1$ is $2n$ and otherwise at least $n$ with no pole, giving the automatic part. The relative cutoff at $N$ is $R+\{W\}$, giving $S$. At $N-1$ the previous residue is $r-1$ or $p-1$ and the cutoff is increased by $n$ or $2n$, giving exactly $I$. At $N-2$ when needed, the extended test already excludes every possible first nonzero moment. The next row cannot cancel the extended test for the same reason as in the additive tower: its ordinary tests end before the first index surviving in the leading row and its higher corrections do not reach the detecting weight.

The sphere permutation action before its bottom relation gives the same leading and next-row action, without the scalar frame factors. In particular first principal operations multiply the leading row by the same three multipliers spanning $1,r_x,r_x^{-1}$ after extending scalars. All the tested leading orders are below the bottom relation. This proves the exclusion of earlier powers by stability, and compatibility at every place since the shifts by $0,\pm1$ take $I$ into $S$. The constant relation subtracts one dimension from the automatic part and the independent root restores one, yielding the formula.
