# A nonlinear solution from the flat cone through the parabolic ramp and the entire ellipsoidal pole

**Proved.** The full nonlinear [ellipsoidal disk map](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) extends backwards through the positive curvature ramp and the entire conical strip of the [isolated mode sphere](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md). One real sequence of angular inputs at the flat side is free, with a specified weighted radius $.0014$ and no frequency cutoff. The construction solves the exact metric equations. Its output at that same circle includes a ratio of the mixed and angular entries with one extra angular derivative. Both the interior and the edge are part of one regular $C^2$ immersion for each input. The norms below allow one full derivative in the data and two in that ratio. The solution near zero is embedded.

The angular coordinate for the input follows the ruling across the flat part. It is fixed to the ordinary reference angle at the ellipsoid. The shift relating the two angles at the outer boundary of the cone is itself determined by the solution. At the end we describe the equations left to match this disk to a waist. **The exact match on the negative part, a large amplitude and a motion of the unmarked image remain open.**

## The equations in a transported angular coordinate

Translate the $x$ variable of the isolated mode construction to put the start of the cone at zero. In this proof use
$$
 \begin{gathered}
    .0755<X<.0760,\quad w=10^{-5},\quad L=X+w,\quad q=2.20,\quad
     B=0\ \ (0\le x\le X),\qquad B=q^2(x-X)/w\ \ (X\le x\le L),\\
    f=1/R,\quad p=f',\quad f''=B f,\qquad A^2=1+p^2,
      \qquad |pf|\le .60,\quad A^2\le1.42 .
 \end{gathered}
$$
The last two bounds follow from the profile estimates there, since $f\le .924$ and $|p|\le .633$ on this strip. As in (1) of the disk map, put $J=R n$ for the angular normal curvature $n$, and $u=(A J-1)/A^2$, $v=R^2m$ with $m$ the mixed curvature. To avoid confusion with the mode indices below, $m$ here denotes a field. Define
$$
       W=\frac1{A J},\qquad V=A^2 v W,\qquad S=\frac{pf}{A^2}.
$$
Choose the label $\eta$ to be the material angle $\theta$ at $x=L$, and transport it by $\theta_x=-V$. All $x$ derivatives of the new fields in what follows are at fixed $\eta$. Put $H=\theta_\eta/W$ and write
$$
                      W=1+A^2P,\qquad V=A^2Q .
$$
Then
$$
 \begin{aligned}
 W_x&=-V_\eta/H-SW(B-BW^2-V^2),\\
 V_x&= B W_\eta/H+SV(B+BW^2+V^2),\\
 H_x&=SH(B-BW^2-V^2). 
 \end{aligned}                                                           \tag{1}
$$
To verify, use the disk equations at fixed $\theta$ with $D=A J,\ U=A^2v$. They read
$$
        D_x=U_\theta+S(BD-(B+U^2)/D),\qquad
        U_x=((B+U^2)/D)_\theta+2BSU .
$$
Taking $W=1/D,\ V=U/D$, subtracting $V\partial_\theta$ and using $\theta_\eta=H W$ gives the first two equations. The last follows from $(\theta_\eta)_x=-V_\eta$. Conversely, (1) gives $(HW)_x=-V_\eta$, so after integrating $\theta_x=-V$ from $L$ this coordinate identity holds everywhere if $H(L)W(L)=1$. In the flat part $\theta_x=-V$ follows the kernel of the second form. Indeed its mixed and angular entries in $(s,\theta)$ coordinates are $R m$ and $R J$ and $ds/dx=A/f^2$.

Use $D_h=H^{-1}-1$. Removing the common linear factor $A^2$ gives a convenient separated linear part,
$$
 \begin{aligned}
       P_x&=-Q_\eta+G,\qquad Q_x=B P_\eta+I,\\
       G&=-D_h Q_\eta+pf[3BP^2+B A^2 P^3+(1+A^2P)Q^2],\\
       I&=B D_h P_\eta+pf Q[2B P+B A^2P^2+A^2 Q^2],\\
       1+D_h&=(1+A(L)^2P(L))
             \exp\left(\int_L^x pf[2BP+B A^2P^2+A^2Q^2]\,dx\right).
 \end{aligned}                                                           \tag{2}
$$
Here $G,I$ are at least quadratic at the origin. In particular the derivative of $P$ in the second forcing is multiplied by $B$. Using the original material angle throughout would leave a transport derivative at zero curvature.

## The angular data and the nonlinear terminal conditions

Use even frequencies $j=2,4,\ldots$ with $P,G$ cosine series and $Q,I$ sine series in $\eta$. Allow a mean for the cosine series only. Let $P_j,Q_j$ denote the respective ordinary coefficients. We prescribe
$$
                    P_j(0)=a_j,\qquad
                 \sum_{j\ge2}(1+j)|a_j|\le .0014 .                       \tag{3}
$$
All sums over positive modes use only the even ones.

At $L$ we have $\eta=\theta$ and, using $W=1+A^2P$,
$$
       u=-P+E,\qquad v=Q-F,\qquad E=A^2P^2/W,\quad F=A^2P Q/W .
$$
Send $(u_j-v_j/q)/2$ to the disk map with its angular weight parameter equal to one. Let $b_j$ and $c$ denote the returned $B_j(1)$ and $Q_0(1)$ in the notation of that result. Then the equations at the right end are
$$
       Q_j(L)-qP_j(L)=\ell_j,\qquad P_0(L)=\ell_0,\qquad
       \ell_j=2q b_j-q E_j+F_j,\qquad \ell_0=E_0-c .                      \tag{4}
$$
In (4) all the coefficients on the right are computed using the current trial fields at $L$. These identities are equivalent to agreement of the full $u,v$ traces at a fixed point, including the mean.

## A uniform linear estimate across the degeneracy

Let $\mu=1/X$ and set
$$
      s(x)=\sqrt{B(x)},\qquad d_j(x)=s(x)+\mu/j \quad(j\ge2).
$$
In this part $s(x)$ denotes a weight, independent of the arclength used earlier. For a single positive mode define
$$
  \begin{aligned}
  M_j&=\sup_x\max(|P_j|,|Q_j|/d_j),\\
  g_j&=\sup_x |G_j|/(\mu+j s),\qquad
  i_j=\sup_x |I_j|/(\mu^2/j+j B).
  \end{aligned}
$$
For given sources and boundary data the system is
$$
   P_j'=-j Q_j+G_j,\qquad Q_j'=-j B P_j+I_j .
$$
We claim its solution with (3) and (4) exists uniquely and
$$
                  M_j\le |a_j|+|\ell_j|/q+5g_j+4 i_j .                  \tag{5}
$$
For the mean just integrate $P_0'=G_0$ from the right, using $M_0=\sup |P_0|$ and $g_0=\sup |G_0|/\mu$. Thus $M_0\le|\ell_0|+1.001g_0$ since $\mu L<1.001$.

For the proof take two solutions of $Y''=j^2 B Y$,
$$
      F(0)=0,\quad F'(0)=j,\qquad
      Z(L)=1,\quad Z'(L)=-jq.
$$
The letter $F$ here denotes only a scalar fundamental solution. Use $F_1=F'/j,\ Z_1=-Z'/j$ and
$$
       \Delta=F Z_1+F_1 Z=Z(0)=qF(L)+F_1(L).
$$
All terms are nonnegative, $F_1\ge1$, $Z\ge1$, $Z_1\ge q$, by the differential equation from the two ends. On the cone $F=jx,\ F_1=1,\ Z_1$ is constant. We use
$$
 \frac{Z_1}{Z}\ge s,\qquad
               \frac{F_1 Z_1}{\Delta}\le d_j .                            \tag{6}
$$
For the first, $r=Z_1/Z$ satisfies $r'=j(r^2-B)$ with terminal value $q$ and $s$ increases, so comparison backwards gives $r\ge s$. Equivalently integrate the equation for $r-s$ with its linear coefficient $j(r+s)$ and forcing $-s'$, using that $s'$ is integrable. For the second, on the cone use $\Delta\ge j X Z_1(X)$. On the ramp $F_1/F$ satisfies $r'=j(B-r^2)$ and starts at $\mu/j$. The increasing upper barrier $s+\mu/j$ proves (6) there.

One additional estimate uses the linear ramp:
$$
                 \int_x^L j s(t) Z_1(t)\,dt\le \tfrac83 Z_1(x).            \tag{7}
$$
Put $a=(q^2/(jw))^{1/3}$. On the part $s\le a$ we have $\int j s\,dt\le2/3$ by direct integration of the square root, and $Z_1$ decreases. On the remaining part, $Z_1/Z\le2s$ by backwards comparison: $(2s)'=q^2/(w s)\le j s^2<j((2s)^2-B)$, with the required terminal inequality. Therefore $j s Z_1\le 2j B Z=-2 Z_1'$. This proves (7), including when only the first part is present.

The homogeneous contributions to $(P_j,Q_j)$ are
$$
             a_j (Z,Z_1)/\Delta-\ell_j(F,-F_1)/\Delta .
$$
In the first, $Z_1(x)/\Delta\le1/(jX)$ since $Z_1$ decreases. In the second, $F_1/\Delta\le d_j/q$ on the ramp by $F_1/F\le d_j$, and on the cone by $\Delta\ge q jX$. The bounds for the first components follow immediately. For clarity the following are the two Green kernels, with the factor $1/\Delta$ understood. The column variable is the source location $t$.
$$
\begin{array}{c|cc}
  & x<t & x>t\\ \hline
  G_j(t)&-Z_1(t)(F(x),-F_1(x))& F_1(t)(Z(x),Z_1(x))\\
  I_j(t)& Z(t)(F(x),-F_1(x))& F(t)(Z(x),Z_1(x))
\end{array}
$$
Their jumps are the two unit columns. This also proves invertibility by $\Delta>0$.

For the part of $G_j$ bounded by $\mu g_j$, the first kernel has absolute entries at most $1,d_j(x)$, respectively, by monotonicity and (6). Integration costs $\mu L<1.001$. For the part bounded by $j s g_j$, the contribution of $t\le x$ costs at most one in the normalized two entries. Indeed
$$
        \int_0^x j s(t)F_1(t)\,dt\le s(x) F(x),\qquad s(x)Z(x)\le Z_1(x).
$$
The contribution from $t\ge x$ costs at most $8/3$ by (7) and (6).

For the part of $I_j$ bounded by $j B i_j$, the first component kernel is nonnegative. Its integral against $jB$ is at most one, since the constant solution $P_j=1,\ Q_j=0$ for this source has extra nonnegative first components from $a_j=1,\ell_j=-q$. The second component costs at most $2d_j(x)$ before normalization, using $\int_0^x jB F=F_1(x)-1$, $\int_x^L jB Z=Z_1(x)-q$ and (6). For the remaining source bound $\mu^2 i_j/j$, the absolute entries of the second kernel at $t$ are at most $jt,1$. For the first entry use $F(t)/F_1(t)\le jt$, since $F_1$ increases and $F(t)=\int_0^t j F_1$. For the second use monotonicity on either side of $x=t$. The normalized costs are at most $(\mu L)^2/2,\mu L$. Together these estimates prove (5).

## A ball for the full nonlinear solve

Use weights $w_j=1+j$ and $r=.002$. Take the complete ball of continuous coefficient functions with
$$
                 \sum_{j\ge0}w_j M_j\le r .                             \tag{8}
$$
All sums include the mean when it is present. Thus the ordinary weighted cosine or sine norms, with coefficient suprema over the strip, are bounded by $r$ for $P$ and $9r$ for $Q$, since $d_j\le q+\mu/2<9$. These ordinary norms are the weighted absolute Fourier norms, so products obey the convolution bound. Evaluations at a single end are contractions in these norms.

Calculate (2) and (4) on an input in (8), and use (5) to solve the linear equations with these now fixed sources and with data (3). Here are explicit size and Lipschitz bounds. In giving scalar majorants in the variable $r$ below, their derivatives at $.002$ bound the corresponding Lipschitz constants on the ball. Indeed the majorants are sums, products, integrals bounded by interval length, geometric series with positive coefficients, and exponential series. The difference of two products is bounded by placing the difference in one factor at a time and using the common bounds in the others. For the disk fixed point we use its uniform Lipschitz constant separately.

First the ordinary norm of $D_h$ is bounded by
$$
     e(r)=(1+1.42r)\exp\left(.60\cdot .077(10r+1.42(5+81)r^2)\right)-1 .
$$
In particular $e(r)<1.90r$ and $e'(r)<1.91$. For the derivative in $G$ we have
$$
          \sum_{j\ge0}w_j g_j(D_h Q_\eta)\le e(r)r ,
$$
where the notation denotes the source norm used in (5). To see this, for any pair of signed indices with absolute values $i,l$ and output of absolute value $j$, the coefficient estimate is just
$$
     \frac{w_j}{\mu+j s}(\mu+l s)\le w_iw_l .
$$
For $j\ge l$ use the ratio of the denominators and submultiplicativity, and for $j<l$ use that $(1+x)/(\mu+xs)$ increases since $\mu>s$. Correspondingly $B D_h P_\eta$ in the $i_j$ norm costs at most $1.5 e(r)r$, since for $j\ge2$ the ratio
$$
                  \frac{w_j B l}{w_i w_l(\mu^2/j+jB)}
$$
is at most $(1+j)/j$. These arguments use the two signed coefficients of a cosine or sine, whose absolute sum equals the amplitude.

For $B Q P$ and $B Q P^2$ in the second source the coefficient cost from the $Q$ weight is at most $9/2$, since $B/(\mu^2/j+jB)\le1/j$. For a triple in $Q^3$ producing $j\ge2$ at least one input has absolute index $l\ge j/3$. For this index
$$
             \frac{d_l}{\mu^2/j+j B}
              \le\frac{j s+3\mu}{\mu^2+j^2s^2}\le\frac{3.5}{\mu}.
$$
The other two cost at most $9$ each. This estimate is applied to each triple once. It uses the one-derivative gain at the flat end of the strip.

Altogether the two weighted source sums $\sum w_j g_j,\sum w_j i_j$ have the respective majorants
$$
 \begin{aligned}
 g(r)&=e(r)r+\frac{.60}{\mu}\{15r^2+5\cdot1.42 r^3+
                                             (1+1.42r)81r^2\},\\
 i(r)&=1.5e(r)r+.60\{9r^2+1.42(9/2)r^3+1.42\cdot81(3.5/\mu)r^3\}.
 \end{aligned}
$$
Using $\mu\ge1/.076$ gives
$$
                g(r)<7r^2,\quad g'(r)<14r,\qquad
                i(r)<9r^2,\quad i'(r)<18r .                            \tag{9}
$$

To check the terminal map, put
$$
 \begin{aligned}
     a(r)&=\tfrac12(1+9/q)\,r/(1-1.42r),\qquad t(r)=a(r)/.49,\\
     u(r)&=t(r)+.215t(r)^2,\qquad b(r)=u(r)^2/(1-1.42u(r)).
 \end{aligned}
$$
The scalar $a(r)$ bounds the norm sent to the elliptic disk and is below $.0052$. The solution variables of the [disk iteration](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md#a-contracting-iteration-with-the-input-at-the-outermost-circle) are bounded by $t(r)$, and their Lipschitz constant by $a'(r)/.49$, since the input terms in that iteration cost at most the input norm and the contraction factor is below $.51$. Its full complex field is therefore bounded by $u(r)$ and its nonlinear quotient $T$ by $b(r)$, with the corresponding derivative bounds. At the right end the disk outputs satisfy
$$
                     |c|+\sum w_j |b_j|\le .71\, b(r).
$$
Indeed use the full mean equation $(y^2 Q_0)'=y\gamma T_0$ there, costing at most $1.25/2$, and the positive exponential coefficient at each $j\ge2$, costing at most $(1.25+1.42 j)/(2(j+2))\le .71$. They use disjoint input coefficients. The same linear bound applies to differences of the quotients. Thus the total terminal cost in (5), including the mean, has majorant
$$
    h(r)=1.42 b(r)+\frac{1.42(1+9/q)r^2}{1-1.42r},\qquad
                     h(r)<48r^2,\quad h'(r)<96r .                       \tag{10}
$$

By (3), (5), (9) and (10), the new norm is bounded by
$$
                  .0014+(48+5\cdot7+4\cdot9)r^2 < .002,
$$
with Lipschitz constant at most $(96+5\cdot14+4\cdot18)r<.48$. This proves convergence to a unique solution in (8) for each fixed input (3). No limit in the shape parameter $X$ or in the size of the input is needed. In particular
$$
              \sum_{j\ge2} (1+j)j |Q_j(0)|\le\mu r                       \tag{11}
$$
by the value $d_j(0)=\mu/j$ in (8).

## Complete geometry on the disk and the remaining matching equations

The weighted convergence gives continuous $P,Q$ with continuous angular derivatives. The inverse $W^{-1}$ and $H$ are regular by (2) and the bounds. Equation (2) gives continuous $x$ derivatives for $P,Q$ by integration of its coefficient equations: the angular derivatives converge absolutely uniformly, so the resulting series of right sides do as well. In particular the transported angle obtained by integrating $\theta_x=-V$ with $\theta(L,\eta)=\eta$ is a $C^1$ diffeomorphism on each circle since $\theta_\eta=HW>0$ by (1). It has the full period and the two mirror symmetries by the oddness and $\pi$ periodicity of $Q$. Thus $u=-P/W,\ v=Q/W$, expressed in the original angle, solve (1) of the disk map with $1+A^2 u=1/W>0$. The second form extends continuously across both ends of the positive ramp. Only the angular derivatives and the two radial derivatives in the first-order system are needed, so the slope changes of $B$ pose no regularity requirement on $k_x$.

Equation (4) gives the same second form as the disk at the joining circle. Integrate the frame and position from the disk along the meridian segments in the original angle. The prescribed angular equations hold by Gauss and Codazzi, since differentiating the radial equations with respect to angle leaves a homogeneous linear system for the discrepancies. This gives periodic positions, agreement of two-jets at the join, and a $C^2$ immersion of the entire disk from $x=0$ to the pole. By the contraction estimates its shape in regular frames converges uniformly to the reference shape as the input tends to zero. Integration gives $C^2$ convergence after alignment, so by compactness and local graph charts small inputs give embeddings. No global reach is asserted here for arbitrary data in (3).

For a waist-side solution of the negative part let $u^-,v^-$ be the two traces in the original material angle at $x=0$. The free inputs $a_j$ determine both $\Theta(\eta)=\theta(0,\eta)$ and the complete traces $P,Q$ here. Near the reference solution the remaining equalities can be written as
$$
 \begin{aligned}
 v^-(\Theta(\eta))&=Q(0,\eta)/W(0,\eta),\\
 u^-(\Theta(\eta))+P(0,\eta)/W(0,\eta)&=\text{constant in }\eta .
 \end{aligned}                                                            \tag{12}
$$
The constant must then be zero if both frame periods close. Indeed these are the same hypotheses as in (10) of the disk map: equality of the mixed entries and a constant difference in $J$, because $A$ has just one scalar value on that latitude. The reference meridian vector has vertical projection $1/A$ and $A^2<1.42$, so the integral test there applies again. Matching (12) is still required. In particular (11) controls one derivative of the outgoing mixed quantity in the transported coordinate, while the first line of (12) also involves the solution-dependent angle and the factor $W$.
