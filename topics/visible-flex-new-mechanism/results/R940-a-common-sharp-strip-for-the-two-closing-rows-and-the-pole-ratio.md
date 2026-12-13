# A common sharp strip for the two closing rows and the pole ratio

**Proved.** At the fixed sphere of the [pole-ratio theorem](./R940-the-logarithmic-pole-ratio-has-an-independent-singular-stress-on-the-closed-Airy-sphere.md), the angular and optical rows and the logarithmic pole ratio have a simultaneous static right inverse at the **same** strip width
$$
                s_*=\tfrac12\log(1/\mu)
$$
as in the [two-row estimate](./R940-the-two-phase-inverse-at-the-anisotropic-pole-costs-only-a-polynomial-beyond-its-geometric-factor.md), with the same meaning of $\mu$ and the same phase convention. At high phase frequency $2m$ it uses three radial profiles supported in $h<r<2h$ with $h=m^{-P}/3$ for one fixed $P$. It uses only the radial-radial entry. The cost for each fixed Cartesian $C^b$ norm is bounded by
$$
                        C_b(1+m)^{P_b}\mu^{-m}.                        \tag{1}
$$
This gives a simultaneous right inverse for all three phase functions holomorphic inside the strip and smooth on its closure, with the angular mean omitted. Smoothness of the output on the accumulating annuli includes flatness at the pole. The exponent in (1) is sharp up to polynomials for tests on these annuli. We work at the differential. In particular this statement does not claim that nonlinear residuals continue to be controlled in this strip.

## A complex argument change on a punctured annulus

Use the notation, estimates (2)–(13) and radial scaling $x=R X$ of the two-row estimate. In that proof $d_0=27/4$, $\delta=10/3$, $s_m=s_*-1/m$. In place of its radial function $\eta$ take two transitions so the shift vanishes at both ends. With a sufficiently large fixed $p$ use $\eta=s_m$ on
$$
                   m^{-p}/4\le |X|\le m^{-p},
$$
and $\eta=0$ for $|X|\ge1$ or $|X|\le m^{-2p}/4$. Apply the same smooth cutoff in $J(\eta)=\int_0^\eta(1-\mu e^{2v})^{-1}dv$ and the reflected cutoff on the inner interval on logarithmic scale. This gives exactly the bound (6) there on both transitions. All fixed-order derivatives cost $m^{O(1)}$. Throughout, polynomial exponents in such bounds are independent of how large we take $P_0$ in $R=m^{-P_0}$, after fixing $p$.

The plane estimate (8) there still applies: the ratio of the two principal coefficients is bounded away from one by $c/m$ by the absolute derivative bound and $\eta$ vanishes near both ends. The construction (9)–(12) applies unchanged to $B$ and the two regular tensors. In particular on the annulus of the argument change and on the undeformed regions immediately adjoining it, the transformed $B_u$ differs from $A$ in scaled $H^2$ by at most $m^{O(1)}R^2$. This follows from the expansion starting in degree two and the shifted remainder bound (11). We use $-1\le u\le1$ and angle change $\theta\mapsto\theta+i u\eta$. For fixed Cartesian indices the fields satisfy
$$
                    (\partial_u-i\eta\partial_\theta) B_u=0             \tag{2}
$$
on the indicated region. Use of the construction on the full plane does not involve any extension of the singular stress through the origin.

Let $T$ be the new stress density from the pole-ratio theorem. Write
$$
             L=\sqrt{\det g}\operatorname{cof}T .
$$
This is a Codazzi tensor with $\operatorname{cof}B:L=0$ on the punctured region, by the stress equations in dimension two. In scaled variables take the two independent entries $11,12$ of $R^4 L(RX)$. Their leading term is the same pair of
$$
             L^0(X)=\operatorname{cof}T_0(X)
$$
with $T_0$ from (1) of the pole-ratio theorem. All fixed derivative norms of their real difference on
$$
              m^{-2p}/16<|X|<3                                      \tag{3}
$$
are bounded by $m^{O(1)}R^2$ by that theorem. The known shifted $L^0_u$ and any fixed number of its derivatives cost only $m^{O(1)}$ there. Indeed the rational factors of the two complexified powers use $1+\mu e^{\pm2i\theta}$ at shifted angles, with modulus bounded below by $1-\mu e^{2s_m}\ge c/m$. All negative radial powers cost polynomial factors in (3). This tensor solves the transformed frozen equations exactly.

## Shifting the remainder

For clarity use just a single frozen two-by-two block $\mathcal D$, the diagonal block for a Codazzi variation in (2) of the two-row proof. With transformed derivatives write it as $\mathcal D_u$. On eliminating $L_{22}$ by
$$
             L_{22}=-(B_{22}/B_{11})L_{11}+2(B_{12}/B_{11})L_{12},
$$
the scaled transformed equation for the two entries of $R^4L$ takes the form
$$
             \mathcal D_u Y=\mathcal A_u Y .
$$
Here $\mathcal A_u$ is first order. On (3) its derivative coefficients are bounded in $H^2$ by $m^{O(1)}R^2$ and its zero-order coefficients in $H^1$ by the same bound. Indeed the former are the differences of the two displayed ratios from their frozen values times transformed derivative coefficients. The latter also use first derivatives of these ratios and the scaled connection $R\Gamma$, with the same estimates by (2) and the bounds preceding it. These estimates can equivalently be made with smooth localizations to (3). In particular the product $H^2\cdot H^1\to H^1$ on the plane applies after localization. For a radial cutoff $\chi$ equal to one near the change of angle and supported in (3), we have
$$
       \|\chi\mathcal A_u V\|_{H^1}\le m^{O(1)}R^2\|V\|_{H^2(|X|<4)},
       \qquad
       \|\chi\mathcal A_u L^0_u\|_{H^1}\le m^{O(1)}R^2 .                  \tag{4}
$$
Use only the first two entries of $L^0_u$ in this equation. The cutoffs may be chosen at bounded factors of the inner and outer radii, so every fixed derivative has polynomial cost.

Use a second such cutoff $\chi_1$ equal to one near the support of $\chi$. With $Y_{\rm real}$ the two true scaled entries, set
$$
 \begin{aligned}
 V_{\rm real}&=\chi_1(Y_{\rm real}-L^0),\\
 E&=\mathcal D V_{\rm real}-\chi\mathcal A_0(V_{\rm real}+L^0),\\
 \mathcal D_u V_u&=\chi\mathcal A_u(V_u+L^0_u)+E.
 \end{aligned}                                                         \tag{5}
$$
In particular $E$ vanishes on the change of angle and is $O(m^{O(1)}R^2)$ in $H^1$. Solve for the decaying field by (8) of the two-row proof and (4). For $P_0$ sufficiently large this is a contraction with
$$
                    \|V_u\|_{H^2(|X|<4)}\le m^{O(1)}R^2 .                \tag{6}
$$
At $u=0$ it gives $V_{\rm real}$ by uniqueness. Differentiation in $u$ is legitimate by the differentiable coefficients and contraction for each $m$. The derivative $\partial_u-i\eta\partial_\theta$ commutes with the transformed coordinate derivatives, since it annihilates the transformed coordinate functions. It annihilates all transformed coefficients in their expressions using transformed derivatives by (2), and kills $E$ and the radial cutoffs. Thus the derivative of $V_u$ in this sense solves the homogeneous version of the same system. Its local $H^1$ norm and global $L^2$ gradient suffice: (4) at orders $1\to0$ follows from the same products, and the order-zero plane estimate gives uniqueness. This proves the transport identity for the singular remainder as well.

Reconstruct $T$ as a density and contract against $dr^2$ as in the pole-ratio theorem. In this reconstruction the difference from the leading term, after multiplying by $R^4$, is bounded by $m^{O(1)}R^2$ in supremum on the constant-shift annulus, by (6), the scaled coefficients and $H^2\subset C^0$. It satisfies the same transport identity, including the shifted angular projector. On each Fourier coefficient the identity is the scalar equation with multiplier $-n\eta$. Taking one of the two signs of $u$ and using $e^{-2ms_m}=e^2\mu^m$ gives
$$
      R^4\left|((T-T_0):dr^2)_{2m}\right|
                         \le m^{O(1)}\mu^m R^2,\qquad h<r<2h,            \tag{7}
$$
where $h=Rm^{-p}/3$. The argument for the two regular rows gives the original $m^{O(1)}\mu^m R^{d_0}$ remainder on these same annuli. We have used the two angular transitions to keep the real cutoff error away from the singularity and from the region of nonzero shift.

## Three simultaneous radial tests

Use the [local moment calculation](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md) with **unscaled moments** as follows. Choose three smooth weights supported in $(1,2)$ dual under $z\,dz$ to the powers of degrees $-4,\delta,2\delta$ among the list
$$
                         -4,\ 0,\ 2,\ \delta,\ 4,\ \delta+2,\ 6,\ 2\delta .
$$
Use the positive Gram matrix of all these powers with a smooth nonnegative interior bump to construct them. For each weight $w$ take
$$
         (2\pi h^2)^{-1}w(r/h)e^{-2im\theta}\,dr^2
$$
with **no** further column scaling, and multiply the new row by $h^4$. Its first entry has magnitude at least $c\mu^m(1+m)^{-C}$ by (2) of the pole-ratio proof and (7). Its other two entries are bounded by $m^{O(1)}\mu^m R^2$, since the degree $-4$ term pairs to zero. For the two regular rows the first column is bounded by $m^{O(1)}\mu^m R^{d_0}$ and the remaining two columns are their matrix of fractional coefficients times $\operatorname{diag}(h^\delta,h^{2\delta})$, with the same absolute error in each entry. This uses the Cartesian density against Euclidean area, exactly the $(r/R_g)L(e_\theta,e_\theta)$ of the regular calculation.

Eliminate the new row from the other two test columns by the first column. The extra error in each regular entry is bounded by $m^{O(1)}\mu^m R^{d_0}$ since the pivot ratios cost at most a polynomial independent of $P_0$. The leading two-by-two block has smallest singular value at least
$$
                       c\mu^m(1+m)^{-C} h^{2\delta}
$$
by the determinant estimate of the local calculation. Since $d_0-2\delta=1/12>0$, increasing $P_0$ makes the total error smaller than half this for large $m$. This proves invertibility. For the inverse bound first eliminate the prescribed third datum by a multiple of the first test. The induced changes of the other data cost at most a polynomial, since the first column of the regular block also contains $\mu^m$. Solving the remaining two rows therefore costs only a **single** factor $\mu^{-m}$ times a polynomial, including the column operations. The row normalization and all fixed Cartesian derivatives of the three tests cost at most further polynomial factors since $P=P_0+p$ is now fixed. This proves (1). The upper bounds on all three projections on these annuli also prove the restricted sharpness claim by testing a unit datum against an arbitrary radial input there.

Use the pole-ratio theorem for the finitely many remaining frequencies and the two independent means. One may increase $P$ in advance to meet any finite required lower bound on the localization exponent. For phase data smooth on the closed strip the coefficients divided by $\mu^m$ are rapidly decreasing by integration by parts on its boundary. Hence the chosen tests sum in every Cartesian norm on the polar chart, vanish to all orders at zero, and satisfy every fixed finite weighted derivative bound with fixed inverse powers of $r$. The pairings, including the singular row, pass to the sum by absolute integrability with the indicated weights. The reflected extension and angular shift in the material coordinates give the three stated functions over the whole phase circle.
