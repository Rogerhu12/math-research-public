# R1913 — The entire two-prime Brandt table in a product of binary series at all indices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-entire-two-prime-brandt-table-in-a-product-of-binary-series-at-all-indices.md)。以下保留全部证明正文。

# The entire two-prime Brandt table in a product of binary series at all indices

Use the fixed diagonal $\Phi=\Phi_{EE}$, $\mathscr R=\mathcal O+\mathcal O j$, $M$ and $b=b_{EE}$ from [the twelve lifts](../notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md). Enlarge $M$ to be divisible by $30$ if necessary and extend $\Phi$ by zero for $N(a)+N(b)$ divisible by $2,3$ or $5$. The normalized newform of $E:y^2=x^3+225$ has coefficients $a_s(E)$. Write
$$
             F(X)=\sum_{(s,30)=1}a_s(E)X^s,\qquad
             U_m\Big(\sum c_s X^s\Big)=\sum c_{ms}X^s .
$$
Use two distinct good inert primes $q,r>5$, put $m=qr$, and identify a first neighbor with its image line as in that proof. Write $e_{U,V}$ for the basis of the free abelian group on pairs of lines.

For each $t=q,r$ use $s_t$ of norm $-1$ in the quadratic residue field, as before. For any $a,b'\in\mathcal O$ with $m\mid N(a)+N(b')$ and both entries units modulo $m$, define $U_t$ by
$$
                 U_t/\bar U_t=s_t b'/\bar a\bmod t .
$$
Here a representative of the line is used on the left. Put $e(a,b')=e_{U_q,U_r}$ in this case and zero for all other pairs. We prove the integral identity
$$
 \boxed{\displaystyle
 U_m\sum_{a,b'\in\mathcal O}\Phi(a,b')e(a,b') X^{N(a)+N(b')}
                =12F(X)\sum_{U,V} b(U,V)e_{U,V}.}                 \tag{1}
$$
In particular *all* elementary divisors of the pair of first-line tables at any two nonzero coefficients on the left differ only by the corresponding scalar factors. The constant coefficient and every coefficient at an index of odd valuation at either new prime vanish.

For the product version use the group ring $\mathbf Z[C_q\times C_r]$ with basis $\langle x,y\rangle$ and put
$$
 A_i=\sum_{\substack{a\equiv i\bmod M\\(N(a),m)=1}}
          \langle[a]_q,[a]_r\rangle X^{N(a)}
          \qquad (i\in\mathcal O/M).
$$
Then
$$
 U_m\sum_{i,j}\Phi(i,j) A_i A_j
     =12 F(X)\sum_{U,V} b(U,V)
                  \langle 2[U]_q-[s_q]_q,2[V]_r-[s_r]_r\rangle .   \tag{2}
$$
The product on the left needs **no norm congruence between its two binary variables**. The common operator on the outside imposes it. The map on the right can identify antipodal labels of order two, so (1) retains more information. Applying the additive map $\langle x,y\rangle\mapsto x\otimes y$ gives exactly $48 W_{EE} F(X)$ by the two zero marginals.

## Right ideals with prescribed first directions

At a coefficient $s>0$ coprime to $30$, write $s=q^{k-1}r^{l-1}h$ with $(h,qr)=1$. Integral right ideals of reduced norm $ms$ are assembled independently at each finite place. At a good place the local ideal consists of matrices with both columns in one sublattice of index the prescribed norm. This gives each sublattice exactly once. The global ideal is principal by the Euclidean argument, with precisely twelve generators, each of norm $ms$. The generator's inverse at the old places evaluates the cleared automorphic vector $f$ at the adelic ideal, by left rational invariance. In particular the right-unit ambiguity does not change its weight. Central scalar shifts have no effect because the central character is trivial.

At $t=q,r$ the unit conditions on both entries say precisely that the matrix has rank one modulo $t$. Indeed one nonunit forces the other to be a nonunit by inertness and the norm congruence. The lattice has elementary divisor valuations $(0,k)$ at $q$ and $(0,l)$ at $r$. Such lattices are exactly the endpoints of nonbacktracking paths of those lengths from the base vertex, with unique integral representatives having smallest valuation zero. The first lines are the reductions of the lattices, hence precisely the lines used in (1).

At the other primes all index-$h$ choices are taken, including imprimitive ones. The sum acts by $a_h(E)$. For clarity, locally let $H_i$ sum over all sublattices of index $t^i$ for a good $t\nmid m$. Then $H_0=1$, $H_1=T_t$ and $T_tH_i=H_{i+1}+tH_{i-1}$ for $i\ge1$. An index-$t^{i+1}$ lattice occurs once if primitive and $t+1$ times if contained in $t$ times the base lattice, by counting possible first lines. The latter lattices are central rescalings of index-$t^{i-1}$ lattices. This proves the Hecke recurrence and the asserted scalar, also in the presence of either prescribed path.

## Exact continuation of the two paths

For a fixed first line $U$ let $D_j^t(U)$ sum the endpoint evaluations at path length $j$, keeping the other places fixed. Since $T_t f=0$ at both inert primes,
$$
  D_1^t(U)=f(U),\qquad D_2^t(U)=-f(o),\qquad
  D_j^t(U)=-tD_{j-2}^t(U)\quad(j\ge3).
$$
In fact each vertex reached after the first step has sum over its forward neighbors equal to minus its predecessor's value. Each predecessor strictly past the base has $t$ such successors. For the second step alone the prescribed first neighbor has multiplicity one. These recurrences hold as functions of all other coordinates.

The two operations commute. If one length is even, the only possible surviving evaluation is at the base or one first neighbor of the other prime. Both vanish for this vector by the base central value and the one-inert-prime calculation in the twelve-lift proof. If both lengths are odd the result for the two paths is
$$
             (-q)^{(k-1)/2}(-r)^{(l-1)/2}b(U,V).
$$
After multiplication by $a_h(E)$ these rules give $a_s(E)b(U,V)$ in every case. Inserting the twelve generators proves (1). The old norm cutoff deals with the remaining indices. For (2) expand the two series. At every index selected by $U_m$ the product of the group elements has the label in (2) by the image-line identity in the twelve-lift proof. This completes the proof.

In particular if $d=\gcd(q+1,r+1)=24n$ with $n$ odd, the full tensor series in (2) is nonzero exactly when $24 W_{EE}\ne0$, since $a_1(E)=1$. Under failure of the main target it must vanish identically on the sufficiently rough squarefree clusters of [the two study-prime types](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md). Thus trying different output indices of this product alone cannot improve the prescribed mixed moment. A proof of nonvanishing still has to address the simultaneous contraction.
