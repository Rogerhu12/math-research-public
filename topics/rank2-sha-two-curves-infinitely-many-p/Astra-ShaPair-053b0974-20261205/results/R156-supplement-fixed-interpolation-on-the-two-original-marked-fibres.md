# R156 supplement — Fixed interpolation on the two actual marked non-torsion fibres

**Status: proved.** These are exact fixed algebraic reproducing formulas for the original readings of [R156](R156-the-complete-two-dimensional-original-theta-transfer.md). The second formula retains the actual signs of the two non-torsion marks. Neither formula identifies a new marked value with the original derived Robert class.

Work with the two complete characteristic-zero sections $S_{d,Q,u}$ of the two-dimensional Hamilton trace. Use the actual signed comparison points of [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md)–[R113](R113-a-fixed-quartic-character-table-for-the-generalized-jacobian.md) on $E_{137}$,
$$
 P=(-3136/25,77112/125),\qquad
 P'=(-38025/289,2151240/4913),\qquad T=[i]P'.
$$
Transport them to $E:y^2=x^3-x$ by $(x,y)\mapsto(x/137,y/(137\sqrt{137}))$, fixing one square root in $k=\mathbf Q(i,\sqrt{137})$. We retain the names $P,T$ for the two images. Both have infinite order. Put $T_0=(0,0)$, $X=x^{-2}$. The rational function
$$
 F_{d,Q,u}(Y,Z)=\frac{S_{d,Q,u}(Y,Z)}{U(Y)^{2d}U(Z)^{2d}}
$$
has poles only at $Y=T_0$ or $Z=T_0$, with order at most $2d$ on each divisor. In this normalization $H_d(u)=c_{d,Q}F_{d,Q,u}(O,O)$, where $c_{137,Q}=-e_{137}s_{137}$, $c_{219,Q}=-2e_{219}s_{219}$. All the formulas below hold in characteristic zero before taking the angular product.

## A rational 121-point formula for the single-coordinate polynomial

The restriction $f(Y)=F_{d,Q,u}(Y,O)$ is a polynomial of degree at most 109 in $X(Y)$ for either of the two rows. Let $q_P(x)$ be the monic numerator in lowest terms of $X([11]Y)-X(P)$ as a rational function of $x=X(Y)$. This function is defined over $\mathbf Q$, since $X(P)=(137/x_{P,\rm old})^2$ and the quotient map for integer multiplication is rational over $\mathbf Q$. Its numerator has 121 distinct finite roots, precisely $X(V)$ for $[11]V=P$. Indeed $[11]$ is separable of degree 121, and two lifts with the same $X$ differ by $\mu_4$. Applying $[11]$ would give $\epsilon P=P$; infinite order forces $\epsilon=1$. The pole value $X=\infty$ corresponds to $T_0$ and is sent to infinity, since 11 is odd. The value $X=0$ corresponds to $O$, which does not map to $P$.

For $A_P=\mathbf Q[x]/q_P$, the exact Lagrange formula is
$$
 f(O)=
 \operatorname{Tr}_{A_P\otimes K/K}
       \left(-\frac{q_P(0)}{xq'_P(x)}\,f(x)\right),\qquad K=\mathbf Q(i).
$$
At each root the multiplier is the cardinal interpolation coefficient at zero; the degree of both polynomials under test is $<121$. No irreducibility assumption on $q_P$ is needed. The two original tables share this one fixed rational algebra and this same multiplier. This one-coordinate expression uses only $X$, so it identifies the two signs of a mark.

## An oriented fixed algebraic kernel in both variables

For either $R=P$ or $T$, set $n=21,\ W_R=[n]^{-1}(R)$, and $R^*=[n]R-T_0$. There is a unique differential $\eta_R$ with
$$
 \operatorname{div}(\eta_R)=n^2[T_0]+[R^*]-\sum_{V\in W_R}[V]-[O],
 \qquad \operatorname{Res}_{O}\eta_R=-1.                         \tag{1}
$$
The sum of the $n^2$ points of the fibre in the group law is $[n]R$. To see this write them as $V_0+E[n]$, sum the odd-order torsion points in opposite pairs, and use $[n]V_0=R$. Since $n^2$ is odd and $T_0$ has order two, the claimed divisor has degree zero and group sum $T_0+R^*-[n]R=O$. Abel's theorem on $E$ makes it principal. The zeros are disjoint from $W_R$ and $O$, because any coincidence would give an integer multiple of the non-torsion $R$ equal to a two-torsion point. Both $O$ and every point of $W_R$ are simple poles. Multiplying a function with this divisor by the invariant differential and fixing its nonzero residue at $O$ gives (1), over the field of $R$.

For $w_R(V)=\operatorname{Res}_V\eta_R$ and every $h\in L(2d[T_0])$, the residue theorem gives
$$
              h(O)=\sum_{V\in W_R}w_R(V)h(V).                    \tag{2}
$$
The zero at $T_0$ absorbs every pole of $h$ because $n^2=441>438$. Applying (2) separately in the two coordinates gives the exact recovery
$$
 H_d(u)=c_{d,Q}\sum_{\substack{[21]Y=P\$21]Z=T}}
           w_P(Y) w_T(Z)\,F_{d,Q,u}(Y,Z).                        \tag{3}
$$
All weights, both finite étale schemes and the old signs of the two marks are fixed before $Q,u$. The formula is a trace over their product over $k$ and the result belongs to $K$. It remains valid over good residue characteristics after excluding the fixed primes of the old data, of $21$, denominators and collisions in these two fixed schemes. Evaluations upstairs are the true arithmetic theta traces on the corresponding $[\bar\pi]$-division fibres, with the same normalized trace as at the origin. In contrast to the 121-point formula, (3) needs no individual $[i]$-invariance and no identification of $T$ with $-T$. It holds for each chosen lift before averaging.

The weights $w_T$ and $w_{-T}$ are different functions on different fibres. Either complete reproducing formula has the same value $F(O,O)$. Thus (3) preserves oriented evaluations of the original section inside the weighted sum; it does not identify any single evaluation or ratio with the $N_Q$-dependent normalized Miller function $f_{N_Q,P}(T)/f_{N_Q,P}(-T)$ of R113.
