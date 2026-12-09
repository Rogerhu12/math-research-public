# A full rational column beyond the first nonzero exterior trace and its first return to a native heat index

Use the marked functions and the exterior Laurent expansion of [the complete first wild trace](2026-12-09-the-complete-trace-at-the-first-wild-period-zeros-reads-the-physical-inert-coefficient.md). Thus $p$ is sufficiently large and inert, $h=(p+1)/3$, $n=h-2$, $M=ph$, $R=f_2 W A/B^2$, $W=(1-v)^{-1}$, and $J$ is the normalized Hasse–Jacobi polynomial of degree $m=\lfloor p/12\rfloor$. Let $r_i$ denote the exterior Laurent coefficient of $R$ beyond the entire first set of $M$ roots of $B$. There is a unit $\lambda_p$, independent of $j$, with
$$
   r_{n+p(4h-2+j)}\in p\mathbf Z_p,\qquad
   \frac{r_{n+p(4h-2+j)}}p\equiv
           \lambda_p[v^j]\frac{W}{J^2}\pmod p,\qquad 0\le j<p.
 \tag{1}
$$
Consequently this complete range of exterior coefficients is represented by the one cusp and the $m$ supersingular roots with their first derivatives. In particular the index $j=2$ gives a unit after division by $p$. Its heat index is $(1+4p)(p+1)$ and thus is a multiple of the original native order. Formula (1) concerns the exterior coefficient of $R$ at this index. The actual heat coefficient at order $a(p+1)$ uses $GU^{a(p+1)}$, where $G=f_2W/B$, $U=A/B$.

## The two initial digit sequences

The coefficient reduction on the exterior annulus in the cited source gives, for $s=4h-2+j$,
$$
  r_{n+ps}/p\equiv
    [v^{p(2h+s)-2}]\frac{f_2W}{J(v)}
                 \frac{a(v^p)}{d(v^p)^2}\pmod p .
 \tag{2}
$$
Here $a(0)d(0)\ne0$. To justify the enlarged range using the same norm argument, take the Gauss valuation $v_p(v)=1/(32M)$ and truncate $pA,pB$ after $32M$. Their first terms surviving reduction are respectively at $h,M$. Each truncation and reduction changes the series by a term of Gauss valuation at least $3/4$: the next possible second loss lies beyond $(p^3-1)/3$ and the entire loss thereafter is logarithmic. Division by $(pB)^2$ in $(pA)/(pB)^2$ costs at most $3/32$ in the error, including perturbation of the denominator. Now $n+ps<8M$ throughout the displayed range, so the coefficient error after division by $p$ is zero in the residue field. There are no additional period zeros before this enlarged circle. The block recurrence of the cited source gives $pA=v^h J(v)a(v^p)$ and $pB=v^M J(v)d(v^p)$ after coefficient reduction through all degrees used in (2), with at least one further complete length-$p$ block within the truncation. The same calculation gives (2) also for $0\le s<4h-2$.

For $0\le j<p$ there are explicit identities
$$
             a_j/a_0=B_j,\qquad d_j/d_0=B_j
                      \quad\bmod p .
 \tag{3}
$$
In fact $a_j/a_0$ and $d_j/d_0$ are the reductions of $A_{h+pj}/A_h$ and $B_{M+pj}/B_M$. In the first series start a length-$p$ block after index $h$. Each of the two upper and two lower rising products has one factor divisible by $p$ per block. The product of the other $p-1$ factors is $-1\bmod p$ in each case since their residues exhaust $\mathbf F_p^\times$. The parameters of the remaining divided factors are $5/12,11/12$ in some order, and $4/3,1$: both upper first hits are still ahead at index $h$, and the $2/3$ first hit was at $h-1$. The exact quotient of nonunit factors is therefore $B_j$ after $j$ blocks, multiplied by a unit congruent to one. These factors can be separated even when $B_j=0\bmod p$.

For the second series $M=ph$, and in the block beginning at $M$ the corresponding divided parameters are
$$
              h+1/12,\quad h+7/12;\qquad h+2/3,\quad h+1 .
$$
Modulo $p$ these are $5/12,11/12;1,4/3$. Up to the first vanishing numerator this gives $B_j$ directly by successive ratios. In the remainder of the block of $j<p$, the only possible lower denominator is encountered at index $(2p-1)/3$ in $j$. Its exact value before division is $h+1+((2p-1)/3)-1=p$, of valuation one. Both upper factors have already had a hit by then. Hence the terms from the first upper hit through $p-1$ all vanish modulo $p$, just as those of $B$. This proves (3), including the part after that denominator. It also proves $B\equiv J\bmod(p,v^p)$.

## Extraction by the complete original Cartier identity

By the original binary Cartier formula (3) in the cited source,
$$
 \big([v^{lp-2}](f_2 W/J)\big)^{1/p}
       = \epsilon_p [v^{l-2p}] f_2^p W/J\qquad(l\ge1).
$$
The left side denotes the inverse Frobenius on the residue field. The right side is zero for $l<2p$. For $l=2p+j$ with $0\le j<p$, the right side equals $\epsilon_p[v^j]W/J$. The coefficients of the normalized $J,W$ are in $\mathbf F_p$, so restoring Frobenius only changes the common unit. In (2), $2h+s=2p+j$. Thus the reduced convolution, as $j$ runs from zero through $p-1$, is the corresponding part of a common unit times
$$
               \frac WJ\,\frac{a(v)}{d(v)^2}
        \equiv\frac{a_0}{d_0^2}\frac{W}{J^2}\pmod{(p,v^p)} .
$$
This proves (1); (2) gives a zero column at every $0\le s<4h-2$.

The polynomial $J$ has simple nonzero roots and $J(1)\ne0$ by the [Jacobi differential calculation](2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md). Partial fractions express the right side of (1), after removal of its common unit, as a constant plus $\sum_{\alpha:J(\alpha)=0}(d_\alpha+e_\alpha j)\alpha^{-j}$. Each $e_\alpha\ne0$, and the cusp constant is nonzero. Hence the infinite rational sequence extending this length-$p$ row has minimal recurrence denominator $(1-v)J(v)^2$ and Hankel rank exactly $2m+1$. This uses the actual double poles; retaining only evaluations at the roots would miss their linear factors in $j$.

Among the indices in (1), the first multiple of $p+1$ in heat degree $3(n+p(4h-2+j))+6$ has $j=2$. Here the complete coefficient is the reduction of the fixed rational
$$
         [v^2]W/B^2=1-2B_1+3B_1^2-2B_2>0 .
$$
Indeed $B_1=55/192$, $B_2/B_1=1173/2016<3/5$, and $1-(16/5)B_1>0$. The next multiples in the range have $j=h+2,2h+2$. These retain their full marked exterior values from (1). At the center, comparison of an exterior coefficient with its Taylor coefficient still includes the sum of residues at all $M$ first zeros. In particular the nonzero exterior return at $j=2$ alone does not settle the native endpoint or give a bad-prime rank inequality for the Hankel matrix of its primitive.
