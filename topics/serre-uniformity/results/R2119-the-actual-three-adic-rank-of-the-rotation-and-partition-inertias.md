# The actual three-adic rank of the rotation and partition inertias

**Theorem (proved).** Let $K=\mathbf Q(\sqrt{-3})$ be the Cartan field of an actual non-CM exceptional pair at $p>37$. Use the two inertia characters $t=t_3$ and $v=v_3'$ of [the opposite contact theorem](R2119-the-two-opposite-ternary-contact-supports-under-the-actual-binary-sign.md), with a faithful rotation character. Write
$$
               w=v_3(J),\qquad z=J/3^w,\qquad J=j(E).
$$
Then $w\ge1$, $w\ne2$. The two characters are both nonzero and span **the same line** exactly in the following cases:
$$
        w=4,\ z\equiv-1\bmod3,\qquad\text{or}\qquad
        3\mid w,\ w\ge6,\ z\equiv\pm7\bmod9.                         \tag{1}
$$
The complete list is as follows. The choice of the two directions separately can change a sign, not the rank.

| Condition | $t,v$ on inertia over $K_3$ |
|---|---|
| $w=1$ | independent |
| $w=3$, $J-1728=-3h^2$ over $\mathbf Q_3$ | $v=0$; $t\ne0$ exactly for $v_3(h)=2$ |
| $w=3$, no such $h$ | $t=0$; $v=0$ exactly for $z\equiv\pm1\bmod9$ |
| $w=4$ | same nonzero line for $z\equiv-1\bmod3$, otherwise independent |
| $w\ge5$, $3\nmid w$ | independent |
| $w\ge6$, $3\mid w$ | only $v$ zero at $z\equiv\pm1$, only $t$ zero at $z\equiv\pm4$, same nonzero line at $z\equiv\pm7$, modulo nine |

In particular assume the even pole and binary sign hypotheses of the opposite contact theorem, and $t_2=v_2'\ne0$ after choosing the partition direction. Outside (1), whenever at least one of $t,v$ is nonzero, the **addition** support $U_+\cup V$ satisfies the irreducible singular-prime alternative of that theorem. If both vanish, the **subtraction** support $U_-\cup V$ satisfies it. In (1) the additional test $t=v$ gives both supports. These assertions do not infer equality of globally oriented characters from equality of local lines.

## 1. Recovering the two local lines

Three is ramified in the Cartan field, so $v_3(J-1728)$ is positive and odd by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) and the ramification criterion recalled in [the wild-three formula](R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles.md). Thus $w>0$ and if $w<3$ it must be one. The class giving $v$ is $[J]$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ by the ternary resolvent. This class space injects into the cubic Kummer characters on inertia of $K_3$: extension of scalars has trivial kernel by norm and the degree two, and an unramified character from a rational radical is both fixed and inverted by conjugation, hence trivial. A rational class is specified by its valuation modulo three and unit modulo nine up to sign, since cubes of three-adic units are exactly the units congruent to $\pm1\bmod9$.

If $t\ne0$, the two-division sign is the Cartan sign locally at three by [the actual cubic witness, §2](R2119-a-compulsory-cubic-inertia-value-for-the-actual-eisenstein-cartan-field.md). Hence $J-1728=-3h^2$ locally. Whenever this square condition holds, the line of $t$, including possible vanishing, is given by
$$
                            [(24-h)/(24+h)].                         \tag{2}
$$
Indeed the cited Cardano formula gives the binary cubic radical up to a sign, a cube. On inertia over $K_3$ the projective $p$-rotation and the binary action have the same cubic kernel: both are faithful on the order-three part of geometric inertia, and the remaining prime-to-three part is killed in their cubic quotients. This uses potential good reduction and the prime-to-three Tate modules as in the cited proof. Thus the binary restriction and $t$ agree up to inversion. If $w=1$ wild cubic inertia is nontrivial by the wild-three formula. Then $h$ is a unit, (2) has zero valuation, and $[J]$ has nonzero valuation. This proves independence.

## 2. Computing the rank

If $w=3$ and the square condition holds, put $r=h/3$. We have $z=64-r^2$. The odd valuation condition gives $v_3(h)\ge1$, and $r$ cannot be a unit since $z$ is a unit. Thus $z\equiv1\bmod9$ and the class (2) is that of $(8-r)/(8+r)$. This ratio is one modulo three and is one modulo nine exactly when $9\mid r$. This gives the two rows at $w=3$ using §1 also in the nonsquare case.

If $w>3$ the square condition is automatic since $1728/3=24^2$ and $1-J/1728$ is one modulo three. Choose the sign so $r=h/3\equiv8\bmod3$ and put
$$
                x=8-r,\qquad y=8+r=16-x,\qquad J=27xy.
$$
Now $v_3(x)=w-3$, $y$ is a unit, and the two Kummer classes are $[x/y]$ and $[xy]$. If $3\nmid w$, their common nonzero valuation forces proportionality exactly when they are equal as written, equivalently when $y$ is a cube. For $w\ge5$ one has $y\equiv7\bmod9$, not a cube. For $w=4$ one has $x\equiv3$ or $6\bmod9$, and the cube condition on $y$ selects $6$, exactly $z\equiv-1\bmod3$.

For $w\ge6$ divisible by three both classes have zero valuation modulo three. They are the two unit classes $[z/7^2]$ and $[z]$, respectively, since $y\equiv7\bmod9$. Since $7^2\equiv4\bmod9$ the last row follows. Finally apply (1) of the opposite contact theorem: the dyadic sum is nonzero and the dyadic difference is zero, so each three-adic comparison gives exactly the orientation asserted.
