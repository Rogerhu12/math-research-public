# A whole nonlinear isometric half sphere and the single waist equation with sharp linear order

**Proved.** For the [thick sphere with a simple resonance](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md) the actual nonlinear solution on the [positive part and cone](R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) can be propagated all the way back to the waist. The result is an isometric immersion of the whole closed **half** sphere, including the pole, both changes of type, the negative region and the geodesic edge. Small nonzero inputs in the second frequency give embedded examples whose angular isometries do not act by rigid motions.

For reflection in the waist the only remaining condition is one sine series $\mathcal F_X(a)=0$. This is an actual nonlinear map on small analytic inputs. We prove its linearization at zero is a diagonal multiplier of order $-1/10$ in both directions off the one resonant mode. Its sole zero at the specified $X_*$ is transverse with respect to $X$. The map and either half surface can be evaluated by convergent iterations at fixed sufficiently small input. **Solving the remaining sequence at a nonzero amplitude and obtaining a large nonconstant motion of a whole sphere are open.**

## Data carried from the cone

Return to the $x$ coordinate of the sphere construction, increasing from the waist, and put $T=x_b<.24$ at the beginning of the conical segment. Here $T$ is an integration length, independent of the amplitude of the solution. We use the fields in (1) and (2) of the cone proof, with $\eta$ the transported angle, $W=1+A^2P,\ V=A^2Q,\ \theta_x=-V$. We recall
$$
   1+D_h=H^{-1},\quad \theta_\eta=H W,\qquad
               u=-P/W,\qquad v=Q/W .
$$
In the ordinary material coordinates $v=R^2m$ for the mixed curvature $m$, and $1+A^2 u=A R n$ for the angular normal curvature $n$. The letters $P,Q$ refer throughout to the transported variables of the cone proof. They are cosine and sine series respectively on even frequencies, with the mean allowed for $P$.

Use a decreasing exponential weight on the return from the cone. At its start prescribe
$$
       P_j(T)=a_j\quad (j=2,4,\ldots),\qquad
       \|a\|_\rho=\sum_{j\ge2}(1+j)e^{\rho j}|a_j|\le r/24 ,
       \quad 0<r\le .003,\quad \rho>20r.                                \tag{1}
$$
Only positive even frequencies are summed unless zero is expressly included. The map from the pole gives the rest of the data at $T$ including the change of angle.

Indeed the same disk and cone proofs hold with weight $w_j=(1+|j|)e^{\rho|j|}$. It is submultiplicative and the monotonicity of $w_j/(\mu+j\sqrt B)$ in the cone argument is preserved. No estimate there compared a product of Fourier coefficients without the convolution inequality or the corresponding weighted derivative inequality. Since the cone iteration has contraction factor below $.48$ and the input inhomogeneity has norm at most $\|a\|_\rho$, its full solution norm in (8) there is at most $\|a\|_\rho/.52$. At $T$, the weight for $Q_j$ there is $\mu/j$ with $\mu=1/X<13.25$, $X$ the cone length. Also the ordinary weighted Fourier norm of $D_h(T)$ is at most $1.90\,\|a\|_\rho/.52<.16r$ by the exponential estimate there.

## The nonlinear passage through the negative part

Write $t=T-x$ in this proof, so $0\le t\le T$ moves from the cone to the waist. Then $-B(t)$ is nonnegative and nondecreasing. It is $b^2\sqrt{t/w}$ for $0\le t\le w=10^{-5}$ and $b^2$ afterwards, $b=1.65$. The linear part with given sources in a positive mode is
$$
           \frac{dP_j}{dt}=j Q_j-G_j,\qquad
           \frac{dQ_j}{dt}=j B P_j-I_j .                                \tag{2}
$$
Here $G,I$ are as in (2) of the cone proof, explicitly
$$
 \begin{aligned}
   G&=-D_h Q_\eta+pf[3BP^2+B A^2P^3+(1+A^2P)Q^2],\\
   I&=B D_h P_\eta+pf Q[2BP+B A^2P^2+A^2Q^2],\\
   1+D_h&=(1+D_h(T\text{ in }x))
       \exp\left(-\int_0^t pf[2BP+B A^2P^2+A^2Q^2]\,dt\right).
 \end{aligned}                                                            \tag{3}
$$
The reference coefficients are evaluated at $x=T-t$, with $p=f'$ still the derivative in $x$. On this part $|pf|\le .64,\ A^2\le1.42,\ |B|\le3$. The equations for $\theta$ need no angular derivatives of the trial fields.

Set
$$
 \begin{aligned}
     d_j(t)&=\sqrt{-B(t)+16/j^2}\le3,\qquad
       E_j(t)=(|P_j|^2+|Q_j/d_j|^2)^{1/2},\qquad E_0=|P_0|,\\
    \rho(t)&=\rho-80rt .
 \end{aligned}
$$
Since $d_j$ is increasing, the linear energy satisfies
$$
             E_j'\le 2 E_j+|G_j|+|I_j|/d_j .                             \tag{4}
$$
In fact the cross term for the derivative of $E_j^2/2$ has coefficient $j(d_j+B/d_j)=16/(j d_j)\le4$ on $P_j(Q_j/d_j)$. The term from the derivative of the weight is nonpositive. This proves (4) by integration, including through zero by regularization of the norm and since $d_j$ is absolutely continuous for each $j$. Use the same bound with no $I$ term on the mean.

Work on the complete ball of continuous coefficients with
$$
              \sum_{j\ge0}(1+j)\sup_t e^{\rho(t)j} E_j(t)\le r .           \tag{5}
$$
The initial size with the above energy is at most
$$
           \sqrt{1+(13.25/4)^2}\,\|a\|_\rho/.52 <6.7\|a\|_\rho .
$$
An iterate computes (3) and integrates (2) with the fixed data at $t=0$. We detail the estimates so the frequency and $t$ constraints in this operation are uniform.

Ordinary weighted sup norms in this paragraph mean the sum in (5) with a single absolute coefficient in place of $E_j$. The norms of $P,Q$ are at most $r,3r$. In particular (3) gives the bound
$$
       (1+.16r)\exp\big(.24\cdot .64[6r+1.42(3+9)r^2]\big)-1<1.13r
$$
for $D_h$. For the integral use the larger weight at earlier times. For two trials with the same data the Lipschitz constant is less than $1.1$, by varying the exponential alone. Products below use the ordinary absolute Fourier convolution at each time. Each sum of suprema may bound an individual input by its own supremum.

For $j>0$ use the linear estimate (4) and the factor
$$
      e^{\rho(t)j-\rho(s)j}=e^{-80rj(t-s)}\qquad(s\le t)
$$
on the sources from time $s$. Thus sources with one angular derivative can be estimated in the weighted norm divided by $j$, with an overall integration factor $e^{2T}/(80r)$. For signed input frequencies of absolute values $i,l$ giving an output of absolute value $j\ge2$,
$$
               \frac{(1+j)l}{j(1+i)(1+l)}\le1.5 .
$$
The exponential factor also obeys the convolution inequality. In the $I$ term $|B|/d_j\le \sqrt{-B}<2$. Thus the two transport terms together, divided by $j$ in this sense with the $I$ term also divided by $d_j$, cost at most
$$
                1.5(3+2)\|D_h\|\,r=7.5\|D_h\|\,r.
$$
For the mean no exponential loss is needed. The two opposite angular indices of the product give a bound $3\|D_h\|r$ for the mean of $D_h Q_\eta$ since $l/(1+l)\le1$.

Use the ordinary integration factor $T e^{2T}$ for the mean and for all algebraic terms. Those of $G$ cost at most $.64[18r^2+1.42(3+9)r^3]$. Those of $I$ after dividing by $d_j$ cost at most
$$
             .64[12r^2+1.42(6+27)r^3] .
$$
For the cubic $Q^3$ at least one of the three absolute indices is $l\ge j/3$, so $d_l\le 3d_j$ and each other weight is at most three. The terms containing $B$ again use $|B|/d_j<2$. The two algebraic costs together are less than $24r^2$. Their Lipschitz bound is less than $48r$ by the same product estimates, replacing a single factor by the difference in turn.

The resulting norm of an iterate is at most
$$
      1.62\left[ 6.7r/24+.24(3\cdot1.13+24)r^2
                           +7.5\cdot1.13\,r^2/(80r)\right]<r .
$$
The Lipschitz constant is bounded by
$$
        1.62\left[.24(3\cdot2.23+48)r+7.5\cdot2.23\,r/(80r)\right]<.46 .
$$
The numbers use $e^{2T}<1.62$. This proves existence and uniqueness in the ball. The remaining angular weight is positive, so the ordinary equations and all angular differentiations needed for the immersion converge on the entire negative strip. The denominator $W$ stays positive. As before $(HW)_x=-V_\eta$ and $\theta_\eta=HW>0$ reconstruct the original material coordinate. The fields and their required derivatives join those of the cone at $x=T$ because the same system has the same data there. Only continuity of $B$ and the indicated first-order equations are needed even at the square root in (4) of the profile.

## The isometric half and the one equation left

Starting with the frame and position on the cone, integrate the immersion system to the waist. The same compatibility argument as for the cone proves periodicity, the exact metric and regularity through the full strip. Together with the original nonlinear positive disk this gives a $C^2$ immersion on the entire reference north half, with no free region between the cap and the waist. It tends in $C^2$ to the reference half as the data tend to zero in (1), by contraction of the systems and integration in the regular charts. For example one may keep the two ball radii and weight loss fixed when sending the data to zero. Embedding thus holds for sufficiently small data by the compactness and local chart argument on the reference surface.

Define the map to sine coefficients
$$
                   (\mathcal F_X(a))_j=Q_j(t=T),\qquad j=2,4,\ldots .      \tag{6}
$$
The waist is an intrinsic geodesic since $R_s=0$ there. If (6) vanishes at every mode then $v=0$ on the waist. The meridian unit tangent is constant along the waist, since its angular derivative has both coefficients zero. The waist lies in a plane normal to this constant direction. Reflect the north half across the plane. The position and first derivatives agree after reversing the meridian coordinate on the second half. The second form entries agree since the mixed entry vanishes, and the metric has the smooth reflection by construction. The union is a $C^2$ closed isometric immersion. Near the reference match it is an embedding with reach at least $.34$ by the normal layer argument of the [formal construction](R940-one-formal-branch-to-all-orders-breaks-ambient-rotation-on-the-thick-sphere-with-the-isolated-second-mode.md#actual-finite-truncations-and-the-angular-time). Conversely a reflection respecting the given labels makes the mixed entry zero, which gives (6). In this formulation the waist closes in position and frame already before the reflection condition is imposed.

The map (6) is real analytic in its input near zero from the norm in (1) to the corresponding output norm of width $\rho-80rT$. For the iteration proof one can complexify all individual real cosine and sine coefficients. In the polar disk use $Q(y,\theta)Q(y,-\theta)$ in place of $|Q|^2$, and the even part for its real component. The square root defining $c(a)$ there is analytic near zero. The estimates of the disk contraction have strict slack and apply on a sufficiently small complex ball by the same product bounds, or by analytic iteration at zero with zero derivative of the source. The cone and negative equations use only analytic products, the explicit exponentials and inverses, and bounded linear operations with the norms estimated above. The energy estimate uses the real part of the complex product for complex inputs. The iterations thus converge locally uniformly on smaller complex input balls. The analytic claim also follows directly by taking the Cauchy coefficients of the uniformly converging iterations on complex input lines, with uniform bounds on the smaller balls.

## The linear order at every even frequency

Here are explicit bounds for the derivative at zero. Put
$$
             L_j=\max(1,4jbw/5),\qquad
       \lambda_j=\mu_j/(1+X\mu_j),
$$
with the positive-side slopes $\mu_j$ in (5) of the isolated mode proof. Write $M_j(X)$ for the multiplier of $D\mathcal F_X(0)$ at frequency $j$. At $X=X_*$ it satisfies
$$
 \begin{gathered}
       M_2(X_*)=0,\qquad M_2'(X_*)\ne0,\\
       1.2\cdot 10^{-6} L_j^{-1/10}
                \ <\ |M_j(X_*)|\ <\ 11 L_j^{-1/10}
                       \qquad(j\ge4,\ j\text{ even}).                   \tag{7}
 \end{gathered}
$$
The bounds for $j\ge4$ hold throughout $.0755<X<.0760$. Thus the map loses only a tenth of one derivative on inversion at the reference, with a matching lower bound on the order of this loss. This is a statement about the derivative at zero. It does not give the inverse of the changed linearized operator at a nonzero input.

In fact the linear equations in increasing $x$ are $P_j'=-jQ_j,\ Q_j'=-jB P_j$ with the terminal condition $Q_j=qP_j$ at $x_d$. The input is $P_j(T)=a_j$, and at $T$ the matching ratio is $Q_j=\lambda_j a_j/j$. This follows from the scalar equation $P_j''=j^2 B P_j$ with the regular solution on the ellipsoid, or the zero derivative of the nonlinear boundary correction in (4) of the cone proof. In particular for $a_j=1$ the backwards transfer on the negative ramp is exactly
$$
       Y(0)=1,\qquad Y_t(0)=\lambda_j,\qquad
       Y_{tt}+\omega^2 Y=0,\qquad \omega=jb(t/w)^{1/4}.
$$
At $t=w$ denote the norm and lifted angle of $(Y,-Y_t/(jb))$ by $A_j$ and $\vartheta$. Through the remaining constant part the angle increases by $j b x_a$ and the norm stays fixed. Thus
$$
          M_j(X)=-b A_j\sin\left(j\pi/8-\delta_j\right),                 \tag{8}
$$
where $\delta_j=4jbw/5-\vartheta$ is precisely the lag of (9) of the isolated mode proof. For $j\ge4$ the angle inside the sine is separated from all multiples of $\pi$ by more than $5\cdot10^{-6}$. For $j=2$ the zero and transversality follow from (8) of that proof. Alternatively the propagated value of $Q_2$ at the waist depends affinely on $\lambda_2$, with nonzero linear coefficient at its zero because the transfer matrix is invertible. The derivative of $\lambda_2$ in $X$ is $-\lambda_2^2$.

We give the norm estimate as well. At any target time $t_*>0$ in the ramp with $\xi_*=\tfrac45t_*\omega(t_*)\le1$, use the vector in the fixed scale $(Y,-Y_t/\omega(t_*))$. Its evolution matrix has norm at most $\omega(t_*)$ before $t_*$. Its final norm therefore lies between
$$
            e^{-1.25},\qquad
            e^{1.25}\sqrt{1+\lambda_j^2/\omega(t_*)^2}.
$$
If $\xi(w)\le1$ take $t_*=w$, in which case $\lambda_j/\omega(t_*)\le q/b$. Otherwise take $\xi_*=1$, where $\omega(t_*)\ge5/(4w)$ and $\lambda_j\le1/X$. To continue beyond one, set $\xi=\tfrac45 t\omega(t)$ and let $A,\vartheta$ be the norm and angle in the running scale $(Y,-Y_t/\omega(t))$. Differentiation now gives
$$
     \frac{d}{d\xi}\log A=-\frac{1-\cos(2\vartheta)}{10\xi},\qquad
        \frac{d}{d\xi}\vartheta=1-\frac{\sin(2\vartheta)}{10\xi}.
$$
The integral of $\cos(2\vartheta)/\xi$ from $1$ to any larger value has magnitude at most $1.1$. Indeed use
$$
      \cos(2\vartheta)=
           \tfrac12(\sin(2\vartheta))'+
               \sin(2\vartheta)\cos(2\vartheta)/(10\xi)
$$
and integrate by parts, bounding the boundary terms and the resulting integral of $\xi^{-2}$ together by one, and the last term by $.1$. Consequently
$$
             .25 L_j^{-1/10}< A_j<6.6 L_j^{-1/10}.
$$
Together with (8) and $\sin x\ge 2x/\pi$ on $[0,\pi/2]$ this proves (7).

Finally, at $X_*$ take a pure small second input. At first order the value $P_2$ on the waist is nonzero, since the other component $Q_2$ vanishes to this order and the transfer is invertible. In the original material angle this gives a nonconstant first variation of $n$ along the waist: $A=R=1$ there and $n=1/(1+P)$. The angle correction contributes nothing at first order to a constant reference field. Thus for all sufficiently small nonzero such inputs the half sphere is genuinely nonambient under angular shifts. The entire half still needs the reflection condition (6) to supply its second half with the same metric.
