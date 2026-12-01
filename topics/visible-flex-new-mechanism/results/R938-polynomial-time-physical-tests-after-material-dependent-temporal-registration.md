# Exact-time tests after a material-dependent clock on the complete double-pole motion

Take one physical helical edge from [the eight rational controls](R938-a-double-time-pole-and-eight-positive-rational-controls-on-the-helical-sphere.md). Use its [material-dependent time clock](R938-material-dependent-time-clocks-on-the-complete-rational-motion.md) $u=t+t(1-t)a(p)$, where $t\in[0,1]$ and $\|a\|_\infty<1$. This note supplies time polynomials for the **new actual Cartesian surfaces**. The ordinary edge subdivision or the subsequent physical $S_5$ clock preserves coverage of all values of $t$. It does not preserve the degree in the final physical time.

For the old numerator $P_7(u,p)$ of degree at most seven in $u$, write $P=P_7(u(t,p),p)$, $Q=1+u(t,p)^2$. Then $Y=P/Q^2$. The ordinary polynomials $P,Q$ in $t$ have degrees at most $14,4$. Each material derivative up to second order of these two polynomials still has this same degree bound, since the material valuation only differentiates their coefficients in $t$. At a true material point define
$$
A_i=Q P_i-2P Q_i,\qquad
B_{ij}=Q^2P_{ij}-2Q(P_iQ_j+P_jQ_i+P Q_{ij})+6P Q_iQ_j .
$$
Direct quotient differentiation gives $Y_i=A_i/Q^3$ and $Y_{ij}=B_{ij}/Q^4$. Their numerators have degrees at most $18,22$. In particular, for each sign, the two by two polynomial matrix
$$
\big[\langle A_i,A_j\rangle\big]-(1-\eta)Q^6g,\qquad
(1+\eta)Q^6g-\big[\langle A_i,A_j\rangle\big]
$$
has degree at most $36$. Both must be positive semidefinite on the whole time interval for the requested relative operator tolerance at that material point. Positive semidefinite Bernstein coefficient matrices suffice on any cell. If the matrices are strictly positive definite on the compact interval, repeated subdivision into short intervals eventually makes all coefficient matrices positive definite by uniform convergence of the restricted coefficients to point values.

For a material direction $v$, set $A_v=v^iA_i$, $B_{vv}=v^iv^jB_{ij}$ and $C=A_1\times A_2$. $C$ has degree at most $36$ and $|C|^2>0$ means regularity. With $\tau>0$, both signs of the normal-curvature bound for every material line are equivalent to
$$
 |C|^2 |A_v|^4-\tau^2Q^4 (C\cdot B_{vv})^2\ \ge0 .
$$
Indeed $I(v,v)=|A_v|^2/Q^6$ and $II(v,v)=C\cdot B_{vv}/(|C|Q^4)$, up to the chosen normal sign. The displayed polynomial has degree at most $144$ in $t$ and is homogeneous of degree four in $v$. Either chart of $\mathbb{RP}^1$, namely $v=(1,z)$ and $v=(z,1)$, with $|z|\le1$, suffices together with the other. Interval Bernstein signs on these two rectangles thus test both principal curvatures over the entire time cell.

Now use two potentially different material clocks at $p_i,p_j$. Put
$$
L=P_jQ_i^2-P_iQ_j^2 .
$$
Here the subscripts on $P,Q$ denote *values at the labels*. This two-point polynomial has degree at most $22$ and is $Q_i^2Q_j^2(Y_j-Y_i)$. The two signed rolling-ball conditions sourced at label $i$, with either normal, reduce exactly to
$$
|C_i|^2 |L|^4-4\tau^2 Q_i^4 Q_j^4(C_i\cdot L)^2\ \ge0 .
$$
Its degree is at most $160$. The reverse direction uses $C_j$ and the same squared terms in $L$. For labels required to be spatially distinct, also verify $|L|^2>0$. Distinct labels with a provably common material point are handled by the actual domain identifications. An exact computation on frozen dyadic input controls proves such polynomial statements for those inputs. It cannot turn rounded charts or approximate spatial integrals into the true continuum material position. To use all near-labelled comparisons in a numerical update one evaluates both ordered integral moments again on their own short spatial material segments, including the clock and its true spatial derivatives at every quadrature node. These exact-time formulas independently bound discrete labelled direct comparisons; a bound for an entire material cell additionally requires enclosing that cell's coefficients.

An independent physical correction cubic in the original edge parameter, with six jets of a single material field, also fits these bounds. Add $Q^2 Z_{\rm add}$ to the numerator $P$. Its time degree is at most $8+3=11$, so the degree limit $14$ for the common numerator, its material derivatives, and all estimates above continue to hold. Such a correction may move the terminal surface. Its two true endpoint amplitudes must then be checked for the actual new Cartesian positions.

No old time certificate on a nonconstant material clock is reused. All powers were reduced using the single fixed positive factor $Q$ of the true rational position before clearing the physical inequalities, so no common denominator from one label is silently applied to its partner.
