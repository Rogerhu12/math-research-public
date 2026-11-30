# A genuinely new conductor-$p^3$ horizontal test for the opposite cusp

**会话核验：2026-11-30。** 接续[原固定负二完整尖点反射](R1082-fixed-minus-two-complete-cusp-reflection-and-standard-reader.md)。此处的 p³ 新项是实际三边路径上的整函数，完整同一 scalar/tame 物理模型保持不变。根核双 endpoint trace、真 reversal、整提升与全 good-away 投影；非零函数与完整周期非零严格区分。

Keep the physically contracted, marked $L=\mathbf Q(\sqrt{-2})$ scalar packet and hypotheses of the reflection formula (1)–(6). In particular the fixed model uses $E_{274}$, the true dyadic toric line, the complete $137$ test, and a common integral good-away idempotent $\mathcal P$. Work first at its primitive norm and, when transposing $\mathcal P$, on the full good-square orbit with the prescribed tame transports. The study prime splits in $L$ and is prime to all orders in this good orbit. The local torus character is trivial in this physically twisted model. The two running orientations are summed and the complete Picard masses are those of the original marked integral.

There is an integral function $Z$ on genuinely nonbacktracking three-edge paths of the scalar definite graph, with both of the following properties.

1. Its two **integer** endpoint trace maps to paths of length two vanish, and path reversal fixes $Z$. Its projection $\mathcal P Z$ still has these properties and is nonzero modulo $p$ as a function. Thus in characteristic zero it belongs to the exact conductor-$p^3$ part at the study prime with positive local Atkin–Lehner sign.
2. If $v_\lambda(t_p)\ge2$, the physical first opposite-cusp residue at the fixed split packet is the reduction of the full horizontal toric evaluation of $\mathcal P Z$:
$$
                  B(L)=\mathcal T_{L,3}(\mathcal P Z)\bmod p .
 \tag{7}
$$
In $\mathcal T_{L,3}$ each marked $(w,X)$ is evaluated on both horizontal segments of length three with $w$ as first midpoint. Keep the two noncompact $p$-torus translates as well as the common good, bad and infinite data. Different permissible edge charts give the same right-hand side under the hypothesis of (7). Nonvanishing of $\mathcal P Z$ as a function is unconditional within this fixed setting. The complete period in (7) requires its own evaluation.

## The two eigenlines at the next precision

Write $a,c$ for the residual eigenlines of the $p$-unit $X$, write $A,C$ for their true length-two eigenline lifts, and use the same letters in square brackets for primitive generators. Pick an arbitrary extension to these flags of the allowable scalar frame choices. At a first line $e$ use its fixed lift $v_e$. Set
$$
 K_w(A)=\sum_{e\ne a} h_e q([A,v_e]).
$$
It is a function of one actual two-edge flag. In particular its horizontal evaluation is bounded on the projected module by the same $p^{-1}P_L^\tau$ estimate as the horizontal ordered-pair test. Recenter a two-edge horizontal path at its middle vertex to obtain the ordered pair. This is a bijection of complete marked oriented paths including the two horizontal translates.

For a root $s$ of $s^2=-\det X$, the exact eigenline factorization into the two determinants gives
$$
 \begin{split}
 \sum_{e\ne a,c}h_e q(l_e(X))
  ={}& K_w(A)+K_w(C)-(h_a+h_c)q(2s)\\
 &+h_a q\!\left(\frac{[A,C]}{[v_a,C]}\right)
   +h_c q\!\left(\frac{[A,C]}{[A,v_c]}\right)
       \pmod p .
 \end{split}                                                    \tag{8}
$$
Indeed $l_e(X)=\pm2s[A,v_e][C,v_e]/[A,C]$. In the sum $T_ph=0$ gives $\sum_{e\ne a,c}h_e=-h_a-h_c$. The two omitted terms of $K_w(A),K_w(C)$ give exactly the two denominator corrections displayed. No derivative has been approximated by dropping a horizontal term. The middle $q(2s)$ term vanishes after the full signed old horizontal period at each norm. Under the hypothesis of (7) the first two terms vanish after the full projection by the integral two-edge bound. The remaining two are copies, in the two directions, of the same expression on the oriented segment
$$
               (w_c,w,w_a,w_A).
$$

## The two affine coordinates of a middle edge

Choose an integral oriented basis of the lattice at $w$ adapted to $a$, so $a$ is the first coordinate direction. The line $c\ne a$ has residue $(r,1)$. At the other end of the middle edge a continuation through $a$ has $A=(1,pk)$ modulo $p^2$, up to its generator unit. Here $r,k\in\mathbf F_p$ are respectively coordinates on the $p$ possible initial and terminal vertices. For the correction with coefficient $h_a$ in (8), fixing the normalization of $v_a$ to $(1,0)$ and the displayed first coordinate of $A$ to one gives
$$
           [A,C]/[v_a,C]\equiv 1-p k r\pmod {p^2}.
$$
Only the residue of $C$ is needed. Returning the original generator of $A$ multiplies this expression by a unit depending on $A$ alone. Varying the lift of $v_a$ also adds at most a function of $r$ and a constant on the central edge. Thus the correction is $h_a r k$ up to the sum of an integral mod-$p$ function of the left two-edge segment and one of the right two-edge segment. The same assertion with $a,c$ interchanged covers the other term of (8).

A change of adapted basis by $\left(\begin{smallmatrix}u&v\\p d&t\end{smallmatrix}\right)$ carries the two residue coordinates to affine coordinates with slopes $u/t$ and $t/u$, or their two inverses if the basis change is written contravariantly. In particular their product of slopes is one. The coefficient of $r k$ in these assertions is independent of the adapted basis. More explicitly the mixed finite difference between $(r,k),(r',k),(r,k'),(r',k')$, divided by $(r-r')(k-k')$, is $h_a$. A function with zero mixed difference for every rectangle is a sum of functions of the two individual variables. This is an integral assertion over $\mathbf F_p$, by fixing one origin in each variable and subtracting the two restrictions. Over the actual graph the origins or the resulting decomposition may first be chosen on representatives; averaging over each actual finite stabilizer, of order prime to $p$, gives functions on the two path spaces with the fixed tame action. They admit integral lifts there. Their complete horizontal toric evaluations on localization vanish modulo $p$ by the same two-edge bound. This step allows arbitrary affine translations, without allowing an independent change for each CM matrix.

## A characteristic-zero lift with both traces zero

On every oriented middle edge choose the preceding pair of adapted charts, and write $[r],[k]\in\mathbf Z_p$ for the multiplicative Teichmüller lifts, with $[0]=0$. Define $Z^\to=h_a[r][k]$ on the associated path, with the endpoint value transported in the fixed scalar model. Average the initial choices on actual stabilizers if necessary. The marks and their full scalar test are independent of $X$. On each fiber obtained by varying the initial vertex with the other two edges fixed, its sum vanishes exactly because $\sum_{r\in\mathbf F_p}[r]=0$. The same holds for the terminal vertex and the $k$-sum. The averages preserve these identities. Now put
$$
                         Z=(Z^\to+\mathsf w Z^\to)/2 ,
 \tag{9}
$$
where $\mathsf w$ reverses the complete three-edge segment with the actual inverse transports. This is a $p$-integral expression, still with both endpoint traces zero. The complete horizontal packet is invariant under reversal. On the original ring of conductor prime to $p$, shifting its center from $w$ to $w_a$ is the true horizontal prime-ideal action; its inverse uses the opposite horizontal ideal and all labels are transported. Equivalently reverse the corresponding local split-torus segment in the full adelic integral and exchange its two orientations. Both operations preserve the full mass for the trivial physical toric character. Thus (9) has the same complete period as $Z^\to$, with the factor $1/2$ exactly accounting for this averaging. Equations (8), (1)–(2) of the reflection result, and the two-edge bounds give (7). There is no assertion of separate equality of contributions from individual class representatives.

Good away-Hecke correspondences commute with these two endpoint traces and reversal. End-forgetting pullbacks from level $K_0(p^2)$ are the two degeneracy maps at level $K_0(p^3)$; the adjoints in the characteristic-zero weighted counting pairing are the corresponding endpoint sums up to nonzero constants. Their images contain the old space there. For example on each generic local irreducible of conductor exponent $c\le2$, the old translates of its newvector give the consecutive $4-c$ basis vectors, with the first and last $3-c$ obtained from the two end degeneracies. This also follows from the newvector dimension formula of Casselman, as in Schmidt, *Some remarks on local newforms for GL(2)*, Theorem 1.2.1, https://math.ou.edu/~rschmidt/papers/gl2.pdf . The one-dimensional constituents are already old. Orthogonality to both images puts $\mathcal P Z$ in the conductor-exponent-three space. Reversal is the actual local Atkin–Lehner operator in the trivial-central-character model, so its eigenvalue is $+1$. These deductions do not assert that the integral lattice decomposes into its characteristic-zero old and new parts.

Lastly the mixed finite-difference coefficient of $Z$ on a given central edge, reduced modulo $p$, is
$$
                        \frac{h(w_a)+h(w)}2
 \tag{10}
$$
with the indicated common transport. To check the sign and scale for reversal, start with basis $(e_1,e_2)$ and pass to the edge lattice with basis $(e_1,p e_2)$. Use its swapped basis $(p e_2,e_1)$ for the reverse chart. The forward continuation $(1,pk)$ specifies the initial reverse direction $(k,1)$, and the original initial direction $(r,1)$ specifies the terminal reverse lift $(1,pr)$. Thus the two affine parameters exchange with product of slopes $+1$. The general charts give the same coefficient by their reciprocal-slope transformation. On the space of mod-$p$ three-path functions whose mixed differences are a central-edge scalar times $(r-r')(k-k')$, extracting that scalar is equivariant for the full good-away Hecke operators, by transport of the two affine charts and their reciprocal slopes. Formula (10) is a sum of the two actual old degeneracies of $h$ at Iwahori level. Hence applying the full integral projector before extracting it leaves (10) unchanged. The scalar $h$ has a nonzero residue for all sufficiently large study primes. If every edge from a vertex with $h(w)\ne0$ in the residue field gave zero in (10), the spherical sum there would be $-(p+1)h(w)\ne0$, contrary to $T_ph=0$. This proves the asserted nonzero reduction of the actual localized $p^3$-new function. It does not replace its toric evaluation by the value of a mixed finite difference on an arbitrary edge.
