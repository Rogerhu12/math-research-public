# R1081：双惰Heegner全p幂层的两次整除

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

将[原p²层第二除法](R1081-cm137-double-inert-integral-second-division.md)提升到每个p^a系数精度和实际conductor p^(a+1)层。q在下文标记研究p的整个方向，辅助t、u、v仍是双惰素数。所有完整迹与旧Artin保留；末段另证唯一零迹除法点相容。

Retain the exact Heegner setup for $E:y^2=x^3-137^2x$ and $K=\mathbb Q(\sqrt{-7})$. Suppose $p\equiv3\bmod4$ is sufficiently large and the usual full $\Sha(E/\mathbb Q)[p^\infty]$ is infinite. For every $a\ge1$, let $m=p^a$, let $L_a/K$ be the full cyclic $p$-part of the ring-class field of conductor $p^{a+1}$, and let $P^{(a)}$ be the complete complementary trace of $\phi(x_{p^{a+1}})$ into $E(L_a)^\wedge_p$. Set $C=\operatorname{Gal}(L_a/K)$, $X=\sigma-1$ and $N=\sum_{\sigma'\in C}\sigma'$. Then
$$
 P^{(a)}\in X^2\ker\big(N:E(L_a)^\wedge_p\longrightarrow E(L_a)^\wedge_p\big).
 \tag{1}
$$
The two divisions take place at full coefficient precision $p^a$. All points and trace operations below retain their original ring-class multiplicities.

For each face add auxiliary primes inert in both $K$ and $\mathbb Q(i)$, with rational Frobenius on $E[m]$ equal to a conjugation $c_E$; their ring groups are projected to order $m$ and their entire complements traced. Write $P_S$ for the old faces, $P_{qS}$ when the conductor-$p^{a+1}$ direction is included. Write $\epsilon=(-7/p)$. The first descending step traces to the Hecke eigenvalue $a_p=0$ minus the horizontal ideal actions on the other ring-class coordinates. Its contribution is the integral operator $-(s+\bar s)$ on the other coordinates in the split case, where $s,\bar s$ are the Artin symbols of the two horizontal ideals and inverse to each other. In the inert case it is zero. At the second step full trace is $-(p-\epsilon)P_S$. For each step from conductor $p^{k}$ to $p^{k+1}$ with $k\ge1$, the full trace to the preceding field is $-P_{p^{k-1}S}$ embedded there, by the unique back edge and $a_p=0$. Thus to trace to the old field, for $k\ge2$ the scalar multiplier from two steps is $-p$, except at the first two steps just specified. Consequently
$$
 NP_{qS}=L P_S,\qquad
 L=\begin{cases}
 (-p)^{(a-1)/2}[-(p-\epsilon)] & a \text{ odd},\\
 0 & a \text{ even and }\epsilon=-1,\\
 (-p)^{a/2}[-(s+s^{-1})] & a \text{ even and }\epsilon=1.
 \end{cases}
 \tag{2}
$$
Here $s$ lies in the product of old groups at that face and is compatible under projection to subfaces. In particular $NP^{(a)}=0$ since the fixed conductor-one point has been killed. For all $t$ the other norm is $N_tP_{St}=0$ exactly. At primes over $t$, the genuine reduction is $\bar P_{St}=\frac{t+1}{m} F_t\bar P_S$ because all $t+1$ descending lines reduce to relative Frobenius with the full marked level. The old fields split over $t$ since $(t)$ is principal by a rational generator. These statements include all old derivative operators before reduction.

Here is the integral supply of strict dual tests. The rational usual $\mathbb Q_p$-Selmer space has dimension at least four by rank at least two, infinitude of the divisible part of $\Sha$, and $p$-parity. Its subspace with zero localization at $p$ has dimension at least three. In $H^1(\mathbb Q,T_pE)$ take the inverse image of this subspace inside the integral Bloch–Kato Selmer lattice. It is free of rank at least three and saturated: the rational local conditions are subspaces and the residual representation has no global invariants. For sufficiently large $p$ the completed local points at $p$ and their full cohomology have no $p$-torsion (good supersingular reduction with $a_p=0$); hence the lattice localizes to zero integrally at $p$. At all good places away from $p$ the finite local condition for this lattice is unramified. One may use the preimage of the rational finite local condition there: inertia acting trivially, its $H^1$ is torsion-free in the relevant pro-$p$ quotient. At the fixed bad primes the local group with coefficients $E[m]$ is zero for all $a$ once $p$ is sufficiently large. This follows from potential good additive reduction with finite inertia and no characteristic-zero inertia invariants, followed by induction on $a$. The image of the strict lattice modulo $p$ injects into $H^1(\mathbb Q,E[p])$ by saturation and the long exact sequence. Restrict it to $K$ with positive sign.

At any preexisting auxiliary inert prime a positive test in this lattice has unramified evaluation at $\operatorname{Fr}_{t^2}$ in a single cyclic direct summand of $E[m]$. Indeed $\bar F_t=c_E$ on $E[m]$, $\bar F_t^2=1$, and the value of a rational unramified cocycle on $\operatorname{Fr}_t^2$ is $(1+c_E)$ times its value at $\operatorname{Fr}_t$. For at most two such primes we can keep a primitive integral test with both evaluations zero modulo $m$. Choose a basis of the strict lattice and lift each evaluation row from $\mathbb Z/m$ to an integral row over $\mathbb Z_p$. The kernel of at most two such integral rows in rank at least three is a saturated positive-rank free submodule, so it contains a vector primitive in the strict lattice.

The CM image over $K$ on $E[m]$ contains the central scalar $-I$. Indeed $K$ is disjoint from $\mathbb Q(E[m])$ since $7$ ramifies in $K$ and $E$ has good reduction at $7$. At the unramified CM prime above $p$ good CM formal-group reciprocity gives the full local-unit action at level $m$, up to an unramified twist on Frobenius, hence includes $-I$. The residual group has order prime to $p$ and the residual representation is absolutely irreducible with endomorphisms $\mathbb F_p$. Enlarge $K(E[m])$ by all old packet fields. Their compositum over $K$ is an abelian $p$-group. The pair $(-I,1)$ exists on the compositum: $-I$ has order two, hence acts trivially on the intersection, whose degree is a power of the odd prime $p$. This pair is central and kills $H^1$ of the finite quotient with residual coefficients by the central-element lemma.

Given a nonzero signed class $b\in H^1(K,E[m])$, write it as the injection of a class $b'\in H^1(K,E[p^{a-i}])$ for some $0\le i<a$ whose residual image is nonzero. Indeed the kernel of reduction in $H^1$ is the image from $pE[m]$, and the injections from smaller modules are injective on $H^1$ since the quotient has no global invariants. Iterate while the reduction vanishes; the induced sign is preserved. On the compositum just specified, the joint evaluations of the nonzero residual class of $b'$ and a primitive strict class of opposite sign can be chosen arbitrarily in $E[p]^2$. Their restrictions are independent by the central element and opposite signs, the image is stable with action through the prime-to-$p$ residual group, and Schur's lemma gives the full direct sum. Prescribe a rational Frobenius lifting $ch$, where $h$ fixes that compositum and has the desired Kummer translations. Squaring gives on a signed residual class its evaluation $(1\pm c_E)b'(h)$. The rational Frobenius thus has the required $c_E$ on all of $E[m]$, both inert conditions, nonzero residual evaluations in the two opposite lines, and the prescribed splitting in the old fields over $K_t$. The evaluation of the original $b$ is divisible by exactly $p^i$ in the appropriate cyclic $m$-line. Its Weil pairing with the primitive opposite evaluation is nonzero modulo $m$. Chebotarev can avoid any finite set of previously chosen primes.

Use $D_t=\sum_{j=0}^{m-1}j\sigma_t^j$ and $X_tD_t=m-N_t$. The upper Mordell–Weil lattices are torsion-free at $p$: the $p$-group packet fields are disjoint from the residual field over $K$, and $E[p]$ has no invariants there. Kummer descent of an invariant point modulo $m$ is therefore unique. For its explicitly descended cocycle use $gQ-Q-(gS-S)/m$ when $mQ=S$. Since good reduction at $t$ identifies $m$-torsion and $F_t^2=[-t]$, the exact two local formulas yield
$$
 b_{St}(\tau)=F_t b_S(\operatorname{Fr}_{t^2})\quad\text{in }E[m].
 \tag{3}
$$
In this equation $b_S$ denotes the descended class of $D_SP_S$ when defined, and $\tau$ maps to $\sigma_t$. The two values before applying $F_t$ have the actual common multiplier $-(t+1)/m$; no valuation assumption on this integer is required. For a sum of order-$m$ ring derivatives the sign remains $(-1)^{|S|+1}$ since $cD_tc^{-1}\equiv-D_t\bmod m$ and the original oriented Artin translate acts trivially after descent.

All old $b_{tu}$ vanish modulo $m$. If there is a nonzero one, take a primitive strict positive test vanishing at both $t,u$ modulo $m$. Use a third detecting $v$ as above. Equation (3) makes the singular value of $b_{tuv}$ pair nontrivially with that test at $v$, with zero contribution everywhere else. This contradicts global reciprocity. The same equation then gives $b_t=0$ for every old $t$. From (2), the mixed $b_q,b_{qt},b_{qtu}$ descend: the old derivatives being zero implies the old points to which $L$ is applied are divisible by $m$ in the actual old lattices. The inert auxiliary norms remain zero. A nonzero $b_{qt}^-$ pairs at a new $u$ against a primitive positive strict test killing $t$, using $b_{qtu}$. Thus $b_{qt}=0$, and (3) also gives $b_q=0$.

Put $D=D_q$, $D^\circ=D-(m-1)N/2$ and $J=DD^\circ/m$. This is integral for $p>3$: the $j$-th coefficient of $D^2$ modulo $m$ is $j\sum_i i-\sum_i i^2$, which is zero since $m$ divides both sums. Also $DN=m(m-1)N/2$. We have $XD=XD^\circ=m-N$ and $ND^\circ=0$. For an integral norm-zero point $A$, the condition $DA\in mE^\wedge_p$ is equivalent to $A=XM$ for the unique norm-zero point $M=DA/m$. Therefore $P^{(a)}=XM_0$. The descent $b_2$ of $DM_0\bmod m$ has negative sign by the Fricke equation and the inversion of $X$ under conjugation.

For one test $t$, take $mR_t=D_tP_t$, so $X_t R_t=P_t$. On this face let $L_t$ be the operator $L$ of (2). Put $A_t=D_tP_{qt}-L_t R_t$. Its $q$-norm is zero, its $D$-image is divisible by $m$, and $X_t A_t=(m-N)P_{qt}$. Hence $A_t=XM_t$ with $NM_t=0$ and $X_tM_t=D^\circ P_{qt}$. The descent of $DM_t$ is defined since the two differences are $mM_t$ and $mJP_{qt}$. Its singular reading at $t$ is
$$
 -\overline{JP_{qt}}=-\tfrac{t+1}{m}F_t\overline{JP^{(a)}}
                   =F_t b_2(\operatorname{Fr}_{t^2}).
$$
Indeed $JP^{(a)}=DM_0$ in the genuine lattice. A nonzero negative $b_2$ would pair nontrivially against a primitive positive strict class at one such $t$ and trivially at every other place. Therefore $b_2=0$, which gives the second integral $X$-division and proves (1).

The levelwise statement (1) holds for every $a$. The compatibility of its uniquely normalized division points is proved below; no infinite-prime nonvanishing is inferred.


## Compatibility of the genuine division points

Choose the generators of the cyclic quotients compatibly and write \(X=\gamma-1\). Set \(P^{(0)}=0\), the full tame trace of the conductor-\(p\) point; its vanishing follows from the killed conductor-one point, including both horizontal terms when \(p\) splits. The actual Heegner relation is
\[
 \operatorname{Tr}_{L_a/L_{a-1}} P^{(a)}
       =-P^{(a-2)}\quad(a\ge2),
\]
and the full bottom trace at \(a=1\) is zero.

Let \(Q_a\) be the point with \(N_a Q_a=0\) and \(X^2Q_a=P^{(a)}\) supplied above. It is unique. Indeed, in a torsion-free \(\mathbb Z_p[C_{p^a}]\)-lattice, the kernel of \(X^2\) after tensoring with \(\mathbb Q_p\) is the invariant part. Its intersection with \(\ker N_a\) is zero. Put \(Q_0=0\). Applying \(X^2\) to the actual trace gives
\[
 X^2\bigl(\operatorname{Tr}_{L_a/L_{a-1}}Q_a+Q_{a-2}\bigr)=0.
\]
The expression is norm zero in \(L_{a-1}\): the first term is norm zero by transitivity, and the second has norm \(pN_{a-2}Q_{a-2}=0\). Uniqueness therefore gives
\[
 \operatorname{Tr}_{L_a/L_{a-1}}Q_a=-Q_{a-2}.
\]
At the bottom the same zero-norm condition gives trace zero. These are two actual integral parity towers with the same recursion as the original points. This argument does not replace any original point by a chosen local preimage.

The root checked that the integral derivative \(J=DD^\circ/p^a\), the nonzero-class reduction to its first primitive \(p\)-layer, and the strict test of rank at least three all retain the full precision \(p^a\). The odd-layer scalar and even-layer horizontal Artin operator in (2) must both remain in the mixed-face correction. Dropping the latter would not prove the statement for all layers.
