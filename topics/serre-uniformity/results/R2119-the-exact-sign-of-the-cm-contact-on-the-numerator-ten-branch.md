# The exact sign of the third-power CM contact on the remaining numerator-ten branch

Status: proved in the stated branch. The remaining original exceptional coefficients are still not known to be bounded.

Let $E/\mathbf Q$ be non-CM and write $J=j(E)=A/H$ in lowest terms with $H>0$. Suppose
$$
 0<J<1728,\qquad A=10x^2,\qquad 3\nmid A.
$$
Let $p>37$, $p\equiv13\pmod {24}$, and suppose the original image on $E[p^h]$ belongs to the normalizer of a nonsplit Cartan. Put $B=1728H-A>0$. The [three rational CM contacts theorem](R2119-three-rational-cm-contacts-and-original-numerators-of-square-classes-five-and-ten.md) gives the actual quotient field
$$
                  K=\mathbf Q(\sqrt{-B}).
$$
We refine its four rational residue alternatives to the following two, at the same attained level:
$$
 \begin{array}{c|c}
 J\bmod3 & J\bmod p^h\\ \hline
 1&102400000/85337\\
 2&512000/2667.
 \end{array}                                                       \tag{1}
$$
The displayed denominator is a unit at any surviving $p$. In the first row $p$ is inert in $\mathbf Q(\sqrt{-11})$; in the second it is inert in $\mathbf Q(\sqrt{-2})$, as was already known. The new point is the absence of the independent negative sign in the CM unit comparison. Neither the dyadic bound used below nor the original four-value condition is counted as a new result here.

## 1. Original local inputs and a linear character

The cube-numerator theorem R15, since $p\equiv1\pmod3$, says that $A$ is an integer cube. In particular every $v_q(A)$ is divisible by three. The [complete dyadic table R2102](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) then gives
$$
      b=v_2(A)\ge15,\qquad b\equiv3\pmod6.                         \tag{2}
$$
Indeed $H$ is odd, the exponent $v_2(A)=1+2v_2(x)$ is odd, and the smaller positive multiples three in this parity are the excluded rows $3,9$ at $p\equiv1\pmod4$. In the high row the original curve has a good supersingular quadratic twist over $\mathbf Q_2$, of Frobenius trace zero; $K$ is unramified at 2. This last assertion follows also from scalar inertia on the original projective module.

At 3, $J$ is a unit, since no prime below $2p-1$ is a genuine pole. There is a good ordinary quadratic twist over $\mathbf Q_3$, whose trace is $\pm1$ if $J=1\bmod3$, and $\pm2$ if $J=2\bmod3$. The prime 3 splits in $K$.

Use the actual linear Cartan character
$$
 \lambda_h:G_K\longrightarrow(\mathbf Z_{p^2}/p^h)^\times
$$
rather than taking its twelfth power. We use the global reciprocity law on one actual principal idèle. A quadratic twist defined over $\mathbf Q_q$ makes no contribution to the product of the local factors above $q$ when the argument is a norm-one element of $K$: the product of its values is its value on the local norm to $\mathbf Q_q$, which is 1. This holds for split, inert and ramified $q$, including nonunit arguments. Thus any such local twist may be removed when evaluating this product. No assertion that $\lambda_h$ itself is globally unramified away from $p$ is made.

At the original $p$, both $J$ and $J-1728$ are units and their reductions are not the two special ordinary invariants. The curve has a good supersingular quadratic twist over $\mathbf Q_p$. The local finite-level formula (1) in [R2118, full-depth inertia and principal ideals](R2118-full-depth-inertia-and-principal-ideals.md) identifies its character with one of the two Lubin--Tate orientations on inertia; the residual correction for the original curve is the character of that $\mathbf Q_p$-quadratic twist. Consequently the $p$-local factor on a norm-one $p$-unit $v\in K^\times$ is
$$
                            v^{\pm1}\bmod p^h.                    \tag{3}
$$
The possible inverse depends on the single Cartan embedding and reciprocity convention. There is no extra sign in (3), because the correcting quadratic character evaluates the norm of $v$.

## 2. The same CM unit and its supporting integer

Put
$$
 s=-12288000,\qquad N=A-sH>0,\qquad
 t=2-\frac{s}{432}\frac{J-1728}{J-s},\qquad v+v^{-1}=t.             \tag{4}
$$
Then $v\in K$, $N_{K/\mathbf Q}v=1$, and
$$
 t-2=-\frac{s}{432}\frac{J-1728}{J-s},\qquad
 t+2=-\frac{s-1728}{432}\frac{J}{J-s}.                              \tag{5}
$$
The identities use
$$
 s=-2^{15}3\,5^3,\qquad
 s-1728=-2^6 3\,11^2 23^2.
$$
Since $p$ splits in the CM field $\mathbf Q(\sqrt{-3})$ of this singular modulus, the actual supersingular $J\bmod p$ is different from $s\bmod p$. Hence $v$ is a $p$-unit and (3) applies. Also $N$ is prime to 3 and
$$
              \chi_{-3}(N)=\chi_{-3}(A)=+1.                       \tag{6}
$$

For a rational $q$, let $C_q$ denote the product of $\lambda_h$ on the local reciprocity images of $v$ at all primes of $K$ over $q$. The target of this product is commutative. We shall prove the exact identity
$$
                      \prod_{q\ne3,p}C_q=1.                       \tag{7}
$$
This retains the actual scalar signs at the bad places; using only twelfth powers would lose precisely this information.

If $v$ is nonunit at a place above $q$, the two places over $q$ are split, and their valuations are $e,-e$. After removal of a local rational quadratic twist, the two Frobenius eigenvalues give the ratio to the power $e$, up to inversion. If the good geometric fibre is supersingular and $q\ge5$, that ratio is $-1$, since its rational Frobenius trace is zero. The same ratio is $-1$ at 2 by (2). If the fibre is the ordinary reduction of the CM invariant $s$, the CM order is split maximal at $p$; its two primitive idempotent lines on $E[p^h]$ are preserved by Frobenius. An element of the nonsplit linear Cartan preserving such a line is scalar. Thus this ordinary case contributes 1 at the full level, including collisions of its eigenvalues modulo $p$. These are the same local CM comparisons used in the three-contact theorem.

## 3. All odd places other than 3

Write $r_q=v_q(N)$. At $q\notin\{2,3,5,11,23\}$, any nonunit in (4) comes from $r_q>0$, with pole order $r_q$. The common geometric fibre is the reduction of $s$. The preceding ordinary/supersingular alternatives give
$$
                         C_q=\chi_{-3}(q)^{r_q}.                  \tag{8}
$$
Here a prime at which $J$ itself has a pole gives a unit $v$; its inertia on the attained level is a rational scalar quadratic character and contributes 1 after norm cancellation. At a positive zero contact, the divisibility $3\mid v_q(J)$ makes the prime-to-$q$ inertia scalar up to a rational quadratic twist, so unit arguments also contribute 1.

The other possible inertia occurs at a positive 1728-contact of odd order. Its geometric inertia has order four; restriction to the ramified quadratic field $K_q$ has order two. Away from $11,23$, (5) gives $v\equiv1$ at that place. The remaining quadratic tame character is trivial on these principal units. Thus (8) also accounts for places outside the divisor of $N$.

At $q=5$, $v_5(J)\ge3$, $H$ is a unit, and $r_5\ge3$. If $r_5=3$, $v$ is a unit. If $r_5>3$, its pole order at a split place is $r_5-3$, since $v_5(s/432)=3$ and $J-1728$ is a unit. The original inertia is scalar up to a rational quadratic twist, and its good fibre $j=0$ is supersingular in characteristic 5. Hence in both cases
$$
                              C_5=(-1)^{r_5-3}.                   \tag{9}
$$

At $q=11$ or $23$, put $a=v_q(B)=v_q(J-1728)$. Here $H$ and $s$ are units and $v_q(s-1728)=2$; $J$ is a unit whenever $a>0$. If $a=0$ and $J$ has a positive zero contact, its valuation is divisible by three, so a rational quadratic twist has good reduction and the unit argument contributes 1. Both primes are $3\bmod4$ and $2\bmod3$. The following cases include every possibility.

* If $a=0$, then $r_q=0$, $v$ is a unit and scalar inertia contributes 1.
* If $a=1$, then $r_q=1$. Equation (5) gives $t\equiv-2$ and $v\equiv-1$ in the residue field of the ramified $K_q$. Restriction of the original order-four inertia to $K_q$ is the nontrivial tame quadratic character. Its value on $-1$ is $(-1)^{(q-1)/2}=-1$. The norm-one argument has valuation zero at this nonsplit place, so this is its entire contribution.
* If $a>2$, then $r_q=2$ and $v\equiv1$. Any remaining tame quadratic inertia is therefore trivial on the argument.
* If $a=2$, then $r_q\ge2$. Inertia is scalar up to a rational quadratic twist. For $r_q=2$ the argument is a unit; for $r_q>2$ its pole order is $r_q-2$. The good geometric fibre is $j=1728$, supersingular at these two primes, giving the ratio $-1$.

Thus all four cases give exactly
$$
                   C_q=(-1)^{r_q}=\chi_{-3}(q)^{r_q}
                       \quad(q=11,23).                           \tag{10}
$$
In particular the ramified unit $-1$ in the second case cannot be omitted. It supplies the contact sign which an unramified ideal-only computation would miss.

## 4. The place 2 and the sign cancellation

Let $r=v_2(N)$. From (2) and $v_2(s)=15$, one has $r=15$ if $b>15$, while $r\ge16$ if $b=15$. Equation (5) gives
$$
                          v_2(t-2)=17-r.                          \tag{11}
$$
The possibility $r=16$ is excluded by the already proved unramifiedness of $K$ at 2. Indeed then $t-2$ has valuation one, so $t\in4\mathbf Z_2$; the square class of $t^2-4$ is the class of $(t/2)^2-1\equiv3\bmod4$, which defines a ramified quadratic extension. This is the discriminant field $K$, a contradiction.

If $r=15$ or $17$, $v$ is a unit, so its local contribution after removing the rational good quadratic twist is 1. If $r>17$, the trace has valuation $17-r<0$, and the opposite valuations of its two roots have absolute value $r-17$. The good quadratic twist has trace zero by (2). Therefore in every allowed case
$$
                            C_2=(-1)^{r-17}.                      \tag{12}
$$
The exponent $r-17$ in the unit case $r=15$ is negative and even; it simply records the same sign 1.

Multiplying (8)--(12), and using $\chi_{-3}(2)=\chi_{-3}(5)=-1$, gives
$$
 \prod_{q\ne3,p}C_q
   =(-1)^{-17-3}\prod_{q\ne3,p}\chi_{-3}(q)^{r_q}
   =\chi_{-3}(N)=1.
$$
The prime $p$ does not divide $N$, and neither does 3. This proves (7). The two fixed offsets at 2 and 5 cancel. All displayed products refer to the divisor and local units of the same original element $v$.

## 5. The remaining ordinary 3-factor

At 3, (4) has trace valuation $-2$. Let $\pi,\bar\pi$ be the roots of
$$
                           X^2-a_3X+3
$$
for the good ordinary quadratic twist, and set $\gamma=\pi/\bar\pi$. The two places over 3 have opposite valuations of absolute value two, so
$$
                               C_3=\gamma^{\pm2}.
$$
Global reciprocity, (3) and (7) now give
$$
                                v=\gamma^{\pm2}\bmod p^h.         \tag{13}
$$
Changing the orientation only inverts the element. In particular it cannot introduce an independent minus sign. Taking traces in (13),
$$
 t=\left(\frac{a_3^2-6}{3}\right)^2-2
     =\begin{cases}7/9,&a_3=\pm1,\\ -14/9,&a_3=\pm2.\end{cases}
                                                                  \tag{14}
$$
The negative sign in the second numerical trace is part of the value of $\gamma^2+\gamma^{-2}$, not an ambiguity.

Finally solve (4):
$$
                      J=\frac{432s(t+2)}{s+432(t-2)}.
$$
Substituting the two values in (14) gives exactly (1). If the displayed denominator vanished modulo a surviving $p$, the numerator would also vanish, forcing $p\mid s(s-1728)$; every prime divisor of that integer is at most 23. Thus the rational residues are valid at the whole attained level.

The same supersingularity condition on these fixed non-CM rational invariants remains necessary. This exact-sign refinement removes two alternatives, but it does not prove finiteness of the residual prime set or an absolute bound across all original curves.


## Verification record

Root and the global worker independently read the complete 11609-character source (Git blob ae08f5458578bc1319591c33b8960c3864f2da10). Root also checked the required high dyadic row in R2102 and the full-depth local formula in R2118. The checks retain the ramified local unit at 11 and 23, the two offsets at 2 and 5, the actual rational quadratic twists, and the two exact traces at 3. The formal text clarifies the possible zero contact at 11 or 23 in the case a=0. The pre-existing lower bound on the dyadic valuation is an input, not a new assertion of this result.
