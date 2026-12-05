# Eight fixed square markers and one image of the original physical jets

Use the weight-one crossed source $H$ of R65 and R97, the eight fixed prime-to-old-level Gaussian similitudes, and their center-normalized physical operators $T_i$. Write $\gamma_i=\alpha_i/\bar\alpha_i$ for the horizontal multipliers. If $u=u(z)$ and $Y_0(z)$ are the fixed Schwarz coordinate and line frame, the section is $H(u(z))/Y_0(z)$. The expansion at its marked center has fixed coefficients $h_n$ supported on positive $4\mid n$. R49 proves $h_n\ne0$ there. Operationally $T_i$ applies $u\mapsto\gamma_i u$ in the horizontal frame, including the actual line transport in the $z$-frame. Write $V_H$ for the integral physical positive jets through degree $H$ in this symmetry sector, at any sufficiently large good prime away from the eight directions. All the operators below preserve these lattices. Exclude 2,3,5,7 and the fixed denominators of the old setup. The field can be enlarged once to contain $i$.

For $v=1,\ldots,8$, choose the actual marker $b=v^2,\sqrt{-b}=iv$ in R97. Define
$$
 X_i=T_i+T_i^{-1}-2,\quad
 Q_b(x_1,\dots,x_4)=(x_1+b x_2)^2+b(x_3+b x_4)^2,\qquad
 A_v=Q_{v^2}(X_1,\ldots,X_4)+iv Q_{v^2}(X_5,\ldots,X_8).
$$
The single integral row acting on the original physical jets is
$$
                  {\cal L}_H: V_H^8\longrightarrow V_H,\qquad
                  (Y_1,\ldots,Y_8)\longmapsto \sum_v A_vY_v.       \tag{1}
$$
Throughout this note $j$ is one fixed direction and the distinguished forcing is $(T_j-1)H$, with its original compact Hodge frame understood.

**The eight coefficients.** As a polynomial in $v$, the coefficients in increasing order are
$$
 X_1^2,\ iX_5^2,\ 2X_1X_2+X_3^2,\ i(2X_5X_6+X_7^2),\
 X_2^2+2X_3X_4,\ i(X_6^2+2X_7X_8),\ X_4^2,\ iX_8^2.         \tag{2}
$$
The Vandermonde at $1,\ldots,8$ has determinant a unit at the primes in question, so the eight operators and (2) generate the same ideal. Over every residue field their sole common zero in the $X_i$ is the origin. Indeed the two end squares in each block give $X_1=X_4=0$, and then the other two equations give $X_3=X_2=0$, and likewise in the other block. More precisely, for each four-variable block give the two middle variables weight 2 and the two end variables weight 1; use a graded weighted monomial order refined by any fixed tie-breaker. The leading monomials of the four displayed monic generators (after removing $i$) are the four respective pure squares, and they are all mutually coprime across both blocks. For any pair with leading monomials $u,v$, write the generators $u+f,v+g$. The $S$-polynomial $vf-ug=f(v+g)-g(u+f)$ reduces below $uv$, proving Buchberger's criterion over the coefficient field, or over the localized integer ring by monic division. The standard monomials are thus the 256 square-free monomials. As the generators are homogeneous quadrics, every monomial of total degree at least 9 belongs to the ideal; in particular $(X_1,\ldots,X_8)^9$ is contained in it. The common-zero and Vandermonde assertions alone suffice for the arithmetic conclusions.

**The joint image at any true ordinary or inert physical jet.** At the chosen completion let $m=p-1$ at an ordinary place, $m=p+1$ at an inert place. In the inert case work on the smooth compact deformation disk of R75/R97 in its unramified quadratic frame. Let $\epsilon_i\in\mu_m$ be the Teichmüller components of the true rotations. The wild components generate a procyclic closed group. Choose its generator $g$ among the components of minimum wild valuation (possibly inverted), put $l_i=\log\langle\gamma_i\rangle/\log g\in\mathbf Z_p$, and $A=\sigma_g-1$; some $l_i$ is a unit. Use the actual integral tame idempotents, including the line normalization, so $T_i=\chi(\epsilon_i)(1+A)^{l_i}$ on a projected block. These operator series define endomorphisms of every finite physical jet: $A$ is strictly triangular modulo $p$ since the wild action fixes the center, acts as the identity on its tangent and on the graded line, and the jets have finite length. This also applies on every strict ordinary disk via the unit substitutions of R98. Taking the finite unramified coefficient extension for the idempotents commutes with the image calculation by faithful flatness.

If $\chi(\epsilon_i)\ne1$ for at least one $i$, the residues $X_i(0)=(\chi(\epsilon_i)-1)^2/\chi(\epsilon_i)$ are not all zero. By (2) at least one $A_v(0)$ is a unit. Hence on this block the map (1) is onto: the selected $A_v$, as an operator series in $A$ with unit constant, has an integral inverse. The choice of $v$ can depend on $\chi$ and on the place. If every $\chi(\epsilon_i)=1$, all $X_i$ are divisible by $A^2$ in the operator ring, and $X_i/A^2$ has constant $l_i^2$. Since at least one $l_i$ is a unit, (2) gives a $v$ for which $A_v/A^4$ has unit constant. Consequently (1) has the exact cokernel
$$
                 \bigoplus_{\chi:\,\chi(\epsilon_i)=1\ \forall i}
                       V_{H,\chi}/A^4 V_{H,\chi},                  \tag{3}
$$
with the sum restricted to sectors actually present. The formula uses the real wild generator, including any common Wieferich depth. It does not replace $A$ by an infinitesimal generator divided by its logarithm.

**Exact large prime Smith calculation.** In the range $p>H+1$ the genuine change from the physical parameter and Hodge frame to the horizontal jet basis is integral triangular with unit diagonal, by the fixed regular Gauss–Manin system of R65/R97 (at the excluded finite set the claim is not made). For $4\mid n,\ 0<n\le H$, write $a_{v,n}=A_v(\gamma_1^n,\ldots,\gamma_8^n)$. Then, in an unramified good normalization $v_w(p)=1$,
$$
 e_n:=\min_{v=1}^8 v_w(a_{v,n})=4\min_{i=1}^8 v_w(\gamma_i^n-1).
                                                                    \tag{4}
$$
Indeed $x_i=(\gamma_i^n-1)^2/\gamma_i^n$ have minimum valuation $2d$. Divide all $x_i$ by a uniformizer to the power $2d$; the reduced vector is nonzero, some quadratic $A_v$ is then nonzero by (2), and all are integral. Thus (1) has one cyclic quotient of length $e_n$ for each $n$, and appending the single original column $(T_j-1)H$ reduces the valuation of the ideal of maximal minors by precisely
$$
                 \max_{4\mid n,\;0<n\le H}
                     \bigl(e_n-v_w(\gamma_j^n-1)-v_w(h_n)\bigr)_+ . \tag{5}
$$
In fact this is the length of the cyclic submodule generated by that column in the unreduced cokernel, not the sum of its individual coordinate lengths. The fixed positive-sector rank equals the number of such $n$ in characteristic zero since the eigenvalues of each scalar are nonzero there. For global index budgets local lengths have weights $[k_w:\mathbf Q_p]\log p/[k:\mathbf Q]$. R97's finite-rank collision estimate for eight independent directions gives $O(H^{1+1/8})$ for the corresponding sum of the ambient lengths (4) at these large primes outside fixed bad support. Equation (5) retains the true numerator. No lower bound for that total follows from the ambient estimate.

**The ordinary bounded, full-annulus image.** Here take $\kappa=1+p$, $d_i=\log_\kappa\langle\gamma_i\rangle$, $t=\min_i v_p(d_i)$, and $A(T)=(1+T)^{p^t c}-1$ with $c\in\mathbf Z_p^\times$ determined by $g$. On units set
$$
 P_\chi(T)=M_{137,\chi}(T)M_{219,\chi}(T),\qquad
 E_{\chi,j}(T)=\chi(\epsilon_j)(1+T)^{d_j}-1 .
$$
These are the actual marked functions in R65 and the R98 ordinary disk supplement. The unit-annulus image ideal of the row is the whole $O[[T]]$ on every nonhidden character and exactly $A(T)^4 O[[T]]$ on every hidden character. To see this substitute $A(T)$ for the operator variable in the preceding integral power series proofs. Therefore existence of a bounded integral eight-tuple solving the one original forced equation at this place is equivalent to
$$
 \operatorname{ord}_{T=\xi-1}P_\chi(T)\ \ge 3
 \quad\text{for all }\ \chi(\epsilon_i)=1\ (\forall i),\qquad
                          \xi^{p^t}=1 .                           \tag{6}
$$
On such a character, $E_{\chi,j}$ vanishes to order exactly one at each root of $A(T)$, since $d_j\ne0$ and $p^t\mid d_j$ in $\mathbf Z_p$. The roots are distinct. The polynomial $(1+T)^{p^t}-1$ is distinguished and differs from $A(T)$ by an integral unit. Integral distinguished division proves (6), including its exact sufficiency. For necessity one can equivalently assume an eight-tuple analytic on the full open physical ST disk: apply the distributional intertwining proof of the R98 ordinary disk supplement to each summand. This supplies an analytic quotient by $A(T)^4$ on the hidden characters, which enforces the same root multiplicities. The converse constructs bounded solutions.

For clarity, choose a unit component preimage in the indicated scalar for each sector, adding all sectors with the true tame projectors. On annulus $p^h\mathbf Z_p^\times$, transport the same eight preimages by the actual $c_h[\delta^h]_*$ of R65, where $\delta=\pi/\bar\pi$ and $c_h=\sum_{a=0}^h a_{137}^a a_{219}^{h-a}$ with the original local unit factors. Center by evaluating each transported measure on $\varphi-\varphi(0)$ and summing over $h$; boundedness and continuity make the sum converge. The eight measures have zero total mass. Their image and the centered forcing agree on every punctured annulus by unit-substitution equivariance, and both have zero total mass. This removes the possible residual atom at zero. If the true $\mu_4$ symmetry needs to be imposed on the resulting tuple it is projected integrally, commuting with all the rotations. This proves (6) for the full compact ordinary source with its actual frame.

At $t=0$ and when the true rotations generate the tame quotient on supported characters, (6) reduces to order at least three for the principal product. Simultaneous usual infinitude forces order at least four by R86 and R90. A third-order or fourth-order image condition alone does not establish simultaneous infinitude. Each division above takes place in a local joint image; no single $v$, no fixed number-field preimage tuple, and no transfer of a single inverse's nonalgebraicity is asserted.



## Registered inputs and limits

The operators and original physical lattices are those of [R97 fixed scalar](R97-supplement-one-fixed-fourth-order-scalar-and-its-uncovered-cost.md), commit `295330a26fd71d5a42b435b6d23d7da185287eff`, and its native-lattice supplements. The full ordinary distributional comparison is [R98 ordinary disk](R98-supplement-the-full-ordinary-disk-and-marked-mellin-divisibility.md), commit `9d69e7cf8140f53fea9b076c2a0050a68ea1cc3e`. All original numerator factors and nonunit annuli remain fixed. The attached [multi-branch scope audit](../notes/eight-marker-adelic-multibranch-scope.md) records why this same local joint image does not establish the all-place hypotheses of an algebraicity theorem for eight fixed inverses.
