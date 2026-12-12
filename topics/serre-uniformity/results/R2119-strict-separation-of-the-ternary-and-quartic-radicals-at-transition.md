# Strict separation of the ternary and quartic radicals at the quadratic transition

Use the notation $P,V,T$ of [the moving field theorem](R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md), with $J$ a noncube. Thus $V$ counts only positive odd valuations of $J-1728$ outside six, whereas $T$ includes all nontriple poles. No denominator restriction is imposed. Put $M=\mathbf Q(\sqrt{-3})$.

**Theorem (proved).** There are absolute $b,c>0$ such that for sufficiently large $P$,
$$
 VT\le P^{2+b}\quad\Longrightarrow\quad
       T\le P^{1-c},\qquad V\ge P^{1+c}.                              \tag{1}
$$
In the same range, every selected coefficient $r$ with field different from $M$ satisfies
$$
                T\le r^{4/3}P^{2/3-c}.                               \tag{2}
$$
If there are only three distinct fields other than $M$ then $T\le P^{7/9-c}$. In particular (1) yields a strictly superquadratic bound on $VT$ whenever $T\ge V$, including the case of arbitrary many actual fields and pole widths.

## 1. Charging the complementary signs

It suffices to work on arbitrary sequences with $P\to\infty$ and $VT\le P^{2+o(1)}$. By [the octahedral product theorem](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md),
$$
          v+t=2+o(1),\qquad v=\log_P V,\qquad t=\log_P T .
$$
Write $y=\log_P r$ and $d=\log_P D$ where $D$ is the absolute discriminant of the field $K$ at $r$. We assume $K\ne M$. Then $d\le v+o(1)$. Every $o(1)$ in a statement with selected $r$ is uniform, equivalently the choice of $r$ may vary along the sequence.

If $r\equiv1\bmod4$, [the one modulo four theorem](R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition.md) gives $t\le y-c_1$ for an absolute $c_1>0$.

For $r\equiv3\bmod4$ let $W(g)$ be the negative subproduct on an element of the compositum of the selected fields. By [the dihedral positive series](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md),
$$
         2\log_P W(g)\le y+v-d/4+o(1)\qquad(g|_K=1).                 \tag{3}
$$
In inequalities coming from arbitrary fixed $\epsilon$ we take a limsup first and then let $\epsilon\downarrow0$.

By [the strict fourth-power theorem](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) with $\lambda$ the sign of $K$, there exists $u$ negative on $K$ with
$$
                   2\log_P W(u)\le(1/2-\eta)(d+t)+o(1)
$$
for some absolute $0<\eta<1/10$. Then $c_\infty u$ fixes $K$ for complex conjugation $c_\infty$, and $W(u)W(c_\infty u)=P$. Using (3) on this complementary element gives
$$
                (1/2+\eta)t\le y+(1/4-\eta)d+o(1).
$$
Since $d\le2-t+o(1)$, this implies
$$
                     t\le 2/3+4y/3-8\eta/3+o(1).                    \tag{4}
$$
This also follows from the stronger inequality for $r\equiv1\bmod4$ and proves the required separation in (2).

## 2. The field count

By [the three-field theorem](R2119-three-distinct-moving-fields-at-a-quadratic-transition.md) there must be at least three distinct fields other than $M$ of class number greater than one. If at least four selected coefficients belong to fields other than $M$, use $y\le1/4$ for the smallest such coefficient in (4). This gives the strict upper bound in (1). All that remains is to bound $t$ when exactly three distinct non-$M$ fields occur. We allow multiple coefficients at each of these fields.

The weight of $M$ is $o(1)$ by [the class-number-one theorem](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md). The three other characters are independent since they are distinct, nontrivial and odd. Choose the lightest of them, of weight $w\le1/3$, and a coefficient $r$ in it. There is an element fixing this field and negative at both other non-$M$ fields. Its negative weight is at least $1-w-o(1)$, regardless of its action at $M$.

If $r\equiv1\bmod4$ use $t\le y-c_1\le1/3-c_1$. Otherwise (3) gives
$$
                    t\le 2w+y-d/4+o(1).
$$
The chosen field has class number greater than one. By [the enhanced class-discriminant theorem](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md), $d\ge k w-o(1)$ for an absolute $8/3<k<3$, already using only the attained levels. Therefore
$$
               t\le (3-k/4)w+o(1)\le 1-k/12+o(1)<7/9
$$
with a fixed gap. This proves all the sequential bounds. Since $v+t=2+o(1)$, shrinking the gaps and using a diagonal sequence if necessary gives common positive $b,c$ as asserted.
