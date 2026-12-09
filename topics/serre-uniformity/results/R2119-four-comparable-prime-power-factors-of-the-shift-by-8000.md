# Four comparable prime-power factors of the shift by the CM invariant 8000

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。global 冻结源 `f7bac4b7250d54f9b75bc3de8394d2d8d05e888d`（8287字符）；root 全文独立复核实际局部角色、所有有限处及整层量词。所述四块子族的全体原始层有效有界；一般无支撑限制的曲线仍开放。

Let $E/\mathbf Q$ be non-CM, $J=A/D$ in lowest terms with $D>0$, $H=\log\max(|A|,D)$. Suppose $A,D$ are odd. Write

$$
            C=A-8000D,\qquad k=\mathbf Q(\sqrt{-2}),\qquad
            \chi=\chi_{-8}

$$
with $\chi$ the primitive character modulo 8, defined on signed odd integers. The integer $C$ is nonzero since $8000$ is CM.

At an actual nonsplit-normalizer level $L=p^a$, $p>37$, let $K$ be the original Cartan quadratic field and let $\eta_D=\chi_K(D)\in\{1,-1\}$. Then $D\equiv\eta_D\bmod L$; the unramified sign is evaluated on the true pole primes. If $\eta_D\chi(C)=1$, there is a prime $q\ge5$, different from $p$, with odd positive $v_qC$, at which the full local quadratic characters of $K$ and $k$ differ. For each fixed $\eta>0$ and all sufficiently large such $L$, one of these required primes satisfies

$$
                   v_qC\log q\le \{(1+1/p)2/9+\eta\}H.               \tag{1}

$$
All constants here are effective and absolute for a fixed $\eta$.

Thus, if every prime $q\ge5$ of odd positive $v_q C$ has weight at least $0.23H$, then all sufficiently large actual $L$ satisfy $D\equiv-\chi(C)\bmod L$. Their product divides $D+\chi(C)$, which can be zero in the unrestricted statement. If $D$ is a square and $\chi(C)=1$, **all** actual prime powers have effectively bounded product with an absolute constant. For an empty set of candidate primes the sign condition already precludes an opposite denominator sign at any depth. The new quantitative input concerns the nonempty set, and includes four nearly equal log weights from unbounded primes.

## A required discrepancy at an actual prime of the shifted numerator

Use

$$
                    U=\frac{J-8000}{1728-8000}
                      =-\frac{C}{2\cdot56^2D}.

$$
The squareclass $d_K(-2)$, for a negative rational discriminant representative $d_K$, corresponds to $\chi_K\chi$. Suppose that no $q\ge5$ of odd positive $v_qC$ has a character discrepancy. We evaluate the product of $(d_K(-2),U)_v$ over the rational places. The real contribution is one because $d_K(-2)>0$.

* At two $J$ is a unit. The given curve has potentially good ordinary reduction and scalar inertia there, and the actual Cartan field is split: Frobenius has the nonzero ordinary trace of an $\mathbf F_2$-form up to sign, whereas the outer Cartan coset has trace zero. See [R2053, §1](R2053-a-signed-numerator-product-for-every-original-cartan-field.md) for the ordinary model. Thus the Hilbert symbol at two equals $(-2,U)_2=-\chi(CD)$. Indeed $(-2,u)_2=\chi(u)$ for odd signed integers $u$ by the dyadic Hilbert formula, or by reciprocity using $(-2,\cdot)$ unramified at every odd prime. Also $(-2,-2)_2=(-2,-1)_2=-1$. Together these evaluations give the claimed sign since $U$ has class $-2CD$.
* At three a true pole is impossible, since it would force $p\mid3^2-1$. If $J$ is a unit, the same good ordinary trace argument gives $K$ split; $k$ is split there too. If $v_3J>0$, then $U=1+(J-1728)/(1728-8000)\in1+3\mathbf Z_3$ is a square. Thus three never contributes, including when $3\mid C$.
* A true pole $r$ is unramified in $K,k$. Its contribution is $(\chi_K\chi)(r)^{v_rD}$; the fixed extra valuation in the denominator of $U$ at seven is even. The Tate representation gives $r\equiv\chi_K(r)\bmod L$. Indeed in the inner case a primitive eigenvector of the multiplicative line forces the Cartan multiplication to be scalar, so $r=1\bmod L$; in the outer case trace zero gives $r=-1\bmod L$. The product of pole contributions is therefore $\eta_D\chi(D)$.
* An odd $q\ge5$ which is neither a pole nor seven can ramify in $K$ only at a positive $1728$-contact of odd valuation. This is the original odd-ramification inclusion [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md); at $q=p$ the original Cartan field is unramified. Since $q\nmid1728-8000$, at a ramified $q$ the unit $U$ belongs to $1+q\mathbf Z_q$ and is a square. At an unramified $q$ the valuation of $U$ is $v_qC$, and an odd such valuation gives trivial symbol by the assumed equality of the two local characters.
* At a nonpole seven put $b=v_7C$. If $b$ is odd, it labels one of the very discrepancy candidates. Its local characters are equal under the supposition, so the Hilbert symbol is one. If $b=0$ or $b>2$ is even, $v_7(J-1728)=0$ or $2$, respectively, from $J-1728=C/D+6272$. Then $K$ is unramified, as is $k$, and $v_7 U=b-2$ is even. If $b=2$ and $K$ is unramified, the same conclusion holds. If $b=2$ and $K$ ramifies, the odd $1728$-contact has $v_7(J-1728)>2$; hence $U\in1+7\mathbf Z_7$ is a square. No restriction on $v_7C$ is needed.

The product of all factors under the supposition is $-\chi(CD)\eta_D\chi(D)=-\chi(C)\eta_D$. Reciprocity proves the asserted existence. It cannot be the coefficient prime: at $p\mid C$ the residue invariant $8000$ must be supersingular by the original own-prime condition. Since the reference curve has CM by $\mathcal O_k$, this forces $p$ inert in $k$. Both local characters are then unramified nontrivial.

One may take the explicit reference $C_0:y^2=x^3-4x^2+2x$, with discriminant $512$ and invariant $8000$. The quotient by $(0,0)$ has equation $y^2=x^3+8x^2+8x$, which is its quadratic twist by $-2$. Composing this degree-two isogeny with the isomorphism over $\mathbb Q(\sqrt{-2})$ gives a nonrational endomorphism of degree two whose conjugate is its negative. Its trace is zero and its square is $[-2]$. Thus the CM order is the maximal order of discriminant $-8$. The endomorphism $\sqrt{-2}$ has trace zero and degree two, and $w_{8000}=1$. [The local-character contact theorem (1)](R2119-a-common-list-for-all-cm-contacts-with-different-actual-local-characters.md) consequently bounds the total log weight over **all** discrepancies by $\{(1+1/p)2/9+\eta\}H$. At $q\mid C$ the positive contact weight is exactly $v_qC\log q$ since $(C,D)=1$. This proves (1) for the same prime supplied by the sign calculation. Finally $(42/41)2/9<0.23$. The lcm argument gives the assertion about all attained levels. An ordinary trace at one disagreement would only imply $p\le2\sqrt q$ and cannot give this absolute conclusion when $q$ varies without bound.

## A four-prime family with the separate unsigned Tate tests still available

Take four distinct primes $q_i$ with one $7\bmod24$ and three $1\bmod24$. Require $\min_i\log q_i\ge0.23\sum_i\log q_i$. Let $Q=(\prod_iq_i)^e$, where $e$ is positive and odd, and choose a positive square $D$ prime to $6Q$, $Q>16000D$. Then

$$
                             J=8000-Q/D

$$
has $C=-Q$, $\chi(C)=1$ because $Q\equiv7\bmod8$, and $H\le\log Q$. Each of its four candidate primes has weight at least $0.23H$. In particular these negative invariants, including nonintegral ones, have an effective uniform bound for the full actual level. There are infinitely many choices with all four primes in $[X,2X]$ as $X$ grows by the prime number theorem in the two fixed residue classes. A finite number of CM values can be discarded.

Here $A=8000D-Q\equiv1\bmod3$ and $A\equiv1\bmod8$, so the negative sign obstruction at the original numerator in the square-denominator $A\equiv2\bmod3$ theorem is not being used. One can fix $D=r^{2P}$ with $P>37$ a trial prime and $r\equiv1\bmod P$ prime to $6\cdot47$. As the $q_i$ tend to infinity, the original denominator exponent and $r^2-1$ meet the separate elementary Tate divisibilities for $P$. One can also ensure for $e=1$ that $v_{47}(J-1728)=1$: require $Q\equiv6272D+47\bmod47^2$. Its right side is a unit at 47. Prescribe units modulo $47^2$ on three of the four primes and solve for the fourth, then use CRT with their classes mod 24 and the prime number theorem in these fixed progressions. The prime 47 is inert in each of $\mathbf Q(i),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-7})$; so neither sign of $J-1728$ can be a norm in any of these three fields on this subfamily. These checks distinguish the four comparable contacts from the earlier norm certificates. They do not posit globally exceptional curves.

The old single-prime graph coefficient at $8000$ is $(1+1/p)4/9$, larger than each of four nearly equal weights. Earlier uses of $8000$ in the original ordinary probes or with a specified quadratic field do not supply a common upper bound for the total disagreement mass at this shift for a lone unrestricted large coefficient. The empty odd-support norm case is not needed to obtain the four-prime result.