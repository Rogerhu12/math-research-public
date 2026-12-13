# R2928 — The original two-prime moment on fixed projective lines and full rank on its genuinely weighted edges

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-two-prime-moment-on-fixed-projective-lines-and-full-rank-on-its-genuinely-weighted-edges.md)。以下保留全部证明正文。

# The original two-prime moment on fixed projective lines and full rank on its genuinely weighted edges

Fix the cubic-marked integral Brandt vector $f$ for $B:y^2=x^3+2025$ and the actual two-prime polynomial for $A:y^2=x^3+225$ of R2684 and R2916. Write $K=\mathbf Q(\sqrt{-3})$. For a sufficiently large study prime $p$, fix $n=p^a$ and reduce the two angular indices modulo $n$. Choose a fixed integral cubic coordinate nonzero on each of $1,\omega,\omega^2$, for example $\lambda(1)=2,\lambda(\omega)=1$, and put $g_h=\lambda(\Omega(h))$ on the old labels. Write
$$
                         b(q,r)=\lambda([XY]T_{\{q,r\}})\pmod n .
$$
The formula below uses the original $f$ at both primes and can be applied to two independent coordinates. Work at a fixed projectively neat refinement, traced with its fixed old multiplicity if the initial level is coarser. Use angle generators, a split orientation at each prime and the standard starting downward line.

For any finite list of regular $q_i\equiv1\bmod n$ there are explicit rational functions $H_{q_i,x}\in K(T)^\times$, one for each old vertex $x$, and marked prescriptions at their horizontal zeros and poles. All these objects are fixed before a second prime $r$ varies. Outside finitely many places depending on the list, the original two-prime moment is exactly
$$
     b(q_i,r)=
          \sum_x\sum_{L\in\mathbf P^1(\mathbf F_r)}
                f(y_{x,r,L})\,\operatorname{ind}_{r,n}
                                      \big(H^*_{q_i,x}(L)\big).            \tag{1}
$$
Here $y_{x,r,L}$ is the actual outgoing Brandt neighbor, independent of $q_i$. The star value is $H_{q_i,x}(L)$ off its marked horizontal lines; at such a line it omits the Möbius factor for the absent downward neighbor as specified below. No characteristic-zero CM norm replaces the second logarithm.

There is a fixed vertex $x$ and a constant $\delta>0$, independent of $p,n$, with the following stronger property. For any $m$ one can choose $m$ different regular $q_i$ as above so that for every sufficiently large regular split $r\equiv1\bmod n$ splitting the fixed old data, the vectors
$$
     f(y_{x,r,L})\big(\operatorname{ind}_{r,n}H_{q_i,x}(L)\big)_{i=1}^m,
                  \qquad L\text{ off all marked lines},                 \tag{2}
$$
span $(\mathbf Z/n)^m$. Quantitatively, for any mod-$p$ hyperplane, at least
$$
                      (\delta-1/p-o(1))\,r                              \tag{3}
$$
actual lines give vectors outside it as $r\longrightarrow\infty$ with the $q_i,p,n$ fixed. This holds for the true old neighbor weights in (1). The functions in this chart have geometrically independent Kummer classes as witnessed by disjoint private divisors with $p$-unit coefficients. Thus arbitrary rank is already present on the summands of the original two-prime matrix. The finiteness criterion of R2916 requires the complete sums in (1); their noncancellation for infinitely many distinct $p$ remains a separate issue.

## A fixed rational frame for every first-prime angle

Let $D$ be the definite quaternion algebra and use a fixed splitting $D\otimes_{\mathbf Q}K\simeq M_2(K)$ in which the original torus acts diagonally. It is integral away from finitely many places in the chosen spherical frames. Shrink the fixed old compact open modulo center to remove projective stabilizers. If necessary also impose a fixed principal congruence marking away from $2,3,5$ such that the two CM orientations differ in this old marking. For example take a good auxiliary prime $t>3$, keep an integral unshifted torus frame there, and impose scalar reduction on the old local level. Choose an old integral $K$ element with distinct conjugates modulo $t$. Refining the old torus conductor and tracing the unchanged vector multiplies the periods by a fixed index, a unit at every sufficiently large $p$. No angular level at a variable prime is added by this refinement.

Choose an adelic representative $g_x$ for each old vertex, trivial outside a fixed finite set. At fixed $q$ take all old and downward angular data $t_0=(h,u)$, $u\in\mathbf F_q^\times$, with the same fiber multiplicities as in R2684. An old order with units $\{\pm1\}$ has precisely $q-1$ downward labels; the customary quotient by the fixed unit index gives the same large-primary assertion. Denote the corresponding adele by $g(t_0)$. All torus class representatives here may be chosen local units, trivial away from the old conductor and $q$, since $K$ has class number one. In particular their projection to a fresh bare $r$-angle is trivial. Choose
$$
                g(t_0)=\gamma_{t_0}g_x k_{t_0},
                \qquad \gamma_{t_0}\in D^\times(\mathbf Q),
                     \quad k_{t_0}\in U
$$
up to center. There is no dependence on $r$. For all sufficiently large $r$ in the chosen split orientation, the matrices are integral projective units at $r$, and $k_{t_0,r}=\gamma_{t_0}^{-1}$ projectively. Use at $r$ the line $v$ in the split torus coordinate, with the reference descending line $1$ and horizontal lines $0,\infty$. Consequently the $r$-neighbor with descending angle $v$ in the orbit above $t_0$ is exactly the neighbor of $x$ marked by $L=\gamma_{t_0}^{-1} v$. Thus in this chart its original angular index is the index of the Möbius function
$$
                    \phi_{t_0}(L)=\gamma_{t_0}L\in K(L).
$$
An opposite consistent choice of diagonal coordinates inverts all the indicated angular indices; use the same coordinates for (1). Projective neatness removes the arbitrary old vertex stabilizer. A simultaneous change of the chart at $x$ changes every function and line there by the same projective substitution.

Let $m_{t_0}$ be $g_h$ times an integer lift of $\operatorname{ind}_{q,n}(u)$. Set
$$
              H_{q,x}(T)=\prod_{t_0:\,x(t_0)=x}\phi_{t_0}(T)^{m_{t_0}},
 \qquad
              H^*_{q,x}(L)=
                 \prod_{\substack{t_0:\,x(t_0)=x\\
                                  \phi_{t_0}(L)\ne0,\infty}}
                                     \phi_{t_0}(L)^{m_{t_0}}.
$$
Empty products are one. At a horizontal line the weight belonging to that particular $t_0$ is absent, while all its other valid factors retain their actual values. This prescription also handles a coincident reduction by omitting each invalid factor separately. Finite exceptional places of the fixed rational frames are excluded. Summing first over the $r$-neighbors at each first-prime label and then collecting equal $(x,L)$ proves (1). Changing an integer lift changes the corresponding function by an $n$th power with the same marked prescription.

## Private horizontal marks in one chart

The oriented marks $\gamma_{t_0}^{-1}0,\gamma_{t_0}^{-1}\infty$ in $\mathbf P^1(K)$ record the two eigenlines of the rationally conjugated embedding $\gamma_{t_0}^{-1}K\gamma_{t_0}$ at $x$. For the same $q$, coincidence of two zero marks means that the relative rational quaternion fixes one original eigenline. It then fixes its conjugate eigenline as well, by the rational quaternion descent on the two CM eigenspaces. It is diagonal and belongs to $K^\times$. The two original labels are therefore the same torus double coset, since their remaining difference belongs to the old right level. The same assertion holds for two pole marks. For a zero mark to be a pole mark, the relative rational element must induce conjugation on $K$. This is excluded by the fixed principal orientation marking: in the $g_x$ frame at the added old prime, each embedding is conjugate to the same marked embedding by a scalar modulo that prime. Its composition with nontrivial CM conjugation does not have that marked reduction. A fixed repeated fiber in an unreduced presentation is counted with its old multiplicity.

Marks from different $q_i$ cannot coincide even as unoriented pairs. At $x$, intersect their rationally embedded quadratic algebra with the fixed local vertex order. At the first prime $q_i$ the downward lattice has multiplier order $\mathbf Z_{q_i}+q_i\mathcal O_{K,q_i}$, whereas for a packet at another conductor $q_j$ the lattice has the maximal split order there. This can also be seen directly by reducing a lattice line with both split coordinates nonzero: an integral diagonal multiplier preserves it exactly when its two entries agree modulo $q_i$. Equality of one marked rational eigenline identifies the rational quadratic algebra as above, contradicting the different local orders. For any fixed finite set of first primes the resulting distinct marks have distinct reductions away from finitely many further places.

Choose an old label $h$ in a reduced-norm fiber on which $f$ is nonzero somewhere. Such a fiber exists among those reached by the old packet: the nonzero minimum cyclic period on primes splitting the fixed old data in R2912 supplies a nonzero value in one of them. This observation only fixes the old fiber once. The same choice is also available after taking the fixed regular old support used in R2872, although it is unnecessary here. All three possible old cubic weights for our chosen $\lambda$ are nonzero. Fix one vertex $x$ of this norm fiber.

For large $q$ splitting the old data, a positive proportion, bounded below independently of $q$, of the $q$-neighbors of the old vertex of $h$ arrive at $x$. Indeed the fixed definite module has one-dimensional part consisting of reduced-norm characters. On the same norm fiber its Hecke average for the indicator of $x$ has a fixed positive main coefficient times $q+1$, with $O(\sqrt q)$ error by Jacquet–Langlands and the weight-two Ramanujan bound on the fixed cuspidal module. The two horizontal lines cost at most two. Of the $q-1$ descending angles only $(q-1)/p$ have first index zero modulo $p$. For $p$ sufficiently large relative to this fixed positive proportion, and for any large $q\equiv1\bmod n$ in the required old splitting and regular class, there is therefore a label arriving at $x$ with $p\nmid m_{t_0}$. There are infinitely many such $q$ at every prescribed finite depth by the $-I$ CM baseline. Pick any $m$ sufficiently large distinct ones. For each $H_{q_i,x}$ one of its own marked zeros then has order prime to $p$, and all the other functions are units there. These witnesses prove independence modulo $p$ over $\overline K(T)$ and after all sufficiently large good reductions. In particular, at every order $n=p^a$ they give the full geometric product Kummer group by the same valuations.

## True nonzero neighbor weights

Let $\delta$ be the mass proportion of the support of $f$ in the chosen norm fiber. It is positive. For $r$ in the old splitting class, the number of outgoing lines from $x$ with $f(y_{x,r,L})\ne0$ is $\delta(r+1)+O(\sqrt r)$ by the same fixed Hecke estimate for the support indicator. Take $p$ larger than every nonzero absolute value of the fixed integral table. All those weights are units at $p$.

For a nonzero row $\alpha\in\mathbf F_p^m$, the rational function $\prod_i H_{q_i,x}^{\alpha_i}$ on the reduced line is geometrically not a $p$th power, using its private valuation. For $r\equiv1\bmod n$ the number of directions avoiding the fixed marks for which its value is a $p$th power is
$$
                             r/p+O_{p,q_1,\ldots,q_m}(\sqrt r).
$$
For example this follows by applying the Weil bound to the geometrically connected cyclic Kummer cover and dividing by $p$ on the unramified fibers. One may take a common constant over the finite set of nonzero $\alpha$. Remove these directions and the finitely many marks from the actual nonzero-weight set. This proves (3) for every hyperplane. The mod-$p$ reductions of (2) therefore span the entire space, and lifting a nonzero $m$-rowed minor modulo $p$ gives full span over $\mathbf Z/n$. This establishes the claimed local rank for the same weighted summands that appear in (1).
