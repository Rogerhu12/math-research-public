# R1701 — The first nonzero split moment on all tame directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md)。以下保留全部证明正文。

# The first nonzero split moment as a single polynomial on all tame directions

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $k=\mathbf F_p$, $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $W=S\oplus kT_-=\operatorname{Sel}_p(E/F)$. Allow all the acyclic split prime directions of [the split scalar theorem](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md) at depth one. Let $\mathcal X$ be the direct sum of their one-dimensional spaces of characters over $k$, with finite supports. Write $R_\chi$ for the actual conductor trace to the degree-$p$ field $D_\chi$ for $0\ne\chi\in\mathcal X$, using the primes of its support. Let $P_\chi$ be the norm-zero completed point lattice, $z=\sigma-1$ for $\chi(\sigma)=1$, and $b(\chi)$ the $z$-order of $R_\chi$ there. Assign infinite order to zero. Assume
$$
                    h=1+\min_{\chi\ne0} b(\chi)\le(p-1)/2.
$$
This holds for infinitely many distinct $p$ by [the prime-order projections](../notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md).

Then $h$ is odd. There is a homogeneous degree-$h$ polynomial $Y$ on $\mathcal X$ with values in the **original positive** group $S$, meaning compatible polynomials on every finite set of variables, such that
$$
   Y(\chi)\ne0\ \Longleftrightarrow\ b(\chi)=h-1,\qquad
   l_\chi(Y(\chi))=0,\qquad
   Y(\chi)\ne0\ \Longrightarrow\ l_\chi\ne0,                         \tag{1}
$$
where $l_\chi$ is the first obstruction against $T_-$. The polynomial values are the actual divided trace classes up to units. They span at least two dimensions in $S$.

More precisely take $A_e=k[t]/t^e$ with $e$ equal to 2 or 3. Let $V_e(\chi)$ be $V\otimes A_e$ twisted by $\exp(t\chi)$, with the exponential truncated in $A_e$. For every $\chi,\delta\in\mathcal X$ the class $Y(\chi)$ has a finite global lift to $V_3(\chi)$ which extends over
$$
             k[t,\epsilon]/(t^3,\epsilon^2),\qquad
             \exp(t\chi+t\epsilon\delta),                           \tag{2}
$$
with leading coefficient $Y(\chi)+\epsilon\,dY_\chi(\delta)$ at $t=0$. A fixed choice at $\chi$ works for all fresh single-prime directions $\delta$ after multiplying the lift by an invertible scalar series with constant one. The finite condition is unramified at good places away from $p$ and the support, flat above $p$, and automatic at the other places. For $V_e(\chi)$ these are the usual isogeny conditions for $H_\chi[z^e]$ on the full norm kernel.

## The induced Kummer class and its lowest degree

Choose a finite set $J$ of directions, take the compositum $D$ with group $G$ and put $I=\ker(k[G]\to k)$. The fields are jointly disjoint over $F$ by inertia. Denote by $U_J$ the full marked trace to $D$ divided by the unit $\prod_{q\in J}(a_q-2)$ on completed points. Under Shapiro take its mod-$p$ Kummer class
$$
             \mathcal U_J\in H^1(F,V\otimes k[G]).
$$
Use the convention for which the coefficient action on the group algebra is multiplication by the image of the Galois element. Reversing all group indices in the moments only gives a common sign at each homogeneous degree. The class is finite for the local conditions just specified. Indeed the induced module at $p$ is obtained from the good finite flat group by unramified restriction of scalars and Kummer commutes with this induction. At a ramified conductor the residual module is acyclic, and likewise at the fixed bad places for sufficiently large $p$, hence so are all successive extensions. Every subquotient in the augmentation filtration has zero global invariants by the residual filtration.

The projection of $\mathcal U_J$ to $k[G]/I^h$ vanishes. To see this, restrict to $D$, which is injective on these cohomology groups by $V^{G_D}=0$. In the group coordinates the restriction consists of the Kummer classes of the conjugates of $U_J$, indexed up to simultaneous inversion. For each nonzero $\chi$ supported in $J$, evaluate the group variables at $\exp(t\chi)$ modulo $t^h$. Every coefficient is a linear combination of the cyclic binomial moments of indices $0,\ldots,h-1$ on the trace to $D_\chi$. The omitted conductor factors act by units, norm zero handles index zero, and all other such moments vanish by the cyclic valuation formula, since $b(\chi)\ge h-1$. In the coordinates $\log(\sigma_i)$ on $k[G]/I^h$ these evaluations substitute $t\chi(\sigma_i)$ for each variable. Since $h<p$, interpolation over $k$ detects every coefficient. This proves the projection assertion.

We have a unique preimage in $H^1(F,V\otimes I^h)$ by the absence of invariants in the quotient. It remains finite. At a good unramified place outside $p$ the inertia group acts trivially on every coefficient. At $p$ the modules and quotients are finite flat by unramified descent from direct sums of copies of $E[p]$. Flat cohomology in degree one pulls back under the submodule inclusion by the exact sequences, since points on the quotient extend over the integer ring and torsors for it inject into generic torsors by properness. Applying the coefficient evaluation
$$
      I^h\longrightarrow k[t,\epsilon]/(t^3,\epsilon^2),\qquad
   f\longmapsto t^{-h} f\big(g\mapsto
           \exp(t(\chi(g)+\epsilon\delta(g)))\big)\bmod t^3
$$
gives (2). The computation before division takes place modulo $t^{h+3}$ with $h+3\le p$. Thus it respects the order-$p$ relations, and the resulting linear map respects the twisted Galois action. It is a morphism on the unramified coefficient factors at $p$, so it preserves the flat conditions. For $\epsilon=0$ the module of length $e$ is identified with the subgroup killed by $z^e$ in the cyclic permutation module by multiplication by $z^{p-e}$ and the exponential change of variable. This is $H_\chi[z^e]$ since the augmentation is zero there and $p$ is an associate of $z^{p-1}$ on the norm kernel. The local Kummer conditions follow by good reduction or acyclicity as above.

The degree-$h$ evaluation is $Y_J(\chi)$. Over the compositum it equals the $h$th binomial moment up to a fixed sign, since all lower moments vanish. For $R_\chi=z^{h-1}Q$ this is, up to a unit, the first moment of $Q$, by successive cyclic differences modulo $p$ and norm zero. Thus it gives precisely the asserted detection of the order. Under setting a new character variable to zero, the induced Kummer class projects by the trace to the previous field. The Euler operator divided by its augmentation has constant one there, so the degree-$h$ terms agree. At higher terms the same operator multiplies the lift by a scalar series with constant one, including the harmless translation from a change of compatible marking. For a fresh direction one may undo this unit on the entire lift, which has no effect on its constant or the derivative of that constant. This proves compatibility and the assertion on fixed lifts.

## Signs and variation

The centered point is negative for reflection. Dividing by $(\sigma-\sigma^{-1})^{h-1}$ and taking the connecting map for $\sigma-\sigma^{-1}$ multiplies its sign by $(-1)^h$. Thus every value of $Y$ has sign $(-1)^{h+1}$. If $h$ were even, all values would be multiples of $T_-$. Choose $\chi$ with nonzero value and a fresh $\delta$ with unit obstruction of $T_-$ against a chosen positive vector, possible by [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). For all but at most one $s\in k$ the class $T_-$ cannot lift to the second kernel at $\chi+s\delta$, by linearity in the character. Yet $Y(\chi+s\delta)$ lifts, so it vanishes at more than $h$ values of $s$, contradicting its nonzero constant. Thus $Y$ is positive.

The same lift now shows $l_\chi(Y(\chi))=0$. This is a polynomial identity because $h+1<p$. Differentiating in an arbitrary fresh direction gives
$$
             l_\chi(dY_\chi(\delta))=-l_\delta(Y(\chi)).             \tag{3}
$$
Every positive functional occurs at a fresh prime. At a nonzero value the right hand side can therefore be nonzero, proving $l_\chi\ne0$ and giving a derivative independent of $Y(\chi)$. This derivative is a linear combination of values by interpolation. This proves (1) and the two-dimensional assertion.
