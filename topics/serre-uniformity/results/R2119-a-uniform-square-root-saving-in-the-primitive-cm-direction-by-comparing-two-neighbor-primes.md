# A uniform square-root saving in the primitive CM direction by comparing two neighbor primes

**Proved.** In the notation of [the single-direction bound](R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts.md) fix **any** primitive pure direction $g$ supporting a contact, $m=\deg g$. Then the total number of slopes using this direction, including both parities, is
$$
                          \ll_\varepsilon p\,m^{-1/2+\varepsilon}.    \tag{1}
$$
The estimate is uniform also for arbitrarily slowly growing $m$. In particular, for any $c,\delta>0$, if at $q\ge p^\delta$, $q\ne p$, there are at least $cp$ slopes with contacts, then for sufficiently large $p$ all but $O_\delta(p^{1-\delta/4})$ of them are supported on a single quadratic order of absolute discriminant at most $C(c)$. In this case
$$
              \prod_{0<|\Delta|\le C(c)} H_\Delta(J)\equiv 0\bmod q
$$
where the product ranges over imaginary quadratic order discriminants, and the vanishing factor can be taken with $(\Delta/p)=-1$. The same implication holds for $cp$ different decomposable rational fourfold classes. There is no dependence on the height in this assertion.

## 1. A uniform ternary estimate

Put $L_m=\langle 1,1,m\rangle$ with integral Gram matrix, and let $r_m(n)$ count the integral solutions of $x^2+y^2+m z^2=n$. We claim that for $p\nmid 2m$ and $1\le m<p^2$,
$$
                         r_m(p^2)\ll_\varepsilon p\,m^{-1/2+\varepsilon}. \tag{2}
$$
For any prime $r\nmid 2m$ the direct estimate is
$$
                  r_m(r^2)\ll_\nu (1+r/\sqrt m)r^\nu .               \tag{3}
$$
Indeed sum the two-square divisor bound over $|z|\le r/\sqrt m$, counting a zero right hand side once. This proves (2) for $m\ge\sqrt p$ on taking $\nu=\varepsilon/2$. We remove the remaining loss using a second prime, which will have size polynomial in $m$ alone.

Work on the finite isometry classes of the genus of $L_m$ with masses $1/|\mathrm O(L)|$. Let $f(L)$ count its vectors of squared length one. The following norm and evaluation estimates are absolute:
$$
                      \|f\|_2\ll\sqrt m,\qquad |u(L_m)|\ll\|u\|_2 . \tag{4}
$$
Unit vectors are equal up to sign or perpendicular, so $f\le6$. If there is a unit vector the lattice splits off $\langle1\rangle$ by integrality, leaving an integral binary lattice of determinant $m$. Choose a shortest vector there, complete it to a basis and reduce the off-diagonal entry. The resulting Gram entries satisfy $2|b|\le a\le c$, $ac-b^2=m$, hence $a\le2\sqrt{m/3}$. There are $O(m)$ pairs $(a,b)$, each determining $c$. This proves the first bound. For the second, the isometry group of $L_m$ has size at most $48$ by the unit vectors and their orthogonal complement.

Write $A_r=T_r/(r+1)$ for the normalized Kneser neighbor operator. We use Gaëtan Chenevier, [*Statistics for Kneser p-neighbors*](https://arxiv.org/abs/2104.06846), 2021, §§3–6, specifically (6.1), Lemma 6.2 and the **dimension three proof** of Theorem 6.3 on p. 29. On the orthogonal complement of the spinor characters,
$$
                          \|A_r\|\le 2\sqrt r/(r+1).                 \tag{5}
$$
This is the pointwise unramified weight-two eigenvalue bound in that proof (Jacquet–Langlands and the weight-two Ramanujan theorem), so has no implied constant depending on the genus. A fixed-genus asymptotic without this uniformity would not suffice.

On the spinor characters $A_r$ and $A_{r'}$ agree whenever $r\equiv r'\bmod4$ and $rr'$ is prime to $2m$. Indeed the normalized eigenvalue is the character evaluated on the idele of the uniformizer at $r$ in the spinor quotient. At every odd prime the stabilizer has all unit spinor norms, since the unimodular plane represents all units by sums of two squares (reduce modulo the prime and lift a nonzero solution). Reflect in such a vector and also in the first basis vector to get a rotation. At two the same argument with $(1,2,0)$ gives the square class of $5$, hence all units $1\bmod4$ modulo squares. Dividing the quotient of the two ideles by the positive rational $r/r'$ leaves only such local units. There is no determinant ambiguity, since reflection in the first basis vector realizes determinant minus one with trivial norm in the squared-length convention. Equivalently one may take all neighbor transitions in the special orthogonal group.

By (4) and (5), for these two primes,
$$
            |A_r f(L_m)-A_{r'}f(L_m)|
                      \ll\sqrt m (r^{-1/2}+{r'}^{-1/2}).             \tag{6}
$$
For clarity the relation of these averages to representations is
$$
            r_m(r^2)-f(L_m)\ \le\ (r+1)A_r f(L_m)\
                         \le r_m(r^2)+2f(L_m).                       \tag{7}
$$
Indeed neighbors correspond to isotropic lines modulo $r$. A vector $v$ of squared length $r^2$ not divisible by $r$ gives the line $\mathbf F_r\bar v$, and $v/r$ belongs to exactly its neighbor: the latter is the sum of $\mathbf Z(v/r)$ and the inverse image in $L_m$ of the perpendicular plane to $\bar v$. Conversely a unit of a neighbor outside $L_m$ arises this way. An original unit stays in the neighbor exactly for lines in its perpendicular, of which there are at most two since the perpendicular plane is nonsingular. This proves (7).

Now take $r=p$ and choose $r'\equiv p\bmod4$ of order $m^2$, larger than $m$ and odd. This is possible for large $m$ by the prime number theorem for the fixed modulus four, and bounded $m$ is covered by enlarging constants using (4) and positivity of the normalized average. By (3) and (7), $A_{r'}f(L_m)\ll_\varepsilon m^{-1/2+\varepsilon}$. If $m<\sqrt p$, both error terms in (6) are $O(m^{-1/2})$. Applying (7) at $p$ finishes (2).

## 2. Application to the original marking

For a splitting on the line write $2F-\operatorname{Tr}F=z g$ with $z\ne0$. Equation (1) of the single-direction bound is a representation
$$
                       (p-2k)^2+(\operatorname{Tr}F)^2+m z^2=p^2 .
$$
We have $p\nmid m$ by nonsplit reduction and $m<p^2$. This representation with its signed coordinates determines $k,F$ and hence the slope. Bound (2) proves (1).

In the positive-proportion assertion, first remove the off-line slopes by the single-direction bound with $\varepsilon=\delta/4$. For $p$ sufficiently large this leaves at least $cp/2$ on one direction. Taking $\varepsilon=1/4$ in (1) bounds $m$ solely in terms of $c$. The order on the primitive line is optimal by construction. Its discriminant $\Delta$ has $|\Delta|\le4m$ and is inert at $p$. Deuring lifting of the embedding gives the stated class-polynomial congruence: one can lift a generator of the order, and any larger endomorphism order in characteristic zero would specialize into the same quadratic field in the reduction, contrary to optimality. Here we use Max Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*, 1941, lifting theorem. Finally each fourfold class in question supplies a slope by the adjacent-graphs test, and a slope determines its class. This proves the last assertion.
