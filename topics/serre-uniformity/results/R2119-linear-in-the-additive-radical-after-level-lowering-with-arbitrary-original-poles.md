# Linear in the additive radical after level lowering with arbitrary original poles

**Theorem (proved).** Use the actual prime powers $P_p=p^{a_p}$, the quadratic signs $\chi_p$, the common normalized twist $E_0$ and the products $S=UR$ of the [short Sturm theorem](R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md). For an auxiliary prime $r\ge5$ put
$$
 T_r=\prod_{q\ {\rm pole},\ r\nmid -v_q(J)}q,\qquad
 c_r=\begin{cases}r+1&r\mid S,\\1&r\nmid S,\end{cases}
 \qquad H_r=20736 S c_r\prod_{q\mid T_r}(q+1).
$$
Let $v$ be any sign fibre for the compositum of the actual Cartan quadratic fields. Then
$$
                         \prod_{\chi_p(v)=-1}P_p < H_r              \tag{1}
$$
in either situation:

* $E_0[r]$ has image contained in neither kind of Cartan normalizer.
* $r>37$ is itself an actual exceptional prime and $\chi_r(v)=+1$.

Thus the product of **all** full levels is bounded by $\min(H_{13},H_{17})$, including for nonintegral $J$. In particular if $13$ or $17$ divides every pole order it is less than $18\cdot20736\,S$. For any two exceptional primes $r,t$ with distinct fields it is strictly less than
$$
                           20736^2 S^2 c_r c_t .                    \tag{2}
$$
A single field cluster different from the field at $r$ has product $<20736 S c_r$. Both of the last assertions are independent of the number and sizes of the poles. When $r,t\nmid S$, (2) has only the square of the radical $S$.

## 1. What survives level lowering

Use exactly the normalized newform $f$ and the prime $\lambda\mid r$ of §1 of the short Sturm theorem. The level divides
$$
                  N=2^8 3^5 S^2 T_r.
$$
Use the same form $F_v$ as in its §§2–3, projecting to the desired signs and removing all coefficients with indices not prime to $6S$. It has integral coefficients with nonzero reduction at infinity by the residual image argument of that theorem. We allow $r\mid N$.

For $s\mid S$, $s\ne r$, the inertia on the residual representation has two distinct characters, the inverse pair of exact order $3,6$ or $4$ prescribed by $E_0$ at $s$. Indeed inertia had that finite order on the auxiliary Tate module, prime to $r$. The conductor exponent of the lowered form is exactly two there, and the reductions of its characteristic-zero inertia characters are the stated pair. To see this, the residual inertia already has no invariants, so the characteristic-zero invariants vanish as well. The conductor bound leaves no Swan term. Monodromy cannot be nonzero since then the semisimple inertia characters would be equal. For finite tame inertia Frobenius either preserves each character or exchanges the pair; hence the orders divide $s-1$ or $s+1$, respectively. Even if $r$ divides these orders the lifts may have an extra $r$-part. We retain this possibility in §2.

Use the newforms of all the quadratic twists of $f$ by characters from the given sign compositum, then deplete at $6S$, and take the Fourier projection with weights $\chi(v)/|\Gamma|$ as in the [quartic inertia proof](R2119-quartic-inertia-at-all-cusps-and-removal-of-every-residual-radical-loss.md). This is the same $F_v$ by equality of expansions at infinity. Indeed the twists agree at indices prime to $6S$ with the coefficient twists. Their levels fit in $N$ by the character conductor bound $24R$ and the local inequality
$a(\pi\otimes\chi)\le\max(a(\pi),2a(\chi))$ for trivial central character. This inequality follows immediately in the principal and special cases, and in the irreducible Weil case by the single inertia break. Depletion also fits as in §2 of the [linear radical theorem](R2119-a-linear-radical-bound-for-the-square-of-every-original-cartan-cluster.md). At each $s\mid S$ different from $r$ the twist retains both nontrivial residual inertia characters, possibly changed by the quadratic character of units. Their orders are still greater than two. Hence the twisted local conductor is exactly two there. Put
$$
                          M=S/(S,r).
$$
The oldform shifts are prime to $M$.

## 2. Matching after reduction

At $s\mid M$ with $s\mid U$ the actual signs are unramified, and trivial if $s\equiv1\bmod3$. Otherwise the two inertia characters are exchanged under Frobenius already after reduction, hence also before reduction. The unramified quadratic twist then preserves the local representation. This is the same argument as for the original curve.

At $s\mid M$ with $s\mid R$ and $s\equiv-1\bmod4$ we need equality of local Whittaker values **after reduction** for the quadratic twists. The inducing field of the local Weil parameter is the unramified quadratic extension. The inducing unit character is tame and reduces to order four. A ramified quadratic twist multiplies it by the quadratic character pulled back by the norm, so its reduction changes to the inverse, which is its Frobenius conjugate. After that conjugation the two inducing characters are congruent, including on the common uniformizer by the determinant. In fact on a uniformizer the pulled-back quadratic character is trivial.

Here are details justifying the congruence of the Whittaker values without dividing by $s+1$. Use E. Assing, [*On the size of $p$-adic Whittaker functions*, 2019, (3.2) and Lemma 3.1](https://www.ams.org/tran/2019-372-08/S0002-9947-2018-07685-1/S0002-9947-2018-07685-1.pdf), for conductor two. The middle cell uses the integral $K$ against **additive** Haar measure on the units of the unramified quadratic field, with phase given by trace and norm. Conjugating the inducing character can equivalently be done before applying the formula since its induction is unchanged. The two characters now agree modulo $\lambda$ and that integral is a finite sum with only powers of $s$ in the measure denominators. The quadratic extension and the additive character determining the induction constant are unchanged. For the opposite cell the epsilon factor is likewise a normalized primitive Gauss sum of conductor one over the quadratic extension times the fixed induction and uniformizer factors. Again only powers of $\sqrt s$ occur in denominators. The identity cell is the normalized diagonal newvector. All changes to cell representatives use only the common central character and additive phases. This proves the congruence in every cell.

At $s\mid M$ with $s\mid R$ and $s\equiv1\bmod4$, the two distinct residual characters are individually fixed by Frobenius. The representation is principal series. Interchange its inducing characters after a ramified quadratic twist to match the reductions of the unit characters. In the unit-index calculation of §1 of the quartic inertia proof the independence of the unramified parameter still holds for a lift with an extra $r$-part. The calculation uses only that the unit character and its square have conductor exponent one. The normalizing Gauss sum is a unit at $\lambda$ by its product formula, so the unit-index values are now equal modulo $\lambda$. At positive indices the unramified quadratic sign rule remains exact. If no selected field ramifies at $s$, all local twists are trivial.

## 3. Residual indices and the assigned powers

Use all denominators containing $N/M^2$ in the sense of the [simultaneous cusp theorem](R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type.md), allowing arbitrary exponents zero to two at $M$. The minimum coefficient valuation of $F_v$ is zero at each such cusp by the same Lemma 5.13 used there, since $r\nmid M$. Individual local factors at $s\mid M$ with their rational frequency powers are integral at $\lambda$. To see this one can use the argument for (3) in that proof with the single prime $s$, using the relevant normalized newform, identity at the other primes, and absorbing the local unit of the frequency by conjugation with a diagonal unit. The first nonzero index after reduction of $F_v$ at some selected cusp is at most
$$
              \frac{\psi(N)}{6\prod_{s\mid M}(s+1)}=H_r
$$
by the level-one norm argument. This use of the norm needs the common valuation and does not require characteristic-zero equality of the local vectors.

Apply the Fourier expansion of local factors in §2 of the quartic inertia proof **over the residue field**, permissible since the sign group is a two-group. At a surviving index $n=n_0m$, with $n_0$ supported on $M$ and $(m,M)=1$, the outside part has $(m,6S)=1$ and $a_m(f)\not\equiv0\bmod\lambda$. The sign identity is
$$
              v=\operatorname{Frob}(m)
                            \prod_{\substack{s\mid M,\ s\mid R,\ s\equiv1\bmod4\\ j_s>0}} F_s^{j_s}I_s^{k_s},
                        \qquad j_s=v_s(n),\quad k_s\in\{0,1\}.
$$
Only the existence of one surviving summand is needed. Section 2 guarantees that all other local factors have constant reduction in the twist variable. As in the quartic inertia proof, assign each power with $\chi_p(v)=-1$ to a vector on which the sign is negative. At the displayed $s$ the product assigned there is at most $s^{j_s/2}$ by the two traces of the **original** curve. At an odd-exponent factor $\ell$ of $m$ the proof of (8) of the short Sturm theorem applies unchanged: at good primes the cost is at most $2\sqrt\ell<\ell$ by the trace congruence and the Hasse bound, and at a pole it is at most $(\ell+1)/2<\ell$ by the Tate criterion. These comparisons include the auxiliary prime when it is good. This proves (1), with strict inequality also when the product is one.

Finally use the image of complex conjugation for $13$ and $17$. For two distinct fields take a fibre positive at $r$ and negative at $t$, and its product with complex conjugation. Apply (1) with the two respective auxiliary primes. All poles drop out since both auxiliary primes divide all the pole orders, proving (2). The one-cluster assertion follows by taking a fibre positive at $r$ and negative at that cluster.
