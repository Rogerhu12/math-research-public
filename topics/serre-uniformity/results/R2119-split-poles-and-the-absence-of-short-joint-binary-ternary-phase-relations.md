# Split poles and the absence of short joint binary-ternary phase relations

**Proved.** Let $(E,p)$ be an actual non-CM exceptional pair at a sufficiently large prime. Use $J=j(E)$, $H=h(J)$, $K$ the nonsplit Cartan quadratic field, $M=\mathbf Q(\mathbf P E[3])$, $L=\mathbf Q(E[2])$. For any set of true poles put
$$
                  \mathcal M(S)=\sum_{q\in S} n_q\log q,\qquad
                              n_q=-v_q J>0.
$$
Assume all the actual ternary ratio classes vanish as in
[the matched ternary pole theorem](R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md).

Outside a set of mass at most $12H/p+O(1)$, every true pole satisfies
$$
       q\equiv1\bmod 3p,\qquad 3p\mid n_q,\qquad
                  q\text{ splits completely in }KM .            \tag{1}
$$
If the two Legendre classes vanish as well, then outside mass at most $14H/p+O(1)$,
$$
       q\equiv1\bmod 6p,\qquad 6p\mid n_q,\qquad
                  q\text{ splits completely in }KML .           \tag{2}
$$
In particular the negative Frobenius sign no longer carries main pole mass even with no full $S_4$ assumption.

There is also a restriction on the residue exponents at the remaining poles. For $1\le D$ with $6D^2<p-1$, outside total mass
$$
                     O(D^3 H/p)
$$
the two ternary phase differences have no nonzero relation with both integer coefficients of absolute value at most $D$. In the double-zero case, outside mass
$$
                     O(D^4 H/p)
$$
the same holds for these two differences together with the binary phase. The phases are defined below in a common copy of $\mathbf F_p$. In particular for $D=o(p^{1/4})$ the simultaneous assertion holds on pole mass $(1-o(1))H$.

## 1. A product forced by a reflection

Recall the four cusps of $X(3)$ and the normalized Möbius functions of
[the cross-ratio theorem](R2119-ternary-cross-ratios-detect-every-integral-original-point.md).
At a place $w$ above $q$, let the point specialize to cusp $i$, and denote the other three labels by $a,b,c$. Write $a_{ac}=u_{aci}$ and $a_{bc}=u_{bci}$, each normalized to one at $i$. Their unique $p$-th roots $\delta_{ac},\delta_{bc}\in M$ have height $H/(12p)+O(1/p)$. With a primitive residue $p$-th root $\zeta$, write
$$
            \overline{\delta_{ac}}=\zeta^{b_a-b_c},\qquad
            \overline{\delta_{bc}}=\zeta^{b_b-b_c}.              \tag{3}
$$
The three $b$'s are defined up to common translation. Outside mass $6H/p+O(1)$ the matched ternary pole theorem gives distinct $b$'s, unramifiedness, $3p\mid n_q$ and the Frobenius rule $b_{\rho(j)}=q b_j+d$.

Suppose now $q=-1\bmod p$ on this good set. Frobenius fixes one of the three labels and exchanges two. Denote the fixed label by $c$. Then
$$
                     b_a+b_b=2b_c,\qquad
                     W=\delta_{ac}\delta_{bc}\equiv1\bmod w .
$$
Take a coordinate $X$ on the cusp line with $i=\infty$ and the other cusps the three cube roots of unity $d_a,d_b,d_c$. Such coordinates exist by the Hesse model and the transitive tetrahedral action, with distinct reductions away from three. In this coordinate
$$
         W^p=\frac{(X-d_a)(X-d_b)}{(X-d_c)^2}
                   =1+3d_c X^{-1}+O(X^{-2}).
$$
The coefficient is a unit. Since the cusp width is three and $q\ne p$,
$$
                  v_w(W-1)=v_w(W^p-1)=n_q/3,                   \tag{4}
$$
where $v_w(q)=1$. In particular $W\ne1$ as a global value at any place using (4).

There are only twelve choices of this product, one for $i$ and $c$. Each has $h(W-1)\le H/(6p)+O(1)$. Summing (4) over places with normalized height weights, omitting any identically zero difference among unused candidates, bounds the additional mass by $6H/p+O(1)$. This proves (1), since the positive sign has identity Frobenius on the four labels. The
[matched binary pole theorem](R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md)
costs at most another $2H/p+O(1)$. On its good set binary Frobenius fixes the specialized cusp. Its positive sign forces it to fix the other two labels individually. This proves (2).

## 2. General short relations in the same residue field

Work over $M$ or, for both levels, the compositum $ML$, using normalized valuations. Put $b_1=b_a-b_c$, $b_2=b_b-b_c$. At level two take a Möbius cusp coordinate $\mu$ with value one at the specializing cusp, zero and infinity at the other two cusps. It is one of the six anharmonic coordinates. Its $p$-th root $\delta_0$ lies in $L$ in the double-zero case. Let $\overline{\delta_0}=\zeta^{b_0}$ for the **same** $\zeta$. One has
$$
         h(\delta_0)=H/(6p)+O(1/p),\qquad v_w(1-\mu)=n_q/2.
$$
The second identity uses the binary cusp width two. These definitions are compatible under conjugation and changing $\zeta$ scales all entries simultaneously. We allow every choice of ordering, at a bounded cost.

For integer $u,v,t$ in $[-D,D]$, form
$$
                      W=\delta_{ac}^{\,u}\delta_{bc}^{\,v}
                                           \delta_0^{\,t},
$$
omitting the last factor in the ternary-only case. If $u b_1+v b_2+t b_0=0$ in $\mathbf F_p$, then $W\equiv1\bmod w$. For $(u,v)\ne(0,0)$ the first coefficient of the ternary part of $W^p-1$ at infinity is
$$
                        u(d_c-d_a)+v(d_c-d_b).
$$
Up to a root of unity and exchange of $u,v$ its norm from $\mathbf Q(\omega)$ is $3(u^2+uv+v^2)$. Divisibility by $q$ would require $q\mid u^2+uv+v^2$, since $q\ne3$. The latter number is at most $3D^2<q$ as $q\ge p-1$. Hence the coefficient is a unit in every case. Higher terms are integral, including for negative exponents. The binary term has strictly higher valuation $n_q/2$ than the leading ternary term $n_q/3$. Thus (4) again holds. When $u=v=0$ and $t\ne0$, the valuation in (4) is instead $n_q/2$, since $q>|t|$.

Each candidate satisfies $h(W-1)\ll D H/p+1\ll D H/p$ by $H\gg p$. There are $O(D^2)$ candidates in the first case and $O(D^3)$ in the second, including the boundedly many label choices. For a pole with a relation at one place, transport that relation to every place by the action on coordinates, allowing relabeling. At each place choose a witness; the local estimates and the global height sum give precisely the claimed two mass bounds. The total pole mass is $(1-o(1))H$ by the archimedean estimate in the matched ternary pole theorem.

The surviving relation lattices have index $p$ and the obtained short-vector exclusions do not exceed the general geometry-of-numbers thresholds. Poles splitting in all of (2) can still carry large depth.

## 3. Dispersion even within the completely split set

For every individual true pole one has
$$
   n_q\log q\ll H p^{-1/2}\quad\text{in the ternary-zero case},
   \qquad n_q\log q\ll H p^{-2/3}\quad\text{in the double-zero case}.
$$
Indeed set $d=2,3$ respectively. At a single chosen place the $d$ exponents admit a nonzero relation with coefficients of absolute value at most $\lceil p^{1/d}\rceil$ by the box principle in $\mathbf F_p$. In the double-zero case the ternary leading coefficient is still a unit whenever the ternary part is nonzero. In dimension two its norm can now reach $O(p)$, but its valuation at $q\ge p-1$ is at most an absolute constant. The linear term still strictly dominates the higher terms because $n_q/3\ge p/3$. Thus in both cases the value $W-1$ is nonzero with valuation at least $n_q/3$. Its height is $O(Hp^{-1+1/d})$. The local weight of the chosen place is at least $1/[ML:\mathbf Q]\ge1/144$, proving both bounds with absolute constants.

In particular at least $\gg p^{2/3}$ distinct completely split primes are necessary in the double-zero case. The conclusion holds without any upper bound on $H$ or the division-field discriminants.
