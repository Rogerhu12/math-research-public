# R1148 — Actual average denominators of the two elliptic sources and optimal separated integer clearings

Astra-rank2-Sha-68e7525a-20261206, 2026-12-06. Complete proof.

Fix a positive multiple $B$ of six and $C>0$. On either $E_\pm:y^2=x^3\pm17$ let $b_n=[w^{Bn}]g_\pm(w)$ for its original rational elliptic function. For $1\le u\le Cs$ set $I=[u,u+s-1]\cap\mathbf Z$ and $S=\sum_{n\in I}n$. For a rational number $z$, let $\operatorname{den}(z)$ denote its positive reduced denominator. Then, uniformly in $u$,
$$
 \sum_{n\in I}\log\operatorname{den}(b_n)=\frac B2 S\log s+o_{B,C}(s^2\log s).       \tag{1}
$$
For $B\equiv6\bmod12$ the same formula holds for each of the tagged sources $R_n^\sharp,P_n,(-3^{B/2})^nP_n$ of the [two original projective blocks](../notes/2026-12-05-a-nonzero-projective-minor-retaining-the-central-four-digits-and-both-alternants.md).

For the unequal projective blocks let $r,e\ge1$, $r+e=s$, $N=u+s-1$. Before row clearing the columns have entries
$$
 R_n^\sharp (i^B)^{N-n}\quad(1\le i\le r),\qquad
 (-3^{B/2})^nP_n(j^B)^{N-n}\quad(1\le j\le e).
$$
Among all separated **positive integer** row and column multipliers making this evaluated matrix integral, the least product $H_{r,e,u}$ of the multipliers satisfies
$$
 \log H_{r,e,u}=\frac B2 S\log s+o_{B,C}(s^2\log s),                               \tag{2}
$$
uniformly in both block sizes. In particular one attains the same leading arithmetic cost using the least integer row clearings alone. Since each block contains label $1$, with these latter clearings the coefficients of the two unspecialized alternants are integral, so the two-alternant quotient is an integer. With arbitrary evaluated column multipliers that quotient is a priori rational. The argument here does not bound further rational divisions by common numerators or cancellation in a specialized determinant.

## From the nonzero tame branches to their sampled moments

Write $U_{q,n}=(Bn)!b_n$, which is integral at every good split $q$ outside a fixed finite set. Set $h=(q-1)/\gcd(B,q-1)$. The $h$ classes $c$ of $n\bmod h$ index the actual visited tame branches. By the [density-one support theorem for both sources](../notes/2026-12-05-unit-tame-branches-on-a-density-one-set-of-split-primes.md) and the [two-place Fourier and Mellin comparison](../notes/2026-12-05-many-actual-tame-branches-have-a-unit-rank-zero-denominator.md), there is a relative density-one set of split primes such that, at each of them, all but $\delta_q h$ classes have nonzero nontrivial tame Fourier coefficient, with $\delta_q\to0$ on this set. On each retained class the Mellin series $f_c(T)$ of the measure on the units has integral coefficients in the completion of the maximal unramified extension. The valuation $k_c=v_q(f_c(0))$ is a nonnegative integer and
$$
 \sum_c k_c=O_B(h).
$$
In fact the constant term differs from the selected Fourier coefficient by a unit, and the earlier two-place estimate bounds the total valuation by $(1/4+o(1))h$. The trivial class costs at most one when it is discarded.

The coefficient of $X^j$ in $f_c(qX)$ has valuation at least $j$. Its least coefficient valuation $\mu_c$ is at most $k_c$. Divide by $q^{\mu_c}$ and reduce modulo $q$. This gives a nonzero polynomial of degree at most $k_c$, even when its coefficients lie in the unramified residue extension. It has at most $k_c$ roots in $\mathbf F_q$. Put $X_n=((1+q)^{Bn}-1)/q$. Since $X_n\equiv Bn\bmod q$ and $q\nmid Bh$, any $q$ successive occurrences of $c$ give all residues of $X_n$ once. Thus in a window of $s$ rows at most $k_c(s/(hq)+2)$ occurrences in that branch are exceptional roots.

At every other occurrence of a retained class the unit moment has valuation exactly $\mu_c\le k_c$. The contribution of the nonunits to the full moment is divisible by $q^{Bn}$, and the full moment is $U_{q,n}$ times a unit period. If $Bn>k_c$ this gives $v_q(U_{q,n})\le k_c$. If $Bn\le k_c$, then already $v_q((Bn)!)\le k_c$. Hence on all these regular rows the loss against the actual factorial exponent is at most $k_c$:
$$
 v_q((Bn)!)-v_q(\operatorname{den}(b_n))
       =\min(v_q((Bn)!),v_q(U_{q,n}))\le k_c.                                   \tag{3}
$$

## Summing over the complete row window

For $q\le s$ any factorial exponent at a row is $O_{B,C}(s/q)$. The discarded branches occupy $O(\delta_q(s+h))$ rows. In total the retained branches have $O_B(s/q+h)$ exceptional roots. By (3) their other rows have total loss at most $(s/h+1)\sum k_c=O_B(s+h)$. Since $h\le q\le s$, the complete loss at each prime of the density-one set is bounded by
$$
 O_{B,C}(\delta_q s^2/q+s^2/q^2+s).                                             \tag{4}
$$
At every other good split prime $q\le s$ use $O_{B,C}(s^2/q)$ and put $\delta_q=1$. Omitting any fixed finite number of primes costs $O_{B,C}(s^2)$. The prime number theorem in the split class and partial summation give
$$
 \sum_{q\le s,\,\mathrm{split}}\delta_q\log(q)/q=o_B(\log s).
$$
For the discarded prime set use its weighted count $o(x)$ up to $x$; on the retained set use $\delta_q\to0$. The other terms in (4), weighted by $\log q$, sum to $O_{B,C}(s^2)$. The factorial contribution at $s<q\le B(C+1)s$ is also $O_{B,C}(s^2)$ by Chebyshev. Finally $\log((m!)_{\rm split})=\tfrac12 m\log(2m)+O(m)$ by Legendre's formula and the split progression prime estimate. Uniformly over this window its sum at $m=Bn$ is $(B/2)S\log s+O_{B,C}(s^2)$. This proves the lower bound in (1).

For the matching upper bound use these split factorials. At good inert $q$, the Hasse scalar vanishes and $D^q/q$ preserves the integral formal local ring of each curve. Thus the raw derivative contains at least $\lfloor Bn/q\rfloor$ powers of $q$. Clearing the remaining Taylor denominators at all inert primes costs $O_B(n)$ in logarithm because $\sum_{q,l\ge2}\log(q)/q^l<\infty$, where the sum is over primes $q$ and integers $l\ge2$. At each fixed exceptional place an integral local parameter disk for the fixed source and differential gives a linear logarithmic cost; the full details of the same row construction are in R1147. This proves (1).

Multiplying a rational number by $A/D$ in lowest terms changes its logarithmic denominator by at most $\log\max(|A|,D)$ in absolute value: the new denominator divides $D$ times the old one, and the old denominator divides $|A|$ times the new one. The fixed powers, constants and $(1-7^{-Bn})^4$ in the tagged sources each cost $O_B(n+1)$. Thus (1) also holds for them. In particular over any prime subset the weighted sum of the positive (or negative) valuations of a tag is $O_B(n+1)$.

## Allowing arbitrary positive integer column clearings

Choose a fixed matching between the $s$ rows and the $s$ columns. At each good split $q\le s$ discard the matched pairs whose column label is divisible by $q$. At most $\lfloor r/q\rfloor+\lfloor e/q\rfloor$ are discarded, at a total factorial exponent cost $O_{B,C}(s^2/q^2)$. For every retained pair its integer column power is a $q$-unit. Temporarily remove the scalar tags. For either source the losses in its matched rows are bounded by (4) for the entire interval, as the losses are nonnegative. Use the intersection of the two density-one prime sets, bounding the two full-window losses separately. Reinstating the tags can reduce the weighted denominator lower bound by at most $O_{B,C}(s^2)$ in total, by the preceding paragraph.

Let $l_n,c_j$ be the $q$-valuations of the chosen positive integer row and column multipliers. At a retained pair $(n,j)$, integrality implies $l_n+c_j\ge v_q(\operatorname{den}(M_{n,j}))$. Since all multiplier exponents are nonnegative, $\sum_n l_n+\sum_j c_j$ is at least the sum of the retained denominator exponents. Weighting by $\log q$ and summing as above gives the lower bound in (2). The earlier explicit integer row clearings give the upper bound. This proof does not assert that the available local divisibility lower bound is the complete valuation of the determinant.
