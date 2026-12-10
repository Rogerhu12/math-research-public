# Signed Frobenius on the three residual Cardano pairs and an unavoidable large split contact

**Proved.** Use the original integral hypotheses and the absolute large-prime threshold of [the three-pair theorem](R2119-three-fixed-pairs-for-a-rank-zero-cardano-side-of-the-original-integral-invariant.md). Thus the actual nonsplit-normalizer field and the two-division sign of $E/\mathbf Q$ are $M=\mathbf Q(\zeta_3)$, $J=27UV$, $U+V=16$, $V=vy^3$, and $c=b/U$ is the physically descended cubic class. In the notation $A_h:Y^2=X^3+h^2$, the classification is an equivalence on actual points:
$$
 \operatorname{rank}A_c(\mathbf Q)=0
 \quad\Longleftrightarrow\quad ([V],[c])\in
 \{([2],[9]),([4],[2]),([12],[18])\}.
$$
Indeed $A_c$ has a rational three-isogeny to $Y^2=X^3-27c^2$, the elliptic curve of $X^3+Y^3=(c/4)Z^3$. For $c=2,9,18$, respectively, the Fermat parameters are in the cubic classes $4,18,36$. Taking the prime $q_1=2$ in [Selmer, *Acta Math.* 85 (1951), Ch. IX §2, Theorem VIII, (9.2.2), p. 301](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5734-11511_2006_Article_BF02395746.pdf#page=99) excludes every affine rational point for each of those three parameters. This converse asserts no existence of exceptional points on the three pairs. We now take $v,c$ equal to the positive representatives in that list.

Define the following rational twist of the original curve:
$$
 F:\quad Y^2=X^3+3U^3vyX+2U^4v(8-V).
$$
The table specifies an integer $d$. Each row gives, on the whole of $G_M$, equality of the true **signed doubled diagonal character** of $F^{(d)}$ with the CM character of $A_{cU}$ modulo $p^2$. In particular their traces agree modulo $p^2$ on $G_M$. No claim that the full representation at $p^2$ is Cartan is needed.

| $(v,c)$ | further necessary dyadic data | $d$ |
|---|---|---|
| $(4,2)$ | $8\mid y$ | $1$ |
| $(12,18)$ | $8\mid y$ | $3$ |
| $(2,9)$, $y=2s$ | $4\mid s$ | $2$ |
| $(2,9)$, $y=2s$ | $s\equiv1\bmod32$ | $-2$ |

Here are two consequences for actual prime divisors.

* At every split $q\ge5,\ q\ne p,\ q\mid U$, a nonmultiple-of-three valuation gives $q\ge p^4/4$. If $3\mid v_qU$, the same bound holds whenever $({-vd}/q)=-1$. Thus for either of the first two rows every prime $q=7\bmod12$ dividing $U$, **including its dormant factors**, is at least $p^4/4$.
* In **both** rows of $(2,9)$, at least one prime $q\mid s^2+s+1$ is split in $M$ and satisfies $3\nmid v_qU$. In particular $q\ge p^4/4$. In the $4\mid s$ row, the same explicitly given quadratic factor also contains an odd number of distinct $q=7\bmod12$ occurring to odd exponent, and every one of those primes is at least $p^4/4$. No bound on the other numerator primes or on the dormant exponents is used.

### The common quadratic character

Since $v_3V\ge-1$ and $v_3(v)=0$ or 1 in our rows, $y$ is an integer. Integrality at other primes follows directly from $w\in\mathbf Z$, $V=8-w/3$. The short equation of the original three-pair theorem is $E':Y^2=X^3+3UvyX+2Uv(8-V)$; we have $F=(E')^{(U)}$. Direct expansion gives
$$
 \Delta(F)=-16\cdot108\cdot64\,v^2 U^8 .
$$
At $q\ge5$ with $3\mid v_qU$, rescaling by $q^{2v_qU/3}$ in the usual Weierstrass scaling gives good reduction of $F$: the new linear coefficient is integral since $3v_qU-8v_qU/3=v_qU/3\ge0$, the constant coefficient is integral, and the discriminant is a unit. The CM reference $A_{cU}$ is likewise good after scaling by $q^{v_qU/3}$. If $q\ne p,\ 3\nmid v_qU$, both curves attain good reduction over the tame extension obtained by adjoining $q^{1/3}$, by the same scaling with fractional exponents. Their inertia orders divide three. At the coefficient prime the three-pair theorem gives $3\mid v_pU$, so both curves are good supersingular there.

For the oriented residual characters on $G_M$, the ratio for $F$ and $A_{cU}$ has order at most two by the fixed-trace theorem and the definition of $b$; rational quadratic twisting leaves its cubic part unchanged. This quadratic character extends from $M$ to a rational quadratic character. Indeed it is invariant under complex conjugation, and actual complex conjugation of order two splits the extension $G_{\mathbf Q}/G_M$, so it can be assigned value $+1$ there. Both choices of extension differ by $\chi_{-3}$. Every $q\ge5,\ q\ne p$ is unramified in it by the preceding inertia calculation. At $p$ the unordered characters of inertia for each of the two good supersingular curves are the fundamental characters $\omega_2,\omega_2^p$. Multiplication by the ramified quadratic character $\omega_2^{(p^2-1)/2}$ does not preserve that pair for $p>37$; thus the quadratic character is unramified at $p$ as well. The rational character has square class supported on 2 and 3. At $M_3$, **every** such rational quadratic character is unramified, since $-3$ becomes a square and the remaining unit quadratic extension in odd residue characteristic is unramified.

It remains to calculate its ramified part at $M_2$. First take $a=v_2V$, $u=v_2U$. For $a<4$ we have $u=a$; for $a>4$ we have $u=4$; for $a=4$ we have $u\ge5$. The [complete dyadic table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) excludes $v_2J=2,10,11$, also 9 because the actual field $M$ is unramified at two, and 12 because two does not split in $M$. If $a=u=2$, $\kappa_{U/V}$ is trivial locally at 2, since all rational dyadic units are cubes. The locally unramified row of [R2079](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md) requires $v_2J\ge14$, excluding $a=u=2$. For $v=4,12$ we have $a=2+3v_2y$, hence $a\ge11$, $u=4$. For $v=2$, $a=1+3v_2y$ gives either $a\ge10,\ u=4$, or $a=4,\ u\ge9$. In the latter case $y=2s$ and $u=4+v_2(1-s^3)$; for odd $s$, $s^2+s+1$ is odd, so $s=1\bmod32$. The former case gives $4\mid s$.

Twist $F$ by the indicated $d$ and write $A,B$ for its short linear and constant coefficients. We check $B$ is a square in $\mathbf Q_2$ and
$$
 v_2 A\ \ge\ {4\over3}\bigl(1+v_2\sqrt B\bigr).
$$
For $v=4,12$, $B=16d^3vU^4(1-V/8)$, and $d^3v$ is a rational square. The parenthesis is $1\bmod8$, $v_2 B=22$, and $v_2 A=14+v_2y\ge17$. In the $v=2,\ 4\mid s$ row the same parenthesis is a square, $d^3v=16$, $v_2 B=24,\ v_2 A=15+v_2 y\ge18$. In the last row $V=16s^3$ and $B=256U^4(2s^3-1)$ with $2s^3-1=1\bmod8$. Now $v_2 B=8+4u,\ v_2 A=4+3u$, and $u\ge9$ proves the inequality. Changing the coordinates by
$$
 Y=2\sqrt B\,Y'+\sqrt B,\qquad X=(2\sqrt B)^{2/3}X'
$$
then gives $Y'^2+Y'=X'^3+A(2\sqrt B)^{-4/3}X'$, a good integral equation over an extension of $M_2$ of degree either one or three. The CM reference $A_{cU}$ also has at most cubic inertia there because it is a cubic twist of $A_4:Y^2+Y=X^3$ in minimal coordinates. The residual quadratic discrepancy for this $F^{(d)}$ is therefore unramified at $M_2$; being unramified everywhere, it is trivial by the class number one of $M$.

Finally the [doubled-character theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md) applies to this very twist, with unchanged integral $J$. The $p$-part of the doubled discrepancy cuts out the trivial field because there are no true poles. Its prime-to-$p$ part is its unique prime-to-$p$ lift from the residual character. The doubled diagonal character thus equals the stipulated CM character on $G_M$; their traces agree there since the off-diagonal semilinear part has trace zero.

### A signed trace at every split divisor of $U$

First suppose $q\mid U,\ q\equiv1\bmod3,\ q\ne p$, and $e=v_qU$ is a multiple of three. Write $U=q^{3r}u_0$ and apply the preceding good scalings. The reduced short constant terms for $F^{(d)}$ and $A_{cU}$ are $-16d^3vu_0^4,c^2u_0^2$; the first reduced linear term vanishes since $r\ge1$. Both are ordinary $j=0$ curves. Choose the same embedding of $\mathcal O_M$ by $[\zeta]:(X,Y)\mapsto(\zeta X,Y)$ in each. The Frobenius elements differ by a unit $\epsilon\in\mu_6$, given up to inversion by the sextic residue class of the ratio of constant coefficients. This follows directly by identifying the two equations through a sixth root of the ratio. If $({-vd}/q)=-1$, that ratio is a nonsquare; therefore $\epsilon=-1$ or $\epsilon$ is a primitive sixth root. Write $\alpha\in\mathcal O_M$ for one of the ordinary Frobenius elements, of norm $q$. The exact character gives $p^2\mid\operatorname{Tr}((1-\epsilon)\alpha)$. For $\epsilon=-1$ it implies $p^2\mid\operatorname{Tr}(\alpha)$; for primitive $\epsilon$, $1-\epsilon$ is a unit. In either case the trace of an element of norm $q$ is a nonzero integral multiple of $p^2$, since a pure imaginary Eisenstein integer cannot have norm the split prime $q$. Its absolute value is at most $2\sqrt q$, giving $q\ge p^4/4$.

Now allow $3\nmid e$ at the same split $q$. Over $\mathbf Q_q(q^{1/3})$ use the identical good scalings $q^{2e/3},q^{e/3}$. Their special curves still have the displayed CM type, with the two constant terms read using $u_0=q^{-e}U$. The tame inertia acts on the two good special curves through **inverse** order-three CM units: the scaling parameters have exponents $2e/3$ and $e/3$. The equality of oriented residual characters therefore identifies the fixed CM embedding on the first good reduction with the conjugate of the one on the second. This remains true in the doubled **diagonal** character. In detail, in the lifted multiplication algebra $O=\mathbf Z_{p^2}/p^2$, the true inertia generator has diagonal primitive cube root $a$ and off-diagonal entry divisible by $p$. Conjugating by $1+pX$ in the off-diagonal plane makes it exactly $a$, because $1-\operatorname{Ad}(a)$ is invertible there. This conjugation does not alter the doubled diagonal coefficients of matrices in the inverse image of the residual Cartan. A Frobenius of the stated totally ramified good extension with residue field $\mathbf F_q$ centralizes this inertia since $q=1\bmod3$; its matrix in this frame is in $O^\times$. Specialization on prime-to-$q$ Tate modules identifies its coefficient with the corresponding CM Frobenius itself. On the two good special curves, with the **same** geometric embedding of $\zeta$, Frobenius elements have norm $q$ and generate the same prime over $q$ (the tangent action of Frobenius is zero, determining that prime). Inverting the embedding on only the first curve gives $\bar\alpha\equiv\epsilon\alpha\bmod p^2 O$ for some $\epsilon\in\mu_6$. The algebraic integer $\bar\alpha-\epsilon\alpha$ is nonzero since $q$ splits; its absolute norm is at least $p^4$ and at most $4q$. This proves the required claim, independently of $d$ or of any assumption about a dormant Frobenius matrix.

### An actual split factor on the pair $(2,9)$

Here $V=16s^3,\ U=16(1-s^3)$. The three-adic Cardano inertia relation gives $[cU]_3=\pm[U/V]_3$ in additive notation. The first sign would give $[9]_3=-[2]_3$, impossible by valuation. The other gives $v_3 U=2\bmod3$. This valuation cannot be $-1$, since it would imply $v_3V=-1$ by the sum equation, while $v_3V=0\bmod3$. It is therefore at least 2 and $s=1\bmod3$. It follows that $\Phi_3(s)=s^2+s+1$ has valuation exactly one at 3. All its other prime factors are $1\bmod3$, since they see $s$ of exact multiplicative order three; they are odd and coprime to $s-1$. They occur in $U$ with exactly the same exponents as in $\Phi_3(s)$.

If all these exponents were multiples of three, we would have $\Phi_3(s)=3z^3$ with $z$ a positive integer. Then
$$
                 (X,Y)=(12z,12(2s+1))\in\{Y^2=X^3-432\}.
$$
Indeed $(2s+1)^2=12z^3-3$. The last elliptic curve is the Fermat cubic of parameter one. Fermat's theorem in exponent three leaves only the point at infinity and the two affine points $(12,\pm36)$, by the usual transformation $X=12/(a+b),\,Y=36(a-b)/(a+b)$ for $a^3+b^3=1$. Thus $s=1,-2$. The first gives $J=0$; the second is in neither of the two proved dyadic rows. This gives the desired actual split active prime for both rows. If $4\mid s$, $\Phi_3(s)/3$ is $3\bmod4$, so an odd number of its prime factors to odd exponent are $3\bmod4$. They are already $1\bmod3$ and hence $7\bmod12$. Since $d=v=2$, the signed dormant result applies to every such prime along with the active result.

For the other two pairs $(-vd/q)=(-1/q)$ for all odd $q\nmid 3$. The argument gives the uniform restriction on their actual factors stated above. It does not require their cubic polynomials $16-vy^3$ to have a rational linear factor, a property used specifically for $(2,9)$.