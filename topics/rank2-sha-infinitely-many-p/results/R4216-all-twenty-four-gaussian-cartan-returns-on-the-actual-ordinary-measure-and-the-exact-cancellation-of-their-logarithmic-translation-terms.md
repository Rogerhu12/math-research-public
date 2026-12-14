# R4216 — All twenty-four Gaussian Cartan returns on the actual ordinary measure and the exact cancellation of their logarithmic translation terms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-all-twenty-four-gaussian-cartan-returns-on-the-actual-ordinary-measure-and-the-exact-cancellation-of-their-logarithmic-translation-terms.md)。以下保留全部证明正文。

# All twenty-four Gaussian Cartan returns on the actual ordinary measure and the exact cancellation of their logarithmic translation terms

Use the twelve maps $u_q(k)=z(M(q)k)$, the signs $d_q$ and the ordinary measure $\mu_+$ of the [fixed degree-twelve formula](../notes/2026-12-14-one-fixed-degree-twelve-rational-function-with-disjoint-gaussian-zeros-and-poles-gives-the-actual-minus-thirty-nine-ordinary-first-moment.md). Mark $p=\pi\bar\pi$ with $v_p(\pi)=1$. On $\mathbf Q_p^\times$ extend $\ell=\log_p/\log_p(1+p)$ by $\ell(p)=0$. For integral $r$ put
$$
 A_q(r)=\{k:v_p(u_q(k))=r\},\qquad M_q(r)=\mu_+(A_q(r)),\qquad
 I_q(r)=\int_{A_q(r)}\ell(u_q(k))\,d\mu_+(k).
$$
All annuli here are compact open. Write $I(r)=\sum_q d_q I_q(r)$, so the genuine derivative in the linked formula is its specified nonzero scalar times $I(0)$. There is a common $m\mid12$ with
$$
 I_q(r+m)=\alpha^{|r|-|r+m|}
      \{I_q(r)+m\,\ell(\pi/\bar\pi)M_q(r)\},\qquad
 I(r+m)=\alpha^{|r|-|r+m|}I(r).                                      \tag{1}
$$
The second equality follows from a two-label correlation on the actual old table. Both equalities concern the complete analytic integrals on the indicated annuli.

## Actual translations on the study tree

Identify $qI_+$ with the subideal $D=D_{w,l}$ of norm $39$. Left multiplication by $\pi$ away from $p$ acts on its two marked lines by multiplication in the respective tori. At $13$ the ratio is $\pi/\bar\pi$ on the row slope and at $3$ the trace covector is divided by $\pi$. The group acting on the pair is $\mathbf F_{13}^\times\times(\mathbf F_9^\times/\mathbf F_3^\times)$ of exponent $12$. At two $\pi$ is a unit of $\mathbf Z_2[i]$ and at all other places away from $p,3,13$ the ideal is the standard lattice. For $m$ the order of the old pair translation the element $h_q=q^{-1}\pi^m q$ therefore preserves $I_+$ at every finite place away from $p$. At $p$ it multiplies $u_q$ by $(\pi/\bar\pi)^m$. In the study tree its axis contains the base vertex since $M(q)\in\mathrm{GL}_2(\mathbf Z_p)$.

Any sufficiently small residue ball on $A_q(r)$ is based on a directed edge off the axis, issuing along a path with its last axial vertex at signed position $r$ from the base. Its translate under $h_q$ is based on the corresponding edge at depth shifted by $|r+m|-|r|$. The endpoint and parent signs are unchanged: multiply globally by $h_q$ and, if necessary, a rational power of $p$ to adjust the study homothety, which changes no other local lattice. Thus its mass changes by $\alpha^{|r|-|r+m|}$ by the ordinary edge formula. This works also at $r=0$, and across the base when $r<0<r+m$. Applying it to every refinement gives the first identity of (1), with the actual unit logarithm on the entire ball.

## The signed two-label correlation

Write $P=(l,w)$ with $l$ now the nonzero finite slope at $13$ and $w$ the trace covector at three. Let $f(P)=\epsilon([D_{w,l}])$, $c(P)=\xi(l/t_+)\zeta(w)$, and $F(l)=\sum_w\zeta(w)f(l,w)$. The true thirteen table gives
$$
 \sum_P c(P)f(P)=0,\qquad
 \sum_P c(P)f(P)f(gP)=0                                               \tag{2}
$$
for every translation $g:(l,w)\mapsto(al,bw)$ in the two old tori. For the first identity the two active quartets have equal and opposite total contributions in the [index-one shell calculation](../notes/2026-12-14-vanishing-of-the-entire-shallow-tame-trace-and-a-private-gaussian-prime-in-the-genuine-unprojected-first-derivative.md). We prove the second explicitly.

Let $H=\mu_4\subset\mathbf F_{13}^\times$. The four inactive rows are precisely $H$: the maps to $I_1$ have first component $3u$ and second component $2$ up to units, giving $2/(3u)$, with $2/3=5\in H$. On this coset $f(l,w)=c_0\theta(w)$ with the same sign $c_0$ at all four rows. Indeed the transported map on the column at three is purely conjugate-linear, with conjugate-linear coefficient $2\eta$ up to Gaussian units, $\eta=c/t$ as in the linked measure construction. Its quadratic norm sign is independent of the row. The other sign factor, that of $I_1$, is also fixed.

On the other two $H$-cosets $F(l)$ has real and imaginary components both nonzero, each of absolute value two, from the two norm-five packets in the linked thirteen calculation. In particular $f(l,iw)=-f(l,w)$ on these rows: the two values on each opposite pair of the four cyclic characters must differ by two to provide the two nonzero components. On either active coset $\xi(l)F(l)$ is constant, from the compensated Gaussian unit rotation of that packet. The character $\zeta$ has order four and $\zeta^2=\theta$.

When both $l,al$ are active or both inactive, replacing $w$ by $iw$ cancels the summand in the second identity of (2). The two $f$ factors change by the same sign and $\zeta(i)=-1$. When exactly one is active, first sum in $w$. The passive factor contributes a fixed multiple of $\theta(w)$, turning $\zeta(w)$ into $\bar\zeta(w)$. Thus on each complete cross coset the remaining expression is a constant times $\xi(l)\overline{F(l)}$ or $\xi(l)\overline{F(al)}$. In both cases it transforms by $\xi^2$ under $H$, and $\xi$ restricts to $H$ with order four. Its sum is zero. This exhausts the rows and proves (2).

## Axial masses

Since $c$ is a nontrivial character times a constant, $\sum c=0$ and $\sum c(P) f(gP)=0$ for all translations by (2). The indicator of the chosen $I_+$ subset is $(1-f(P))/2$. It follows that both $\sum_{f=-1}c(P)$ and $\sum_{f=-1}c(P) f(gP)$ vanish for every $g$. The same holds with $\bar c$. The left-$i$ pairs used in the twelve-map formula have identical values, including after any translation $g$ of the labels. Therefore
$$
                      \sum_q d_q=0,\qquad \sum_q d_q f(gP_q)=0.           \tag{3}
$$

Along the positive and negative rays of each axis the depth-$s$ endpoint sign is exactly $f(g_sP_q)$ for an old torus translation $g_s$ independent of $q$. Indeed first multiply by $q$ to put the lattice in $D$. Its study enlargement is now along a coordinate axis. Multiplication by $\bar\pi^s$ or $\pi^s$ restores the base study lattice and reindexes the two old lines by the corresponding Gaussian action away from $p$. Equation (3) thus cancels the weighted signs at every axial vertex. For $r\ne0$ the annulus mass is the difference of two nested axial ball masses, each an ordinary linear combination of two consecutive signs. For $r=0$ subtract the two depth-one axial masses from the full mass $(\alpha-\alpha^{-1})\epsilon(I_+)$. Hence $\sum_q d_q M_q(r)=0$ for every integer $r$, proving the second identity of (1).

Individual translations have the explicit logarithmic increment in (1). On the full original row it cancels even before any limiting process. The integrals left over in (1) retain the complete unit parts on off-axis branches. In particular a nonzero value of $\ell(\pi/\bar\pi)$ alone gives no nonzero value of the original $I(0)$.
