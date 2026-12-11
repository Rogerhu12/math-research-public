# Exact additive descent throughout the noncyclic higher tower

Assume the noncyclic second local projective field, and use [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md), [the meromorphic criterion](R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference.md), and [the last coefficient test](R2119-the-last-coefficient-test-for-the-iterated-additive-descent.md). Take $m\ge3$, $q=m-2$, $a=p^q$, $n=p+1$, $d=n-j$, with $p$ sufficiently large independently of $m$. The integer $q$ here indexes the level. The finite condition is for the isogeny with kernel $C$ in the high additive test. Write $T=\tau-1$ for the axis operator and $\Delta=T^a$. We work per simple sibling multiplicity. Choose one leaf above each initial line $x$, with second vertex chosen compatibly as in the last coefficient test, and denote the rooted derivative there by $\lambda_x$. Use the same moments $M_h$ as in that test, with indices modulo $n$. For an interval $[b,n-b]$ use the empty set if $b>n/2$.

Put
$$
 \begin{split}
 W&=(d-1)a+\frac{(jp+d)a}{p^3-1}
                    -\frac{j+dp^2}{p^2a^2(p^3-1)},\\
 L&=\lfloor W/n\rfloor,\qquad N=L-\lfloor L/p\rfloor,\qquad k=N-a/p,\\
 r&=L\bmod p,\qquad R=\lfloor W\rfloor-nL,\qquad h=\min(R,p-r).
 \end{split}                                                               \tag{1}
$$
The following table gives the two residual indices and an interval $I$.
$$
\begin{array}{c|ccc}
 q\bmod6&r&R&I\\ \hline
 1&d-2&j+1&[j+3,n-j-3]\\
 2&j&p&\varnothing\\
 3&p-1&d+1&[d+2,n-d-2]\\
 4&d&j-1&[j+1,n-j-1]\\
 5&j-1&1&[d+2,n-d-2]\\
 0&1&d-1&\varnothing
\end{array}                                                               \tag{2}
$$

**Theorem.** The entire finite additive subspace of $B_m$ contains $\Delta T^{k+1}B_m$. Modulo this automatic part it is exactly
$$
               \Delta T^{k-1}\sum_x c_x\lambda_x+
               \Delta T^k\sum_x c'_x\lambda_x ,
$$
where the support of $M_i(c)$ lies in $I$ and the support of $M_i(c')$ lies in
$$
                            S=\{0\}\cup[h+1,n-h-1].
$$
Its dimension is therefore
$$
                         n(pa-a-k-1)+|I|+|S|.                              \tag{3}
$$
These are simultaneous tests at every place over $p$ and on all the required sibling inputs. The away-from-$p$ and Weil–Châtelet conclusions of the high additive test apply. At $q=1$ the formula agrees with [the third-sphere powers](R2119-the-last-two-critical-powers-for-the-third-additive-sphere.md) and [the small-jump theorem](R2119-exact-third-sphere-additive-descent-at-the-small-transverse-jump.md).

## 1. The numerical cutoff

Let $H=L_{m-1}$ in the notation of the meromorphic criterion and put $t'=a^2$, $B'=(j+dp^2)(a^3-1)/(p^3-1)$. The terminal axis operator on $H$ is $T^{a/p}$ with jump $B'$. On the meromorphic sums $A$ of that criterion the differential test is equivalent to
$$
                             v_H(T^{a/p}A)/t'>W.                          \tag{4}
$$
Indeed the differential bound there, increased by $B'$ and divided by $t'$, is
$$
                   (d-1)a+ja/p^2+B'/(p^2t')=W.
$$
The sums have poles of order at most $t'$. In the terminal difference, exponents divisible by $p$ contribute only at orders at least $-t'+\min(pB',B'+v_H(p))>Wt'$ for all sufficiently large $p$. For example $pB'/t'\ge da$, by retaining the last geometric term of $B'$, whereas $W<(d-1/2)a$. Exponents prime to $p$ contribute with exact shift $B'$ as in §1 of the third-sphere powers. This proves (4). Thus in testing $\Delta T^{k'}$ on an individual column, or on a row, the power of $T$ applied to the meromorphic values is $N'=a/p+k'$. All of $\Delta^2 B_m$ is finite by the high additive test.

For clarity we verify the table and the properties of the last digit used below. With $A_q=\lfloor W\rfloor$ one has
$$
        A_q=(d-1)p^q+(jp+d)\sum_{i=1}^{\lfloor q/3\rfloor}p^{q-3i}
                                    +j\,\mathbf1_{q\equiv2\bmod3}.
$$
Indeed the positive fractional tail in each of the three cases is strictly between zero and one even after the last subtraction in (1). For $q\equiv0,1,2$ respectively the unsubtracted tails are $(jp+d)/(p^3-1)$, $p(jp+d)/(p^3-1)$ and $(dp^2+j)/(p^3-1)$. Reducing $A_q$ modulo $n$ and modulo $p$ gives $R$ and then $r\equiv A_q-R\bmod p$, proving (2) for the two numerical columns. In particular $1\le r\le p-1$. The last digit $l=N\bmod p$ for the six rows respectively is
$$
       d-3+\mathbf1_{q=1},\quad (2j+1)\bmod p,\quad
       d-2,\quad d+1,\quad (2j-2)\bmod p,\quad d+1 .
$$
This follows from $N\equiv 2r-(A_q-r-R)/p\bmod p$. Apart from row two at the middle jump, where $l=0$, these digits lie in $[3,p-3]$. Equality $l=p-3$ occurs only in row five at the middle jump. Also $2<k<a-a/p-2$ by (1) for large $p$.

Define for $b\ge0$ the integer $r(b)$ by $r(0)=0$ and otherwise the representative of $b\bmod(p-1)$ in $1,\ldots,p-1$. For $b>0$ put
$$
             P(b)=\frac{n(pb-r(b))}{p-1}
                 =n\left(b+\lfloor(b-1)/(p-1)\rfloor\right).
$$
Then $P(N)=nL$ and $r(N)=r$. The increments of $P$ are $n$ except for $2n$ immediately after residue $p-1$.

## 2. A compatible family of series

At step $i$ use branches at level $i+1$ for $1\le i\le q$. Their single-field normalized valuation $v_i$ has $e_i=v_i(p)=np^i$. Extend it without rescaling to the algebraic closure, so $v_i=pv_{i-1}$. The outgoing point $s$ on the curve at level $i$ is written in scalar parameter, with $v_i(s)=1/(p-1)$ and $z=s^{p-1}$. For $i=1$ use the universal parameter in §1 of the last coefficient test.

Choose the higher deformation charts and coordinates recursively so that the special dual at each step gives the relative Frobenius in the chosen coordinates, with the lower universal family the Frobenius twist of the upper family in characteristic $p$. This is possible over a perfect residue field by taking the inverse twist, using the special dual isomorphism to identify the marked special curves. A prime-to-$p$ marking can always be transported by these isogenies. On actual consecutive generators $s$ and $w$ one then has
$$
                       s^p=w+O_{v_i}(e_i-p) \quad(i\ge2).                  \tag{5}
$$
Indeed the derivative of that dual has order $e_i-p$ by the noncanonical Hasse calculation in §1 of the high additive test. Modulo this order its factorization through Frobenius identifies the lower curve with the twist. The isomorphism is the one prescribed at the special fiber by rigidity on the fine chart. The deformation parameters on the identified models agree in this precision, giving (5) in the prescribed universal coordinates. This uses compatible coordinates on the full deformation charts, beyond the constant-curve precision of the high additive test.

At the top, the meromorphic value $R(X_u)$ at level $q+1$ equals a common Laurent series $F(z)$ of pole order at most one modulo orders at least $e_q-5$. Namely the source deformation parameter is given on the transverse branch by an invertible series in $z^p$ through order $e_q-p/(p-1)$ as in (2) of the meromorphic criterion. The quotient by the transverse point gives a series in $z$ on this branch by the subgroup divisor construction of §2 of the small-jump theorem. The quotient deformation parameter has order one by Hasse. Substitution in the simple pole costs at most two further orders. In this construction one may perform the auxiliary path after the $p$-isogenies by commutativity of the quotient squares.

The coefficients of $F$ have the input variations in the last coefficient test, also after any number of common Frobenius twists. We recall why. In the source parameter after a fixed auxiliary path, through exponents $-1\le h\le n/2$ the coefficients are common multiples of $f_{h+1}^p$ as in (5) of the third-sphere powers. The proof there applies with the same precisions: the next transverse variable raised to $p$ agrees with the source variable modulo source order at least $p$, the next deformation starts at order $p$ in its own field, and its tangent pairing has the form $s^p$ times a unit in $z^p$. The special input variations at this level are those in §§1 and 3 of the high additive test, by successive dual Frobenius. They replace the scalar source parameter by $s+\beta s^p$ through degrees below $p^2$ for $\beta\in\mathbf F_{p^2}$, after a fixed choice of scale. Thus the pole supplies a constant leading coefficient and the first positive term with $f_2\ne0$ supplies degree exactly $h-1$ in $\beta$ at each positive $h\le n/2$, by the binomial calculation of §2 of the small-jump theorem. Passing to our fixed source coordinate makes an invertible change independent of $\beta$, preserving those leading degrees. A common Frobenius twist just permutes the input parameter and twists the coefficients.

For each step let $F_i$ be the series at the top with its coefficients raised to $p^{q-i}$. In the notation of the last coefficient test put
$$
                       V_{i,u}=D_0^{-u}\mathcal D^u F_i .
$$
Here $D_0,\mathcal D$ are taken on the corresponding transverse branch. By (2) of that test we can always use $0\le u\le p-1$, with reduction $u\mapsto r(u)$ when necessary. In particular the lower bound on the order is $-nu/(p-1)-1\ge-n-1$. Since the branches, pairing and differential are compatible with the chosen twists, (5) gives
$$
            V_{i,u}(s)^p=V_{i-1,u}(w)
                    \pmod{\text{orders }\ge e_{i-1}-n-4\text{ in }v_{i-1}}.
                                                                            \tag{6}
$$
For detail, the mixed terms in a $p$-th power cost at least $e_i-p(n+1)$ in $v_i$, as do changes of coefficient lifts. Substitution of $w$ for $s^p$ in a Laurent series loses at most $p(n+1)+p/(p-1)$ beyond the loss $p$ in (5). Dividing the resulting orders by $p$ proves (6). This also holds for sums of such values on different branches and their $\mathbf F_p$-linear combinations. A power of $T$ in (6) acts simply by summing translates, and its action on the lower ancestors is the induced one.

## 3. Removing the high digits

We test $N'=N+1,N,N-1,N-2$, omitting the last two when $l=0$. For $N+1$ it suffices to test through relative weight zero from $P(N+1)$, and only through $2-n$ when $l=p-3$ since then $R=1$. For $N$ use relative weight $R+\{W\}$ from $P(N)$. For $N-1,N-2$ we need at most $3n/2$ from their respective $P$ values. Denote these precision offsets by $M$, using the smaller cutoff when $W$ requires less. The same calculations work on sums of adjacent powers through the smaller required absolute cutoff.

At step $i\ge2$ write the remaining power as $b p^{i-1}+c$, $0\le b<p$, $0\le c<p^{i-1}$. Suppose the current expression on a leaf over $x$ is $V_{i,u}$ with scalar factor $\ell_x(J)^{u+1}$, starting at $u=0$. Its current required precision after including the remaining power is
$$
                    \frac{n(p(b p^{i-1}+c)-r_f)}{p-1}+M,\qquad
                    r_f=r(N').
$$
The operator $T^{p^{i-1}}$ translates by the reverse point with parameter $y$ of order $b_i+1/(p-1)$, where $b_i=n(p^i-1)/(p-1)$. After applying the digit $b$, the expression on the leaf, with its scalar factor, may be replaced by
$$
             (\zeta-1)^b\ell_x(J)^{u'+1} V_{i,u'}(s),
                                \qquad u'=r(u+b).                          \tag{7}
$$
We normalize $\zeta$ as in the meromorphic criterion. For $b=0$ this makes no change. For $b>0$ the invariant Taylor expansion of §3 of the last coefficient test gives the degree $b$ term $y^b\mathcal D^b V_{i,u}$, with error of order at least
$$
                           (b+1)b_i-nu/(p-1)-2 .                            \tag{8}
$$
Indeed higher powers cost at least $(b+1)b_i$ before the pole, and the coefficients in the lower powers vanish modulo $p$. The coefficient comparison with the branch holds through order $e_i-p/(p-1)$ before the pole, by the transverse equation. The same Taylor expansion of the pairing as in (3) of the meromorphic criterion gives
$$
            yD_0(s)=\ell_x(J)(\zeta-1)(1+O_{v_i}(b_i-1)).
$$
Here the pairing is of the chosen generator with the image of $JP_x$, and $v_i(\zeta-1)=np^i/(p-1)$. Thus the replacement in the leading term still satisfies (8). Since $D_0$ has zero derivative, identity (2) of the last coefficient test and Fermat's theorem give exactly (7). For precision bounds on the coefficient comparisons one can simply use the separate lower bound $e_i-n-4$ if (8) is larger. No $T^c$ decreases an error bound.

Remove the common multiplier in (7) and take $p$-th powers using (6). The new precision in $v_{i-1}$ is exactly
$$
                              Z=\frac{n(pc-r_f)}{p-1}+M ,                  \tag{9}
$$
since taking $p$-th powers from $v_i$ to $v_{i-1}$ preserves the numerical order. This proves the recursive rule once the precisions are checked. Notice $r_f=r(u'+c)$ because $p\equiv1\bmod(p-1)$. At $i=1$ the remaining test is precisely the coefficient test on
$$
                  \sum_x c_x\ell_x(J)^{u+1} T^{l'} V_{1,u}(s_x),
                       \qquad l'=N'\bmod p,\quad u=r(\lfloor N'/p\rfloor),
                                                                            \tag{10}
$$
with cutoff $E_{l'}+M$ in its notation. The formula for $u$ follows by summing the removed digits modulo $p-1$, keeping zero only for the empty or all-zero prefix. All powers in each mixed test have the same upper digits, so the common multipliers removed in (7) really are common to the entire sum.

## 4. Uniform precision checks

First, every digit except possibly the last in the powers being tested is at most $p-3$. To see this, define
$$
       X_q=\frac{p-1}{pn}\left(d-1+\frac{jp+d}{p^3-1}\right)p^q .
$$
Writing $\epsilon_q=(j+dp^2)/(p^2a^2(p^3-1))$ gives
$$
              X_q-N=\big((p-1)(R+\{W\}+\epsilon_q)/n-r\big)/p ,
$$
of absolute value below one. The same formulas with subscript $t$ apply to every $1\le t<q$. A prefix of $N$ of length $t$ is the integer part of $X_t+(N-X_q)/p^{q-t}$, hence differs from $N_t$ by at most two. The last-digit list of §1 gives the bound unless the prefix index $t$ is in row two or five at the middle jump. In row two at that jump $X_t-N_t$ is between $1/3$ and $2/3$, so the prefix equals $N_t$. In row five it lies between $-2/3$ and $-1/3$, so the prefix equals $N_t-1$. This proves the digit bound. The adjacent powers in use have unchanged proper prefixes.

Consequently at any step with $i\ge2$ the remaining power is at most $(p-2)p^{i-1}$, so even with offset $3n/2$ the required precision is below $e_i-n-4$ for large $p$. This also gives $Z<e_{i-1}-n-4$ when $i\ge3$. At $i=2$ use the last digit $c$. If $c\le p-4$ then $e_1-Z\ge 3np/(p-1)-3n/2$. If $c=p-3$ then $M\le2$ by the digit list and (2), giving $e_1-Z\ge2np/(p-1)-2$. For $c=p-2$ we have $M\le2-n$ and $e_1-Z\ge np/(p-1)+n-2$. All suffice for (6).

Finally the excess of (8) over the current cutoff is
$$
                \frac{n}{p-1}\big(p(p^{i-1}-c)-1-b+r_f-u\big)-2-M .
$$
This is positive if $p^{i-1}-c\ge4$, even with $M=3n/2$, since $b,u\le p-1$ and $r_f\ge1$. For differences three and two the last digit is $p-3$ or $p-2$, respectively, so use $M\le2$ and $M\le2-n$ as above. This proves all the required precisions without an error depending on the number of steps.

## 5. The final rows

At $N+1$ the effective order has advanced by $n$ or $2n$. When the new residue equals one the advance is $2n$, so even the possible relative term of order $-1$ lies past $W$. Otherwise the minimum relative order is at least one. Thus the whole row at $N+1$ passes (4). In the one case with required offset $2-n$ we have $R=1$, so this offset is indeed sufficient. Stability gives all later powers, and the conclusion holds under transport since the filtration is invariant as in §4 of the high additive test.

At $N$ the relative cutoff is $R+\{W\}$. The last coefficient test gives precisely $S$. The pair of indices $\pm1$ is required in every case. Consequently any earlier finite leading row has zero moment at index zero and is supported only at indices whose shifts by $0,\pm1$ lie in the next allowed support. This is §4 of the third-sphere powers, by applying the full first principal group to a finite vector. If $S=\{0\}$ no earlier row is possible. This includes the case $l=0$, so the omitted numerical tests are unnecessary.

We spell out how to handle a possible next row when testing an earlier leading row. Let $N_0$ be its numerical index, either $N-1$ or $N-2$, and write $r_0=r(N_0)$. In the cases needing this test $r_0\ge2$. Through relative weight $3n/2$ from $P(N_0)$, terms at $N_0+2$ and higher are absent by the increments of $P$ and the lower bounds in the last coefficient test. For this last assertion one needs to consider only $N-2$ through $N+1$, since all terms at $N+1$ or higher have already passed. The next row at $N_0+1$ begins at displacement $n$ or $2n$. In the latter case it is harmless even with relative pole $-1$. In the former case its residue is $r_0+1$ and it has no pole term.

In particular the leading row first has to pass the ordinary tests at $1\le h_0\le \min(p-r_0,n/2)$ whenever the relative cutoff is at least $n$. This is always the case at the earlier rows considered. Since its zero moment vanishes as well, its support is reduced to
$$
                      [p-r_0+1,n-(p-r_0+1)].
$$
If nonempty, take its first nonzero positive moment $h_0$. It is detected at $n+h_0$ by the last part of the coefficient test, if that weight is required. When the next row is displaced by $n$, it cannot cancel this test. Its ordinary coefficients only test positive moments through $p-r_0-1<h_0$. Any first nonzero such moment would be detected strictly earlier than $n+h_0$, where the leading row has no contribution. After they vanish the entire next row contributes nothing through $n+h_0$ by the ordinary test applied through its relative index $h_0\le n/2$. These arguments also show sufficiency for a pure leading row when the cutoff stops strictly before $n+h_0$, using the fractional precision of the last coefficient test.

Apply this to $N_0=N-1$. In rows one and four of (2) one has $R=p-r$, $r_0=r-1$, and the cutoff is $n+R+\{W\}$. Thus the ordinary tests and the zero moment restriction leave the interval beginning at $R+2$, which suffices because $n+R+2$ is past the cutoff. In row two, the cutoff $n+p+\{W\}$ detects every remaining moment. In row three the ordinary tests cover indices one and two and the extended tests cover the remaining indices through $d+1$ or through $n/2$ if smaller. This leaves precisely the indicated interval. In row five the ordinary tests already cover the indices through $d+1$ or $n/2$, and the cutoff $n+1+\{W\}$ requires no further moment. In the last row $r_0=p-1$ and the cutoff is $2n+d-1+\{W\}$, detecting every remaining moment. This proves the column $I$ of (2).

If $I$ is nonempty we still must consider $N_0=N-2$. These cases have $r_0\ge2$ and cutoff at least $2n$, so the preceding argument detects every possible remaining moment. Hence no earlier row is possible by applying powers of $T$. This proves the local row calculation and the exclusion of earlier leading terms for simultaneous finiteness.

## 6. Transport and dimension

The pure rows just obtained pass simultaneously. The upper one uses only the action on the graded piece, exactly as in §4 of the third-sphere powers. For the lower one we need the action through one additional power of $T$. A lift of a residual normalizer element acts on second leaves by Teichmüller multiplication and possibly conjugation, followed by the first principal operation. For the compatible leaves of the theorem the latter shifts the exponent by $\ell_x(A_0)/\ell_x(J)$ for its leading matrix $A_0$. A change of leaf above the same second vertex affects only terms at least $p$ powers later. Likewise conjugating the axis replaces $\tau$ by $\tau^{\pm1}$ up to a second principal element. Such an element minus one lies in augmentation degree at least $p$ by §4 of the high additive test, so its effect is beyond the one extra power. Inverting the axis itself adds only a common multiple of the row at that extra power. These assertions apply to the complete exponent $a+k-1$ of $T$ in $B_m$.

Thus the only changes of support from the lower row to the next are by $0,\pm1$, just as in §5 of the small-jump theorem. They take $I$ into $S$ in every row of (2). Conjugation of moment indices preserves both sets, and auxiliary transport preserves the full set of input tests. Therefore the lower row is simultaneously finite, so it can be subtracted when determining the next row. The same reasoning proves independence of the compatible identification at the second level. Finally the high additive test already confines the finite space to $\Delta B_m$. Each of the $n$ rooted blocks has length $pa$ and the moments form an invertible Fourier matrix up to diagonal units, with indices paired by Frobenius. This gives (3).
