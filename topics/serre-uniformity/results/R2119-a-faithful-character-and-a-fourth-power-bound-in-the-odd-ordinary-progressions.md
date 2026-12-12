# A faithful character and a fourth-power bound in the odd ordinary progressions

**Theorem (proved).** Let $p\equiv3\bmod4$ be a sufficiently large nonsplit-normalizer prime of an actual non-CM rational point. Suppose $v_2(J)=0$, $J=A/B^p$ reduced and $B$ square. Write $s=(p-1)/2$ and $G=\mathbf F_p^\times/\{\pm1\}$. Unless there is a split direction for the height and mass estimates, all the following hold.

* The actual parameter $a_0=c^2/2^t$ satisfies $a_0^2=[7]$ or $[7]^{-1}$ **in $G$**.
* There is just one Frobenius orbit of nontrivial characters over $\overline{\mathbf F}_2$ with $\widehat h_0(\psi)\ne0$ and $\psi(a_0)\ne1$, where $h_0(x)=\min(x,p-x)\bmod2$ on the least positive representatives. Every character in the orbit is faithful, and the orbit contains its inverses. In particular $-1\in\langle 2\rangle\bmod s$.
* No divisor $k>1$ of $s$ satisfies $p>(4k)^{2k}$. Also
$$
                         \operatorname{ord}_s(2)
                         \gg (\log p)^2/\log\log p .                   \tag{1}
$$

Consequently every sufficiently large $p\equiv7\bmod12$ gives
$$
                        \boxed{\,h(J)\ll p^4\quad(B=1,\ J\ {\rm odd}).\,} \tag{2}
$$
More generally any failure of the necessary conditions gives (2) for odd integral points. For a square denominator it gives the single-sign alternative $H\ll\delta^{-2}p^4$ or $|\sum_v\epsilon_v H_v|\le\delta H$ for $0<\delta\le1/4$. In particular outside a fixed multiple of $p^4$ no individual mass exceeds $5H/8$. All constants are absolute and effective.

## 1. A unique orbit must be faithful

Write $T_a h(x)=h(ax)$. Use [the one-sided calculation and small-support lemma](R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions.md), valid also for odd $s$. Every nontrivial orbit in the support of
$$
                              h_*=(1+T_{a_0}) h_0
$$
gives one match before the order condition. In fact $h_0(x)=U(x)+U(x/2)$ up to a constant in the odd lifts, so the transform of $U$ is nonzero there. With the actual label the trace construction of §3 of [the maximal odd quotient theorem](R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md) uses only this component, as verified in §3 of the one-sided calculation. The order condition is one bit on all the matches. Assume for the rest of the proof that these directions give no split.

By [the nonperiod theorem](R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md), the autocorrelation of $h_0$ does not have period $7$. Hence there is a character $\psi$ with
$$
                \widehat h_0(\psi)\widehat h_0(\psi^{-1})\ne0,
                       \qquad \psi(7)\ne1 .
$$
For this character the ordinary comparison gives $\psi(a_0)^2=\psi(7)^{\pm1}$, as in (4) of [the splitting calculation](R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md). This comparison holds for square denominators by the nonperiod theorem. Thus both $\psi$ and $\psi^{-1}$ occur in $h_*$. There can be only one orbit since otherwise the order equation has a nonzero kernel. This also proves that the orbit is self-inverse.

For any $b\in\ker\psi$,
$$
                          (1+T_b)(1+T_{a_0})h_0=0 .
$$
This uses only the single orbit and the absence of a constant term in $h_*$. If $b\ne1$ then the group-ring element $(1+b)(1+a_0)$ is nonzero: cancellation of the two translates of the pair $\{1,a_0\}$ would mean that $b$ stabilizes this pair, impossible for a nonidentity element acting freely with odd order. Its support has at most four terms. This contradicts (4) of the small-support lemma for large $p$. Thus $\psi$ is faithful, proving the first two assertions, including the actual identity in $G$.

## 2. No small divisor and no short binary relation

Let $R$ be the order of $a_0$. Since $G$ has odd order and $a_0^2=[7]^{\pm1}$, we have $7^R\equiv\pm1\bmod p$ and
$$
                              R\ge\log(p-1)/\log 7 .                   \tag{3}
$$
Take any nonzero $P_0=\sum_{a\in S}a\in\mathbf F_2[G]$ with $u=|S|$ and
$$
                          u<R,\qquad p>(4u)^{2u}.
$$
We claim
$$
                              \sum_{a\in S}\psi(a)\ne0.                 \tag{4}
$$
Otherwise $P_0$ annihilates $h_*$ by the single-orbit property. But $P_0(1+a_0)$ is nonzero because a nonempty subset invariant under $a_0$ has size at least $R$. Its support has size at most $2u$, again contradicting the small-support lemma. This proves (4).

If $k>1$ divides $s$ with $p>(4k)^{2k}$ then $k<R$ for large $p$, by (3). The sum over the subgroup of order $k$ contradicts (4), by faithfulness and the geometric sum formula. The progression in (2) uses $k=3$.

For the order bound take $j_0=\lfloor\log p/(10\log\log p)\rfloor$. All $u\le2j_0$ satisfy the two conditions of (4) for sufficiently large $p$. Hence all sums of $j_0$ distinct members of $\psi(G)$ are distinct, by taking the symmetric difference of the index sets. They lie in the field with $2^{\operatorname{ord}_s(2)}$ elements. Consequently
$$
   2^{\operatorname{ord}_s(2)}\ \ge\ {s\choose j_0}
                        \ \ge\ (s/j_0)^{j_0},
$$
which proves (1).

Whenever a split direction is obtained, [the character-period bound](R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md) gives the height or mass assertion, since the period is at most $s$. At $\delta=1/4$ each of the two sign classes has mass at most $5H/8$ outside the height bound.

## 3. Companion assertion for the even case

For $p\equiv1\bmod4$, write $s=Nm$ with $N$ the two-part. Take $B$ square, **without** a dyadic restriction, and $N\le\log p/(20\log\log p)$. Unless there is a split direction,
$$
                   \operatorname{ord}_m(2)\gg
                              \frac{(\log p)^2}{N\log\log p}.           \tag{5}
$$
Indeed the projected sum $h_N$ of §2 of the one-sided calculation is nonconstant by the small-support lemma. Off constants its support has exactly one orbit, since every orbit gives a match by the two constructions there. Any nonempty sum of $u$ distinct translates in the odd group with $p>(2Nu)^{Nu}$ is nonconstant by the same coset argument. Two translates suffice to show that the orbit character is faithful: a kernel element would make the sum zero. Taking subsets of size $\lfloor\log p/(5N\log\log p)\rfloor$, the symmetric difference therefore gives the same counting proof as in §2, now for sums in the field generated by the character of the odd group of order $m$. This proves (5).

The conditions leave large prime orders $s$ in the odd case and do not bound the height inside the window (2).
