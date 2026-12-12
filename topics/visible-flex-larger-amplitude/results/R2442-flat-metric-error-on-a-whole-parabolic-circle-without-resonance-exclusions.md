# R2442. Flat metric error on a whole parabolic circle without resonance exclusions

**Theorem.** In the smooth setting of [R2414](R2414-full-parabolic-circle-closure-with-all-six-rigid-periods-and-second-metric-jets.md), suppose that the null tangencies are simple, as in [R2418](R2418-the-first-transverse-curvature-equation-through-all-simple-null-tangencies.md). For every sufficiently close smooth target metric with zero curvature along the same circle, there is a single smooth physical collar perturbation, arbitrarily small in any preassigned finite norm on restricting the metric neighborhood, for which
$$
 \partial_n^j(Y^*e-G)|_\Gamma=0\qquad(j=0,1,2,\ldots).
$$
The whole position and oriented frame close. The original null tangencies can stay at their material labels. No nonresonance or sign of the geodesic curvature is needed. The perturbation may have support in any prescribed open collar and so preserves strict open embedding, tube and displacement margins on a compact surface under sufficiently small data changes. This concerns the entire closed interface. Flatness along the interface alone gives no exact matching on an open set.

### Formal normal development

Keep the Fermi frame, $u=A_n/A$ and put $P=A^{-1}\partial_s$. Subscripts $j$ denote ordinary normal derivatives at zero, without factorials. We seek jets obeying
$$
 E_n=PM+u(L-E),\qquad M_n=PL-2uM,\qquad EL-M^2=K_G.
$$
Choose the rank-one initial data as in R2414. Near each tangency use $x=s-s_i$, $L_0=l(x)$, $M_0=l r$, $E_0=l r^2$ with $r(0)=0$, $r'(0)=b\ne0$, $l(0)=h\ne0$. Write $U=u(s_i,0)$. At stage $j\ge1$ the two differential equations determine $E_j,M_j$ from lower levels. Write the differentiated last equation as $E_0 L_j=B_j$, where
$$
 B_j=(K_G)_j+\sum_{i=0}^j{j\choose i} M_i M_{j-i}
              -\sum_{i=1}^j{j\choose i} E_i L_{j-i}.
$$
Division is smooth precisely when the constant and linear terms of $B_j$ vanish at each tangency. R2418 solves this for $j=1$, keeping $l$ unchanged. The issue is whether all subsequent requirements can be imposed without sacrificing previous ones.

### Two independent controls at every later order

For a fixed $j\ge2$ consider first $p=2j-1$, then $p=2j$. Vary the initial functions by
$$
 \delta l=a x^{p-1},\qquad \delta r=c x^p
$$
as germs at one tangency. All the lower divisions remain valid. More precisely, in the infinitesimal variation define
$$
 C_0=a,\qquad
 b^2 C_1=((p-3)b-2U)a-hp c .
$$
For $2\le k\le j$ put $d=p-2k+1$. The recurrence is
$$
 b^2 C_k=[2bd-k(b+U)-U] C_{k-1}-(d+2)(d+1)C_{k-2}.
$$
Then for $1\le k\le j$
$$
 \delta B_k= h b^2 C_k x^{p-2k+1}+O(x^{p-2k+2}).
$$
For $k<j$ the power is at least two and the induced change in $L_k$ is $C_k x^{p-2k-1}+O(x^{p-2k})$.

Here is the calculation. At level zero the leading changes of $(L,M,E)$ are $a x^{p-1},(ba+hc)x^p,(b^2a+2hb c)x^{p+1}$. At level one use $E_1(0)=h(b+U)$, the term $2M_0\delta M_1$ with $\delta M_1=(p-1)a x^{p-2}+O(x^{p-1})$, and $\delta E_1=[p(ba+hc)+Ua]x^{p-1}+O(x^p)$. This gives the displayed $C_1$. The term $\delta E_0 L_1$ is of higher order during division.

Inductively the two differential equations give
$$
 \delta M_k=d C_{k-1}x^{d-1}+O(x^d),\qquad
 \delta E_k=[(d+2)(d+1)C_{k-2}+U C_{k-1}]x^d+O(x^{d+1}).
$$
For $d=0$ the first leading term means zero. In the second formula the derivative acts on $\delta M_{k-1}$, whose leading term is $(d+2) C_{k-2} x^{d+1}$. Derivatives falling on the fixed Fermi coefficients in the normal recursion only involve earlier, higher-vanishing variations. In $B_k$ the only possible terms at degree $d$ are
$$
 2M_0\delta M_k - L_0\delta E_k-k E_1\delta L_{k-1}.
$$
This proves the recurrence, including $k=2$. These leading coefficients are independent of the size already applied along the two variations since $h,b,U$ stay fixed. One may thus integrate the infinitesimal calculation along a finite change, inducting first through the lower divisions. Equivalently all computations can be performed with Taylor polynomials up to the coefficient being tested.

The map $(a,c)\mapsto(C_0,C_1)$ is invertible. Every step $(C_{k-2},C_{k-1})\mapsto(C_{k-1},C_k)$ has determinant $(d+2)(d+1)/b^2>0$. Hence **the last row cannot vanish**, even if its $c$ coefficient vanishes. Use the row for $p=2j-1$ to annul the constant, then that for $p=2j$ to annul the linear term without touching the constant. For definiteness choose each increment along the transpose of its row. These are new coefficients of $l,r$ each time. The recursion preserves the old germs at identical inputs. It is continuous to every fixed finite order at the old data.

### Realization on a single physical collar

At each of the finitely many tangencies realize the resulting Taylor series for the two changes by smooth functions supported in disjoint small intervals avoiding the R2414 control arc. For clarity, a tail term $a_m x^m$ can be multiplied by a fixed cutoff at scale $\epsilon_m$ so its norms through order $m-1$ are below $\eta 2^{-m}$. For any requested finite order take the low terms first on fixed supports and require smallness of their coefficients. This gives smooth changes as small as needed in that norm. Simplicity and the original zero set persist. Close the six periods by R2414 on the remaining regular arc, leaving the germs untouched. Solve the normal recursion as actual smooth functions on the circle, dividing at each stage by the quadratic zero via the integral Taylor formula. Each fixed finite collection of resulting jets in any fixed norm is controlled by finitely many derivatives of the initial functions and metric.

Develop the position and orthonormal frame from that closed initial curve by formal normal differentiation of
$$
 Y_n=W,\quad T_n=M N,\quad W_n=L N,\quad N_n=-M T-L W .
$$
The initial tangential equations are $Y_s=AT$, $T_s=A(-uW+EN)$, $W_s=A(uT+MN)$, $N_s=-A(ET+MW)$. They propagate to every order. Indeed for the frame the two derivative matrices are skew, and equality of mixed derivatives is exactly the two Codazzi identities and $-A_{nn}/A=EL-M^2$. Thus the discrepancy of the tangential frame equation solves a homogeneous linear normal system with zero initial value. For the position use $W_s=(AT)_n$. Orthonormality propagates by skew symmetry, so the formal first form is precisely $G$.

Apply the same shrinking-cutoff construction now in $n$ to the differences of the periodic position jets from the original immersion in the target coordinates. Each high monomial is controlled with all tangential derivatives within its assigned finite norm by compactness. The finitely many low jets are small from the preceding construction and the choice of nearby inputs. This proves the theorem for an actual smooth immersion. For a compact parameter family near the same data choose the vanishing-order cutoffs using the suprema over the parameters and use the same closing controls. The construction then depends continuously in every finite spatial norm and returns the original map at unchanged data.

This argument requires smooth data or separate treatment of lower-regularity knots. Its coefficient sizes have no geometric-series bound. In particular no convergence of the formal series, uniform numerical collar width, or control of the complementary disks follows.
