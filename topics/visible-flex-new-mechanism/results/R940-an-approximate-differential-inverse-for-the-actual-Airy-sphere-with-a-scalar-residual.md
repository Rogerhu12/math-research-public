# An approximate differential inverse for the actual Airy sphere with a scalar residual

**Proved.** We realize the [coupled inverse](R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md) and the [material angle inverse](R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md) in one nonlinear problem on the [thick Airy sphere](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md). The only deliberate addition to the Codazzi equations is a single scalar forcing of frequency two supported in the strictly positive region. Its derivative with respect to the waist amplitude changes sign under a profile change confined to that region. Away from solutions the error of the differential inverse is bounded by the current residual times the size of the prescribed correction data, with a fixed derivative loss. This is an inverse estimate for the augmented equations. Convergence and removal of the scalar forcing are separate steps.

## A fixed strip with an unknown assignment of material points

Write $l=-a$ and keep $\sigma,T$ of the Airy sphere. In the material coordinate $r=\sigma x-a$ take
$$
  k_{\rm mat}(r)=r+\beta b_-(r)+\alpha b_+(r)\quad(l\le r\le T),
          \qquad k_{\rm mat}(r)=T\quad(r\ge T).
$$
Here $\alpha,\beta$ denote small real parameters, independently of the arithmetic constants of that sphere. The nonnegative smooth nonzero functions $b_-,b_+$ have compact support in $(l,0)$ and $(T/2,3T/5)$ respectively. Let $f''=k_{\rm mat} f$, $f(l)=1,\ f'(l)=0$ in $r$, and $A^2=1+\sigma^2 f'^2$. The material metric and its rotational second form are
$$
     G=\frac{A^2}{\sigma^2 f^4}\,dr^2+f^{-2}\,d\theta^2,\qquad
     I\!I_{\rm rot}=\frac1{A f}\big(k_{\rm mat}\,dr^2+d\theta^2\big).
                                                                        \tag{1}
$$
Thus $K_G=\sigma^2 k_{\rm mat} f^4/A^4$. The reference positivity and strict shape bounds persist for small parameters by the scalar equations on the compact interval followed by the ellipsoid formulas.

The computational strip has coordinates $t,z$ with the same endpoints $l,T$. Angle fields are $\pi$-periodic on the circle of length $2\pi$. An unknown change of coordinates $Y=(r,\theta)$ is prescribed by its perturbation from the identity on $l\le t\le0$. Take $r-t$ even and $\theta-z$ odd in $z$, and impose
$$
             r(l,z)=l,\qquad r(0,z)=0,\qquad \theta_t(l,z)=0 .             \tag{2}
$$
Extend the perturbation linearly and smoothly from the left to the right of zero, with support on the right contained in $t<T/3$. Near the identity the result is a diffeomorphism preserving the indicated levels. Indeed the lift differs from the identity by a perturbation of Lipschitz norm below one, has invertible derivative, and maps the two boundary circles onto themselves. Its interior image is both open and relatively closed in the interior. Even and odd symmetries are preserved.

Here and below we use a fixed extension that is bounded in every finite $C^j$ norm separately. For clarity one such extension of a component $u$ for $t>0$ is
$$
    \sum_{n\ge0} a_n\,\chi(-2^n t)u(-2^n t,z),\qquad
    a_n=\prod_{k\ge0,\ k\ne n}\frac{1+2^k}{2^k-2^n},
$$
with a smooth cutoff $\chi$ equal to one near zero on the left, vanishing before a distance smaller than $\min(-l,T/3)$. Each term is set to zero outside the range of the cutoff. The finite products ending at $k=N\ge n$ and the limits are bounded by $C2^{-n(n+1)/2}$ by factoring out the powers of two and using the convergent products of $1\pm2^{-j}$ for $j\ge1$. Lagrange interpolation of the monomials at $1$ from $-2^n$ gives $\sum_n a_n(-2^n)^i=1$ for all $i\ge0$ by dominated convergence. Thus all one-sided derivatives agree and the norm bounds follow by summation.

Write
$$
 g=Y^*G,\quad h=\log(K_g/t),\quad
 \rho=\sqrt{\det g}\,e^{h/2},\quad s=e^{-h/4},\qquad
 I\!I^0=\rho(t\,dt^2+dz^2).
$$
The quotient $K_g/t$ is smooth and positive by (2) and the simple zero. Allow two more unknowns $U,V$, even and odd respectively, smooth on the whole strip and vanishing on $t\le0$. Put
$$
     I\!I_{zz}=\rho+U,\qquad I\!I_{tz}=V,\qquad
     I\!I_{tt}=\frac{t\rho^2+V^2}{\rho+U}.                               \tag{3}
$$
This gives the exact Gauss equation. The assignment of angle on the negative belt has not been extended as a prescribed characteristic coordinate on the positive disk. The two extra unknowns give freedom to change (3) on the entire open positive side.

Use the Codazzi expressions $C_1,C_2$ of the material angle proof and a fixed smooth $S$ with compact support in $(3T/4,4T/5)$, chosen so $\int Y_2 S\ne0$ in the Airy notation. Define the two strip residuals by
$$
          R_1=C_1(I\!I),\qquad R_2=C_2(I\!I)+\Omega s S(t)\sin(2z).       \tag{4}
$$
The variables include both $\Omega$ and $\beta$; the parameter $\alpha$ is held externally. Prescribe the waist amplitude by one further residual with external parameter $e$:
$$
                R_w=\sqrt{\sigma}\,[I\!I_{zz}(l)/\theta_z(l)^2-1]_2-e,   \tag{5}
$$
where the subscript is the real cosine coefficient in $z$. This is the angular normal curvature of the unit-speed waist sampled by the computational angle, with normalization as shown. Its linearized value at the circular waist is independent of a first-order change of angular label.

## Terminal equations from the full polar disk

At $T$ the assignment $Y$ is the identity in a neighborhood. In terms of the [nonlinear disk map](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) the traces are
$$
       u=(A f I\!I_{zz}-1)/A^2,\qquad
       v=\sigma f I\!I_{tz}/A,\qquad q_e=\sigma\sqrt T .
$$
Send the sequence $(u_j-v_j/q_e)/2$, $j=2,4,\ldots$, to that map and denote its returned mean and positive coefficients by $c,B_j$. Take residuals
$$
       R_{T,0}=\sqrt{\sigma}(u_0-c),\qquad
       R_{T,j}=(v_j+q_e u_j-2q_e B_j)/\sqrt{\sigma}\quad (j>0).            \tag{6}
$$
Vanishing gives equality of the entire traces including the mean. For small inputs these equations hold in spaces of smooth sequences. We record the relevant bounds.

The ellipse constants used on the disk are now determined by $f(T),\sigma f'(T),q_e$. The coefficient functions $d,\gamma$ of the disk proof and their differences from the common value at the pole divided by $y$ are bounded uniformly; the common value is strictly positive by $f(T)>|f'(T)|/\sqrt T$. All these statements persist in a small neighborhood. In (6) through (8) of that proof one may use weight one for this analytic estimate. In fact the pole subtraction leaves a quadratic expression in the norm divided by $y$, with derivative of order the ball radius, and the mode integrals have bounded norm since the factor $1+j$ from the forcing is divided by $j-3$ or $j+3$ up to bounded factors at $j\ge4$. The mean and second mode have the separate bounded integrals given there. Thus on a fixed small ball in the ordinary absolute Fourier norm, data to disk fields and to the terminal correction are analytic with uniform bounds. For complexification use the two opposite angles in the product in place of complex conjugation and use the even part in place of the real part, exactly as in the half-sphere proof. The ellipse constants may be varied analytically as well. The returned $(c,B)$ vanishes to second order since the forcing in the disk iteration does. The analysis of the pole tensor and integration into an immersion in the disk proof apply when the data have the angular derivatives needed there.

For the sequence norm $|v|_r=\sum_j(1+j)^r |v_j|$, the derivative of the returned correction at input $v$ has the bound
$$
      |D(c,B)(v)w|_r
           \le C_r\big(|v|_0\,|w|_r+|v|_r\,|w|_0\big).                  \tag{7}
$$
To see this, the degree $n$ coefficients are symmetric multilinear maps of norm at most $C^n$ in the unweighted space by Cauchy's estimates and polarization. For individual input modes their output has frequency at most the sum of the input frequencies. This follows by induction on the Taylor equations of the disk iteration: linear propagation preserves each frequency, products add signed frequencies, the pole scalar is constant in angle, and the pole variable of frequency two enters linearly only from that frequency. Thus any output weight at a given such tuple is at most $n^r$ times the sum of the individual weights. Expand into individual input modes, use the absolute norm bound for each tuple, and sum the convergent series starting with $n=2$. This proves (7). The same proof applies after finitely many parameter derivatives, and after two input derivatives with the same rule of one high factor in each product. It also gives higher angular regularity of the disk fields from the data. This argument does not require a small ball in every higher norm.

## Geometric part of an approximate inverse

For a prescribed correction to the residuals write $\zeta=\xi\partial_t+\omega\partial_z=(dY)^{-1}\delta Y$. At fixed $Y$ let $g_1$ be the direct variation of $g$ from $\delta\beta$ and let $m=\tfrac12\delta_{\rm direct}\log(|K_g|\det g)$, extended by continuity. This is smooth, since the direct variation of $k_{\rm mat}$ is supported away from the simple zero. Decompose the desired variation by
$$
 \begin{aligned}
     \delta g&=\mathcal L_\zeta g+g_1,\qquad
     \delta I\!I=\mathcal L_\zeta I\!I + m I\!I + L,\\
     L_{zz}&=s p,\quad L_{tz}=s q,\quad
     L_{tt}=s(-t p+W),\\
     W&=E p+I q,\qquad
     E=t-I\!I_{tt}/I\!I_{zz},\qquad I=2I\!I_{tz}/I\!I_{zz}.              \tag{8}
 \end{aligned}
$$
This is the general linearized Gauss form, as follows by differentiating the determinant. In particular $E,I$ and all their derivatives vanish at and to the left of zero. The letters $p,q$ now denote the geometric variation pair, independent of the disk variables.

Under (8) the differential of (4) contains the contribution from the direct metric change $(g_1,m I\!I)$, the direct change of $s$ on the support of $S$, the variation $\delta\Omega\,s S\sin(2z)$ in the second equation, and $C(L)$. The remaining terms are the Lie derivative of the original Codazzi tensor, evaluated in its two components. Since $\zeta$ vanishes on a neighborhood of the support of $S$, they are the Lie derivative of the tensor with residual components (4). Omit just that Lie derivative in this step.

For the reduction of $C(L)$, set
$$
 \begin{gathered}
 a_0=t\Gamma^t_{zz}+\Gamma^z_{tz}+h_t/4,\qquad
 b_0=\Gamma^t_{tz}-\Gamma^z_{zz}-h_z/4,\\
 a=a_0-\Gamma^t_{zz}E,\qquad b=b_0-\Gamma^t_{zz}I,\qquad
 P_i=C_i(I\!I^0)/\rho .
 \end{gathered}
$$
Here and below $\Gamma$ is the connection of $g$. Relative to (4) of the material angle calculation the two additional terms in $C_1(L)/s,C_2(L)/s$ from $W$ are
$$
                    \Gamma^t_{zz}W,\qquad
             W_z-(h_z/4+\Gamma^t_{tz})W.
$$
Thus the first equation for the geometric part is $p_t=q_z+a p+b q+F$. In the second, move the extra scalar forcing to the right after solving for $q_t$. It enters as $+\delta\Omega\,S\sin(2z)$. Besides the terms $-t p_z+t b p-a q+H$ the exact right side contains
$$
    W_z+\Gamma^t_{zz}(t E p-I q)
           -(h_z/4+\Gamma^t_{tz})W+P_2p+P_1q .                           \tag{9}
$$
In these formulas $F$ is the specified first variation of (4) minus its direct terms, divided by $s$, and $H$ is the negative of the corresponding second difference divided by $s$. Use the direct variation of $s$ in the direct terms, retaining $\delta\Omega$ separately as stated. The subscripts on $P_i$ here index the two Codazzi rows, not Fourier coefficients.

Replace $P_i$ in (9) by
$$
          \widetilde P_i=P_i-R_i/\rho
           =-\big(C_i(I\!I-I\!I^0)+1_{\{i=2\}}\Omega s S\sin(2z)\big)/\rho .
$$
This is the second and last omission. The two errors are controlled by $R_2p/\rho,R_1q/\rho$. All nondifferentiated coefficients in (9) after the substitution are smooth, small and zero for $t\le0$. On the positive side division of any of them by $t^3$ is bounded in $C^r$ by a constant times its $C^{r+3}$ norm, by the integral Taylor formula from zero. Thus (1) of the coupled inverse applies with $\lambda=\delta\Omega$ and just the prescribed form of the positive-side terms. At the reference $a_0=b_0=0$: in these scaled coordinates $h=\log(\sigma^2 f^4/A^4)$, $\Gamma^t_{zz}=\sigma^2 f'f/A^2$, $\Gamma^z_{tz}=-f'/f$ and $A'/A=\sigma^2 t f'f/A^2$.

At the terminal section (8) gives $\delta u=p/\sqrt{\sigma},\ \delta v=\sqrt{\sigma}q$ for the $L$ terms, since $s=A/(\sqrt{\sigma}f)$ there. The direct terms include the known dependence on $\delta\beta$. Thus (6) differentiates to the terminal rows of the coupled inverse with linear part $p_0(T)$ and $q_j(T)+\sqrt T\,p_j(T)$. The remaining angular operator satisfies (3) there by (7). Its low coefficient can be made arbitrarily small for any fixed finite number of norms by decreasing the low input radius. At the waist (2) and (3) require $q(l)=0$. This condition will also follow from preservation of the mixed entry there when we recover $\delta Y$.

For now prescribe $\mu=p_2(l)$ and $\delta\beta$. The coupled inverse gives the full pair $p,q$ and $\delta\Omega$ linearly in these two numbers and in the requested residual correction. We next fix the two numbers.

## The two scalar rows and the material variation

On the negative strip use (8) of the material angle proof with $k=t$, $\chi=s/\rho$, and (8) here. Its one compatibility row is
$$
                     \int_l^0 \sqrt{-t}\,\langle\chi p\rangle_z\,dt=0.    \tag{10}
$$
At the unperturbed reference, the slope of this row in $\delta\beta$ at fixed $\mu$ is nonzero. Indeed take a direct variation of the rotational solutions (1), fixing the angle assignment for this geometric calculation, and decompose it into $m I\!I + L$. This solves the geometric differential with zero requested residual, $\mu=0$, $\delta\Omega=0$, since all terminal data agree with the rotational pole, and the two omitted residuals vanish. In particular uniqueness in the coupled inverse identifies this variation. The difference of its two diagonal terms gives $\chi p=-b_-(t)/(2t)$ per unit change in $\beta$, as in the last calculation of the material angle proof. Thus the slope is nonzero by the support and sign of $b_-$. This calculation precedes recovery of the coordinates; the varying optical length is exactly why that direction is needed. By continuity the slope stays separated from zero for small low norms. Determine $\delta\beta$ by (10).

The angle equation now gives $\zeta$ on $t\le0$ with $\xi(l)=\xi(0)=0$. Its inverse estimate uses (3) of the Airy proof. Set $\delta Y=dY\,\zeta$ there. These variations satisfy the linearized (2): at the waist $\omega_t=0$ since $\xi_z=0$ and $q=0$, and $\theta_{tz}=0$ there. Extend $\delta Y$ to the right by the same linear operator used for $Y$ and define $\zeta=(dY)^{-1}\delta Y$ there. This gives the required smooth vector field, zero on the support used in (4).

At the waist the variation of (5) is precisely
$$
     \sqrt{\sigma}\left[
          \frac{s p}{\theta_z^2}+
          \omega\,\partial_z\left(\frac{I\!I_{zz}}{\theta_z^2}\right)
                        \right]_2 .                                     \tag{11}
$$
Indeed $\xi=0$ there, the direct variation is zero near that material circle, and the two terms from $\omega_z$ in the ratio cancel. At the reference the second term vanishes, $\theta_z=1$, and $s=1/\sqrt\sigma$. Thus (11) is $\mu$. Its slope after the preceding steps remains nonzero on a small low neighborhood. Set $\mu$ by the requested value in (11). The two affine scalar solves can equivalently be carried out on the unit right sides and then combined by linearity.

It remains to recover $\delta U,\delta V$. Compute $\delta I\!I$ from (8) with this $\zeta$ and take
$$
                \delta U=\delta I\!I_{zz}-\delta\rho,\qquad
                \delta V=\delta I\!I_{tz} .
$$
These are smooth through zero and vanish on the entire negative part by the two angle equations and Gauss. For finite regularity the same argument gives vanishing of the derivatives through the available order there. The $tt$ entry agrees with the derivative of (3) since the coefficient of that entry in the linearized determinant is $I\!I_{zz}>0$. Hence these are variations within the stated domain of the map. This completes the construction of the linear correction operator.

## Finite norm bounds with a fixed derivative loss

Here are explicit orders sufficient for a smoothing argument. Denote the unknowns $Y-\mathrm{id}$ on $t\le0$, $U,V,\beta,\Omega$ by $X$. Write $\mathcal F(X)$ for (4) through (6), with $\alpha,e$ suppressed, and $\mathcal I_X D$ for the operator above applied to prescribed data $D$. Use sums of $C^r$ norms for the fields, $|\cdot|_r$ for the terminal output sequence and absolute values for numbers, denoting them together by $\|\cdot\|_r$. For any fixed finite $m\ge300$, on a sufficiently small ball
$$
                    \|X\|_{200}+|\alpha|+|e|\le\epsilon_m ,
$$
the following estimates hold with constants allowed to depend on $m$, for $100\le r\le m$:
$$
 \begin{aligned}
 \|\mathcal F(X)\|_r &\le C_m(1+\|X\|_{r+50}),\\
 \|\mathcal I_X D\|_r
   &\le C_m\big(\|D\|_{r+50}+(1+\|X\|_{r+50})\|D\|_{100}\big),\\
 \|(\mathcal F'(X)\mathcal I_X-1)D\|_{100}
   &\le C_m\|\mathcal F(X)\|_{101}\|D\|_{150}.                            \tag{12}
 \end{aligned}
$$
In the same ball,
$$
 \|\mathcal F'(X)Z\|_{100}\le C_m\|Z\|_{150},\qquad
 \|\mathcal F''(X)(Z,W)\|_{100}
                   \le C_m\|Z\|_{150}\|W\|_{150}.                        \tag{13}
$$
The estimates are for smooth states and data; the inverse need only be taken through the stated finite order. All the operations are continuous in the finite input norms with the indicated margins. No uniform lower bound on $\epsilon_m$ as $m\to\infty$ is asserted.

We justify the order accounting. The product rule and interpolation on the fixed strips as at the end of the coupled inverse proof give one high factor in bounds for products. In particular a product of coefficients with bounded low norms and a variable linear in $D$ has high bound of the form
$$
        C_m\big(\|\text{linear variable}\|_r+
               (1+\|\text{coefficients}\|_r)
                    \|\text{linear variable}\|_0\big)
$$
when the low coefficient norm is at order zero. Shifting the base order by a fixed integer gives the same estimate with that order as the low norm. Smooth functions on fixed compact ranges, inverses of scalars bounded away from zero, and the inverse $2$ by $2$ matrices here have the same property by the chain rule. In these applications the fixed material functions are smooth up to the endpoints from within the strip with bounded derivatives on the relevant ranges. Their finite parameter derivatives are bounded by the scalar profile ODEs, for instance by differentiating their integral equations on the fixed compact interval. No inverse of the map $Y$ by composition is taken.

1. The extension is bounded at each order. The quotient $K_g/t$ loses one derivative at zero by integration from zero. Thus $g,h,s,\rho,I\!I$ through order $r$ use at most $r+1$ derivatives of $X$, and the connections and (4) use at most $r+2$. Direct parameter coefficients used as sources have these same bounds. The trace (5) uses at most one further spatial derivative of $Y$ than the requested trace norm. For (6) use the input sequence bound by its angular $C^{r+2}$ norm and (7) and its product versions. These facts give the first bound of (12) and both derivative bounds (13) by direct differentiation. The direct variations in the terminal rows are obtained by multiplying smooth traces and differentiating the disk map in its data and ellipse constants, subject to the same estimates.
2. At order $i$ the coefficients $a,b$ and the four quotients by $t^3$ of the extra coefficients in (9) cost at most $i+5$ derivatives of $X$, by the integral division formula and step 1. Their low norms tend to zero with $\epsilon_m$. The constants $M_i$ in (3) of the coupled proof can be taken at most $C_m(1+\|X\|_{i+3})$ by (7). For fixed $\mu,\delta\beta$ the source norm at order $i$ in that proof is bounded by
$$
   C_m\left(\|D\|_{i+4}
       +(1+\|X\|_{i+4})(\|D\|_5+|\delta\beta|+|\mu|)\right).
$$
This follows from the formulas for $F,H$ following (9) and division by the positive function $s$. Apply (4) of the coupled proof, with its highest order increased by ten if needed. The resulting bound for $(p,q,\delta\Omega)$ at order $i$ is at most
$$
    C_m\left(\|D\|_{i+12}+
       (1+\|X\|_{i+12})(\|D\|_{20}+|\delta\beta|+|\mu|)\right).
$$
3. The two scalar slopes in (10), (11) stay separated from zero by the low norm continuity of the geometric inverse and the angle estimate. The inhomogeneous values there are bounded by $C_m\|D\|_{30}$ before fixing the respective scalars, with a term $C_m|\mu|$ allowed at (10). Thus $|\delta\beta|+|\mu|\le C_m\|D\|_{30}$. Recovering $\zeta$ on the negative strip uses four more derivatives of $\chi p,\chi q$ by (11) of the angle proof. Multiplication by $dY$, extension to the positive side and multiplication by $(dY)^{-1}$ use at most one extra derivative of $X$ for their coefficients. Recovering the two positive-side variables uses one differentiation of $\zeta$, $\delta Y$ and the undifferentiated state tensors through the Lie derivative and $\delta\rho$. The product estimates therefore give the second bound in (12), with the same bound for $\zeta,p,q$ through order $r$.
4. For the last bound in (12) the only errors are the Lie derivative of the residual tensor from (4) and the two omitted products following (9), converted back by the bounded factors $s,\rho^{-1}$. The former uses one derivative of the residual and of $\zeta$. At the low orders of this bound the preceding counts give $\|(\zeta,p,q)\|_{101}\le C_m\|D\|_{150}$, since at most 20 extra derivatives are needed in steps 2 and 3 and the low ball controls the coefficients through order 200. The terminal and waist corrections were exact. This proves (12).

## A sign test for the added scalar

At $e=0$ and each sufficiently small $\alpha$ the exact rotational solution has $Y=\mathrm{id},\ \beta=\Omega=V=0$ and
$$
             U_{\rm rot}=(1-\sqrt{k_{\rm mat}(t)/t})/(Af)
$$
on the strip, with the ratio continued at zero. This is supported in the positive bump. Use the inverse here for a unit change of the prescribed waist amplitude, that is, put $D_w=1$ with all other requested changes zero. There are no omitted terms at a solution. The resulting correction to $\Omega$ is a continuous function $\Lambda(\alpha)$ satisfying
$$
                   \Lambda(0)=0,\qquad \Lambda'(0)\ne0.                 \tag{14}
$$
To see this, use fixed material coordinates for the geometric part of the differential. The change $L$ of (8) with $\delta\beta=0$ has normalized entries $p_*=\sqrt\sigma\,\delta u$, $q_*=\delta v/\sqrt\sigma$ in the disk notation. At $Y=\mathrm{id}$ these are $(t/k_{\rm mat})^{1/4}(p,q)$ by the formulas for $s$ and the material $u,v$. The first-order material equations at a rotational solution are precisely
$$
       (p_*)_t=(q_*)_z,\qquad
       (q_*)_t=-k_{\rm mat}(p_*)_z+\delta\Omega\, S\sin(2z).
$$
Indeed without the forcing these are (1) of the disk proof linearized and rescaled by $t=\sigma x-a$. On the support of the added row $k_{\rm mat}=t$ and $p_*=p,\ q_*=q$, and the forcing has positive sign in the solved equation by (9). The pure frequency-two solution with $(p_*)_2(l)=1$ satisfies the mean test (10) since the reference is rotational. The recovered angle has no effect on the linear normalization (11) there. By uniqueness it is the required inverse, with $\delta\beta=0$.

Write $m_2(\alpha)$ for the terminal defect of the homogeneous scalar solution with these initial data, now at the profile $t+\alpha b_+$. By the Wronskian identity in the Airy proof,
$$
        Y_2(T) \left.\frac{d}{d\alpha}m_2(\alpha)\right|_0
                        =4\int b_+ Y_2^2\,dt>0.
$$
The terminal defect is affine in the forcing, with nonzero slope at $\alpha=0$ by the choice of $S$. Therefore $\Lambda(\alpha)$ is minus the homogeneous defect divided by that slope at the same $\alpha$. This proves (14), including the strict opposite signs at any sufficiently small pair of fixed parameters $\pm\alpha_0$. These first variations alone do not give nonlinear solutions. They provide a sign test once an error smaller than first order in the amplitude is available uniformly on that parameter interval.
