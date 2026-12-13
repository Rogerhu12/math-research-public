# Optical stationarity cannot persist to every order on a planar negative waist

**Proved.** Take the smooth planar single negative waist case of the [backward propagation test](./R940-one-backward-propagation-from-the-parabolic-circle-tests-the-entire-negative-waist.md), with a simple parabolic end, regular optical coordinates and the stated arithmetic gap. Consider the upper half of the belt, in physical meridian arclength $s$ and material angle $\theta$, with
$$
 g=ds^2+R(s)^2d\theta^2,\qquad 0\le s\le s_* ,
 \qquad K=-R''/R<0\quad (s<s_*).
$$
Use the usual positive angular second form at the planar waist. The angular sign can be chosen by a normal convention. Write $k,m,n$ for the entries of the signed second form in the ordered orthonormal meridian and angular frame. The free waist datum is $u_0(\theta)=R(0)n(0,\theta)>0$ with mean one, even and $\pi$-periodic. There $m=0$.

Suppose the first optical row on fixed-metric belt bends vanishes. Fix a transverse rotational profile $f$ from the [terminal pulse construction](./R940-a-radial-metric-direction-transverse-to-the-optical-row-at-a-stationary-waist.md), choosing $f(0)=0$ by the constant subtraction in the waist prescription. Use meridian profiles
$$
                        R+p+\beta f                                      \tag{1}
$$
where $p$ is even across the waist, $p(0)=p''(s_*)=0$, analytic on the moving region. Use arbitrary small formal variations of $u_0$ of the stated parity and mean. Require the characteristic return on the waist, going to the parabolic end by one family and returning by the other, to remain conjugate to the original rotation.

Then the scalar correction $\beta$ is determined as a formal series. **At some finite order a derivative involving a waist direction is nonzero.** Other directions in this derivative may be changes of $p$ or of the waist. This holds even if one only allows polynomial $p$ on the moving region with a cutoff in a fixed positive extension outside it. The claim concerns finite Taylor coefficients. It requires no assertion about convergence of a Cauchy problem with arbitrary smooth data on the positive side.

## Formal belt and return

Work in arbitrary finite lists of real parameters at zero, with coefficients at every fixed finite order. The waist datum gives plane curvature $u_0/R(0)$ in material arclength. Its tangent turns by $\pi$ in a half circuit, so the plane curve obtained by integration closes automatically, with both mirrors. At fixed metric the tangent space of these data is precisely all even mean-zero perturbations of period $\pi$. The Codazzi equations at the waist have smooth Cauchy data. In physical coordinates on a short fixed interval where $u=Rn>0$, they are
$$
 \begin{aligned}
 a&=\sqrt{R''/R},\qquad k=R(m^2-a^2)/u,\\
 u_s&=m_\theta+R' k,\qquad
 m_s=k_\theta/R-2R'm/R .                                                \tag{2}
 \end{aligned}
$$
Here and below $R$ in a calculation at a formal background denotes the total current profile. On the short interval (2) is strictly hyperbolic. Its successive linear Cauchy problems give smooth coefficients, since the two speeds $(-m\pm a)/u$ are real and distinct. For example diagonalize the principal part and integrate the two transport equations with bounded coupled lower terms along their respective curves. Differentiation in angle gives the same estimates through any fixed order.

On the rest of the belt use the **original** regular computational chart with $x=-t$ decreasing towards zero, in which the original second form is $\rho(dz^2-x\,dx^2)$. At each order solve Gauss algebraically for the transverse entry. The unknown terms then satisfy (4) of the backward test with smooth sources obtained from lower orders and the prescribed metric. The decreasing energy estimate there applies with an additional source bound $C(\sqrt x\|F\|_{H^j}+\|H\|_{H^j})$ on the square-root energy inequality. From the resulting bounds, $p_x$ for the first unknown of that system is $O(x^{-1/2})$ in each fixed angular norm and both entries extend. The equations then give smooth extension by induction. One can pass from the short physical interval to a fixed computational Cauchy circle inside their overlap, since both charts are regular at the waist. No assumption that physical latitudes are Cauchy circles throughout the belt is needed. The solutions of the linear equations coincide on overlaps by uniqueness. Reflection at the waist follows from the initial data and the equations.

In the computational chart the null slopes are given by the mixed entry and the square root of minus the determinant divided by the angular entry, with the appropriate signs. The square root has a fixed factor $\sqrt x$ since the turn is fixed and simple. Thus characteristic propagation between the two circles gives smooth angular jets at every parameter order, by ordinary integration. In the short physical interval the slopes going to the end are
$$
                        \lambda_\pm=(-m\pm a)/u .                        \tag{3}
$$
Label the outgoing leg by $+$ and the returning leg by $-$. In the original waist optical angle the return is translation by $2\gamma$, where $\gamma=2A^{3/2}/3$ for strip width $A$. Indeed in the computational chart the unperturbed two legs have slopes of opposite signs with magnitude $\sqrt x$. Fix a degree-one conjugating angle $Z_0$ on the waist with positive derivative, normalizing its additive constant.

For a conjugacy to the same rotation, the new unknown angle coefficient at any order solves the rotation difference equation with right side determined by the return variation and lower orders. Its mean obstruction is one scalar. The zero-mean part is invertible with finite smooth loss since $|\sin(j\gamma)|\ge c/|j|$ for nonzero integer $j$. The coefficient of $\beta$ in the obstruction is nonzero. In fact in the original computational chart the mean first change of the return is the integral of the difference of the two slope changes averaged in $z$. The mixed entry cancels and this is, up to sign, twice (1) of the terminal pulse calculation. The solution used there can differ from the waist-normalized one by a belt isometry to first order, whose optical row is zero by hypothesis. This proves unique formal solvability. These computations use derivatives continuous in finite smooth norms for any fixed finite order. Consequently a vanishing identity on analytic input directions also holds for smooth test directions by even polynomial approximation with the two scalar restrictions imposed as in the terminal pulse proof.

## What a short metric pulse measures

Assume for contradiction that every derivative of $\beta$ containing a waist direction vanishes. Thus as a formal function $\beta$ depends only on $p$. All statements at a variable background in the following proof are identities of Taylor coefficients on the corrected family (1), including its formal conjugacy.

Transport the angle $Z_0$ from the waist along each family separately, obtaining $Z_\pm$ with
$$
        (\partial_s+\lambda_\pm\partial_\theta)Z_\pm=0,\qquad
        j_\pm=\partial_\theta Z_\pm .
$$
The two transported angles at the turn differ by a constant since the return is conjugate to the fixed rotation. Let $b$ denote the mean first variation of the return in the **current conjugating angle** for the profile direction $f$, holding $u_0$ and all other inputs fixed and making no compensating change. This is a scalar formal series with nonzero constant term. It is independent of the latitude at which one makes an observation.

On a short fixed open interval $0<s<s_1$ before changing to the computational chart, define
$$
                M_r(s)=\int\sum_{\pm} j_\pm^2 u^{-1-2r}
                                    \,\frac{d\theta}{2\pi},
                    \qquad r=0,1,\ldots .                               \tag{4}
$$
We show first that $M_0(s)/b$ is independent of the waist datum as a formal series.

Fix an interior point $s_0$ and use at that point and by reflection a perturbation
$$
          \zeta p_\epsilon(s)=\zeta\epsilon^2
                             \varphi((s-s_0)/\epsilon)
$$
with smooth compactly supported $\varphi$ in $(-1,1)$. The derivative subscripts below refer to $\zeta$ at zero. For the uncorrected change, the first changes of $u,m$ are $O(\epsilon)$ in all fixed angular norms, and their second changes are $O(\epsilon^2)$. Indeed the derivatives through order two of the direct input have sizes $O(\epsilon^2),O(\epsilon),O(1)$ in the short interval and vanish outside the pulse. In (2) the dependence on the highest derivative of the input profile is **affine**, and only angular derivatives of the resulting expression occur on the right. A first variation source thus integrates to $O(\epsilon)$. A second variation source is bounded by $C\epsilon$ on the pulse and $C\epsilon^2$ off it. These estimates follow at every fixed background Taylor coefficient by the same transport estimates, inducting on the background degree. One may take extra angular norms for products and differentiations. At an interface a fixed distance beyond the pulse these bounds hold also for any fixed transverse derivatives by (2). The estimates on the rest of the belt then follow from the computational equations, including the second order terms quadratic in the first changes. In particular large higher transverse derivatives inside the pulse are never used for a bound past it.

From (3) the first variation of the return is $O(\epsilon)$ with all fixed angular derivatives. Hence the first variation of the compensating $\beta$ and the first variation of the conjugacy are $O(\epsilon)$ too, by division by $b$ and the rotation difference estimate in the current angle. The latter estimate at formal backgrounds follows also by using the fixed rotation in the current formal coordinate and composing back. All these estimates hold coefficientwise, with constants allowed to depend on the fixed coefficient being estimated.

Compute the second variation with the first correction included and leaving the term $b\beta_{\zeta\zeta}$ separate. Products involving the smooth first correction contribute $O(\epsilon^2)$ after integration. This follows from the same bounds, since its size in fixed norms is $O(\epsilon)$ even off the pulse. For the direct pulse, the only term of integrated order $\epsilon$ in the second change of speed is
$$
         (\lambda_\pm)_{\zeta\zeta}
                =\mp\frac{(\varphi''((s-s_0)/\epsilon))^2}
                              {4R^2 a^3 u}
                       +\text{terms of integrated size }O(\epsilon^2).
$$
This uses the square root in $a$. The terms obtained by differentiating the angular trajectories have integrated size $O(\epsilon^2)$ because their first changes are $O(\epsilon)$ and the direct first velocity change has $L^1_s$ angular norms $O(\epsilon)$. No derivative in $s$ of the pulse speed is taken.

For clarity, the mean effect of a direct velocity differential $v_\pm$ over a short interval is
$$
          \int\!\int ( j_+^2 v_+ -j_-^2 v_- )
                                 \,\frac{d\theta}{2\pi}\,ds .
$$
One factor $j_\pm$ transports an angular displacement back to the label. The other changes integration in that label to the physical angle. The return traverses the minus leg backwards, and the additive constant at the turn does not alter either derivative. Equivalently differentiate $Z_\pm$ along a perturbed ray before integrating in the initial label. The first-order changes of the conjugacy times first-order changes of the return contribute only $O(\epsilon^2)$ in the second conjugacy equation, and the second angle change contributes a rotation difference with zero mean. The resulting mean identity is
$$
       b\beta_{\zeta\zeta}=
          \epsilon\frac{M_0(s_0)}{4R(s_0)^2a(s_0)^3}
                    \int_{-1}^1(\varphi'')^2\,dv+O(\epsilon^2).           \tag{5}
$$
Use a nonzero pulse. Our contrary assumption makes the left side after division by $b$ independent of $u_0$. The profile on the right also depends only on $p$. Taking the coefficientwise limit proves the claim.

We record an estimate used once more below. At $s=s_0$ both first and second pulse derivatives of $u,m,j_\pm$ are $O(\epsilon)$ for the compensated change, by the estimates just given and (5). This includes the angle derivatives in fixed norms. The corresponding two derivatives of $b$ are $O(\epsilon)$ as well. Indeed apply the estimates also to a background with an additional independent **uncorrected** smooth $f$ parameter before forming the return. The transport estimates did not require a conjugacy for the perturbed return. Differentiating in that extra parameter preserves the $O(\epsilon)$ estimates. The composition into the current conjugating angle has pulse derivatives $O(\epsilon)$ through order two by the difference equation and (5). These bounds apply to $1/b$ too.

## Successive moments from the same fixed-profile response

Set $D_\pm=\partial_s+\lambda_\pm\partial_\theta$ and $d=R' k/u$. Directly from (2) and (3),
$$
 \partial_s u+\partial_\theta(\lambda_\pm u)=d u,\qquad
 D_\pm(j_\pm/u)=-d(j_\pm/u).
$$
Consequently
$$
 M'_r(s)=\int\sum_{\pm}j_\pm^2u^{-1-2r}
           \left(-(1+2r)d+2r\partial_\theta\lambda_\pm\right)
                    \,\frac{d\theta}{2\pi}.                              \tag{6}
$$
Suppose $M_r/b$ is independent of the waist datum on $0<s<s_1$. So is $M'_r/b$. Choose now $\varphi''(0)=1$ for the pulse at any $s_0$ in this interval. Take the first and second pulse derivatives of (6) divided by $b$, evaluate at $s_0$ and send $\epsilon$ to zero. By the recorded bounds only the **explicit** dependence on $R''$ survives. In fact with all the other entries fixed the right side divided by $b$ is of the form
$$
             C+A R''+B\sqrt{R''},\qquad
             A=(1+2r)R'M_{r+1}/b .
$$
Here $d=R'R(m^2-a^2)/u^2$ and the angular derivative in (6) has at most the displayed square-root dependence. The two limits are $A+B/(2\sqrt{R''})$ and $-B/(4(R'')^{3/2})$. Both are independent of the waist datum. Adding $2R''$ times the second to the first gives $A$. As $R''>0$ and $R'(0)=0$, $R'$ is positive in the open interval. This proves the inductive claim for $r+1$.

Pass continuously to $s=0$ at each fixed order. We have shown independence of the entire list
$$
             \frac2b\int Z_0'(\theta)^2 u_0(\theta)^{-1-2r}
                      \,\frac{d\theta}{2\pi},\qquad r\ge0.               \tag{7}
$$
The weight $Z_0'^2$ can vary, but the same smooth variation is used at every $r$.

If $u_0$ is nonconstant, choose a smooth mean-zero even $\pi$-periodic variation $\dot u_0$ strictly negative on a neighborhood of the minimum set. This is possible by putting the positive part in the complement and averaging under the two mirrors. In the logarithmic derivative of the unnormalized integral in (7), the weight contributes an average of $2\dot Z_0'/Z_0'$ bounded independently of $r$ at the reference. The other term is $-(1+2r)$ times a weighted average of $\dot u_0/u_0$. The mass outside the chosen neighborhood tends to zero exponentially, by comparison with a smaller neighborhood on which the upper bound for $u_0$ is strictly smaller than the minimum outside. Thus the logarithmic derivative tends to positive infinity. It cannot equal the fixed scalar $\dot b/b$.

If $u_0$ is constant, its mean gives $u_0=1$. Take the combination of (7) for $r=2,1,0$ with coefficients $1,-2,1$. Its integrand before the factor $2/b$ is
$$
                     Z_0'^2 u_0^{-1}(u_0^{-2}-1)^2 .
$$
At the reference this and its first change vanish. Its second change integrates to $8\int Z_0'^2\dot u_0^2\,d\theta/(2\pi)>0$ for any nonzero allowed direction. This again contradicts independence.

The contradiction uses the freedom of the waist in the formal Cauchy calculation. The local pulse tests require only finite derivatives for each fixed moment. If all mixed derivatives vanished for the permitted analytic directions, the continuous finite-order extension would give all the identities used above. Hence there is a finite nonvanishing derivative with the permitted directions. No estimate of its first possible order is needed.