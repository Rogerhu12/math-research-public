# R1684. A travelling angular height on a closed rotational metric has a helical obstruction

Consider a spatial $C^2$ immersion with metric $g=ds^2+r(s)^2 du^2$ on the two-torus. The angular coordinate has period $2\pi$. Allow a fixed angular shift on closing the other coordinate. The positive $C^2$ function $r$ has period $S$ in $s$. Set $dx=ds/r$, $p=r_s$ and use prime for $d/dx$. For an integer $j\ge1$ assume
$$
                    p^2+p'<j^2
$$
throughout. Then $|p|<j$ by considering the extremes of $p$. Fix any spatial unit direction $h$.

There is no height $F\cdot h$ or half squared distance $|F-O|^2/2$ of the form
$$
              f=a(x)+\Re\left(b(x)e^{iju}\right),\quad b\not\equiv0.   \tag{1}
$$
Here $a$ is real periodic and $b$ may be complex with the twist necessary to respect the chosen identification. This includes arbitrary changes in the phase of the angular mode. There is no assumption that the other two position coordinates have simple angular dependence.

We also give a necessary condition for the **highest** frequency $j$ of a finite height with other harmonics, or of half squared distance with finite angular spectrum. In particular the phase-varying alternative can really satisfy the intrinsic scalar equation locally. The obstruction uses actual spatial closure.

## Classification of the leading term

The complex first integral used here is already equation (3) of the [R150 supplement](../../visible-flex-exact-nearby/results/R150-supplement-highest-harmonic-first-integral-and-turning-circle-seed.md) on its ordinary branch. See [R150](../../visible-flex-exact-nearby/results/R150-alternative-transverse-first-harmonic-rotational-collars.md) for a first-harmonic height on an open belt. This also gives the antecedent of the complex integral in R1676. Here we use the two periods on a torus, including the mean equation and the obstruction to physical closure on each latitude. By [R1676](R1676-single-circle-rigidity-from-finite-angular-height.md), on components of $b\ne0$ there is a constant projective ratio
$$
                    [r^2(b'-pb)^2:b'^2-j^2 b^2].
$$
It applies equally to the two scalars, since the coefficient of frequency $2j$ is homogeneous quadratic in the top term alone. Write $v=(b/r)'/(b/r)$. The exceptional ratios zero and infinity give $v=0$ or $v=\pm j-p$, respectively. The latter is impossible by periodic modulus or by bounded logarithmic derivative at a finite zero. The former gives $b$ a constant multiple of $r$ on the whole circle by continuity.

For a finite nonzero quotient $C$ write $t=r^2/C$. Then
$$
          (1-t)v^2+2pv+p^2-j^2=0,\qquad H=j^2-(j^2-p^2)t .             \tag{2}
$$
For nonreal $C$ the two roots are distinct everywhere and bounded. No finite endpoint is possible, so the component is the full meridian. Set $D=\sqrt H$ with positive real part. This is periodic and $D^2-p^2=(j^2-p^2)(1-t)$ does not vanish. The solution has one fixed choice of sign in $v=(-p\pm D)/(1-t)$. The integral of the real part of $-p/(1-t)$ over a period vanishes by taking the derivative of $\log(\sqrt{|1-t|}/r)$. But
$$
        \frac{D}{1-t}
          =\frac{D p'-pD'}{D^2-p^2}+\frac{j^2}{D}\left(1-\frac{p'}{j^2-p^2}\right).                 \tag{3}
$$
This follows by differentiating $H$ and using $t'=2pt$. The first term on the right has zero integrated real part, being the derivative of $\frac12\log |(D+p)/(D-p)|$ after taking the real part. The second term has strictly positive real part. Hence neither choice permits a periodic modulus.

For real $C$, a maximum of $|b/r|$ on the torus has $b\ne0$ and $v$ purely imaginary and nonzero. Thus $H<0$ and $t>1$ there. The endpoint argument (11) of R1676 applies on the universal cover. Neither a zero of $b$ nor an endpoint with $H=0$ and $b\ne0$ is possible under $p^2+p'<j^2$. Consequently on the **whole** meridian $0<C<\min r^2$, and for a continuous lift of phase $\phi$,
$$
      b=c\sqrt{r^2-C}\,e^{i\phi},\qquad
             \phi'=\pm\frac{\sqrt{(j^2-p^2)t-j^2}}{t-1},\qquad c>0,   \tag{4}
$$
with a fixed sign. In particular the phase winding, corrected by the specified twist, must be an integer multiple of $2\pi$. This completes the leading-term classification.

## The single harmonic and its nonclosing model

A compact immersed surface has an elliptic point. For example at a farthest point from a fixed origin the negative semidefinite Hessian of half squared distance forces a definite second form. Hence $K$ is nonzero somewhere, excluding also a constant $r$.

Assume (1). The coefficient of frequency $j$ in the height equation is
$$
    (a''-pa')(p b'-j^2 b)+p a'(b''-p b')-2p'a'b'=0.
$$
The coefficient of $a''$ is nowhere zero, since in the proportional case $p b'/b=p^2<j^2$, while (4) has nonzero imaginary logarithmic derivative. The real periodic function $a$ must have a critical point. The homogeneous linear equation for $a'$ shows that $a$ is constant.

In (4) put $R=\sqrt{r^2-C}/j$ and $\psi=ju+\phi(x)$. On the universal cover consider
$$
       F_*(x,u)=\left(R\cos\psi,R\sin\psi,\sqrt C\,u+Z(x)\right),
                         \qquad Z'=-jR^2\phi'/\sqrt C .
$$
Its angular squared speed is $r^2$ and its mixed entry vanishes. Its meridian squared speed is
$$
      R'^2+R^2\phi'^2\,r^2/C
        =\frac{r^4p^2+r^2[j^2(r^2-C)-r^2p^2]}{j^2(r^2-C)}=r^2.
$$
Thus (1), up to its constant, is a constant multiple of the first coordinate of this true immersion. The height equation is $\det_g\nabla^2 f+K|\nabla f|^2=K$. At a point with $K\ne0$ the multiplier must have absolute value one. Choose the phase so that $f=a+R\cos\psi$.

The exhibited helix itself does not close after an angular period. One has to rule out a different development with the same height. At any stationary radius, use $E=F_s,T=F_u/r,N=E\times T$. Since $p=0$ and $R'=0$ there,
$$
          E\cdot h=-(R\phi'/r)\sin\psi,\qquad
          T\cdot h=-(jR/r)\sin\psi,\qquad
          (N\cdot h)^2=\cos^2\psi.
$$
Here the sum of the first two squared coefficients is one by (4). Since $N$ is $C^1$ and every zero of $\cos\psi$ is simple, $N\cdot h=\pm\cos\psi$ with a single sign. Along this latitude $E_u=r m N$ and $T_u=r n N$. Projection on $h$ shows that $m,n$ are constant on the entire ring and $m\ne0$. Then $mT-nE$ is one constant spatial vector whose pairing with $F_u$ is the nonzero constant $rm$. This contradicts closure, independently of the other two coordinates.

Finally suppose $b$ is proportional to $r$. The analogous model has $R=r/j$, constant phase and $Z'=r\sqrt{1-p^2/j^2}$. Again the height equation fixes the multiplier, giving $f=a+(r/j)\cos(ju+\phi)$. Now
$$
             (N\cdot h)^2=(1-p^2/j^2)\cos^2(ju+\phi).
$$
The same differentiability argument, with continuity also in $s$, fixes one sign on the whole universal cover. Match the model's normal component by an ambient reflection preserving its first coordinate if necessary. Wherever $N\cdot h\ne0$, the Hessian of height determines the full second form. Equality extends through the remaining lines by continuity. Integrating the frame equations from a single matched frame shows the actual immersion agrees globally on the cover with this model up to a rigid motion. Its last coordinate is strictly increasing with $x$ independently of $u$. No angular shift on returning in $x$ can close it.

This proves the single-harmonic assertion.

## Half squared distance with one angular harmonic

Now suppose that (1) gives $f=|F-O|^2/2$ for some fixed point $O$. The conclusion is the same. We have
$$
       \det\nolimits_g\nabla^2 f+K|\nabla f|^2=\Delta_g f+2Kf-1.
$$
Thus the right side of the displayed equation for the mean in the single-harmonic height argument becomes $r^2(b''-j^2 b-2p'b)$.

If $b$ is proportional to $r$, switch to arclength, let $M=j^2-p^2$, $P=\sqrt M$, $q=r_{ss}$. Cancellation of the constant multiplier gives
$$
    -M a_{ss}-p q a_s=-M-r q,\qquad
           (a_s/P)_s=1/P+r q/P^3 .
$$
Integration contradicts periodicity since $(p/P)_s=j^2 q/P^3$ gives
$$
           \oint (1/P+r q/P^3)\,ds=\oint P\,ds/j^2>0.
$$

In (4) reverse $u$ if needed to take the positive sign. Write $L=\sqrt{Mt-j^2}$ and $B=p b'-j^2 b$. Substitution and the top-frequency equation give
$$
 \begin{split}
 B&=iL(b'-pb),\qquad
 \frac bB=-\frac{1+i p/L}{M},\qquad
 \frac{b'}B=-\frac pM-\frac{i j^2}{LM},\\
 \frac{b''-pb'}B&=\frac{j^2-p't}{L^2},\qquad
 \frac{L'}{L}=\frac{pt(M-p')}{L^2}.
 \end{split}                                                         \tag{5}
$$
For instance, the fourth identity follows by dividing (1) of R1676 by $B^2$ and substituting $b'^2-j^2b^2=t(b'-pb)^2$. The mean equation becomes
$$
 a''+\left(\frac{L'}L-2p+\frac{2pp'}M+\frac{2i j^2p'}{LM}\right)a'
  =r^2\left(1+\frac{j^2-p't}{L^2}+\frac{2p'}M+\frac{2ip p'}{LM}\right).
$$
On an open interval where $p'\ne0$, the imaginary part forces $a'=r^2p/j^2$. Such an interval exists by the elliptic point argument. Substitution into the real part, taking left minus right and multiplying by $j^2 L^2/r^2$, yields
$$
                         j^2p'-M^2t=0 .
$$
But $p'<M$ and $Mt>j^2$. This proves the asserted exclusion for half squared distance.

## Eliminating every lower frequency in the proportional branch

Return to either scalar with finite angular spectrum. Suppose $b$ is proportional to $r$ at the top order $j$. If there is another positive order let $k<j$ be the next largest and $c$ its complex coefficient. In frequency $j+k$ only the cross terms of these two modes occur, as $2k<j+k$. In particular the right side for either scalar contributes nothing. In the orthonormal directions for arclength and angular position the Hessian of $r e^{iju}$ has diagonal coefficients $q$ and $-M/r$ and zero off-diagonal term after removal of the exponential. Polarizing the equation gives
$$
         -M c_{ss}-p q c_s+\lambda q c/r=0,
             \qquad \lambda=k(2j-k)\in(0,j^2).
$$
Divide by $P^3$ and integrate against $\bar c$. Twisted boundary terms cancel by the unit multiplier. Thus
$$
  0=\mathcal E_\lambda(c)=
       \oint\left(\frac{|c_s|^2}{P}+\lambda\frac{q|c|^2}{rP^3}\right)ds .
$$
But $\mathcal E_\lambda$ is a strict convex combination of $\mathcal E_0$ and $\mathcal E_{j^2}$. The former is nonnegative with only constant null vectors. The latter has the exact expression
$$
             \mathcal E_{j^2}(c)=
                 \oint \frac{r^2}{P}\left|(c/r)_s\right|^2 ds,
$$
by integration by parts using $(p/P)_s=j^2 q/P^3$. Since $r$ is nonconstant there is no common nonzero null vector. This excludes $c$ and reduces the proportional case to the single mode already ruled out.

Consequently **any** finite nonradial height or half squared distance satisfying the hypothesis on $p$ and its derivative must have at least two distinct positive modes and a genuinely winding top term of the form (4). In particular a reflection symmetry in $u$ of just the scalar itself suppresses this last option. When $\sup(p^2+p')<4$ this applies to every possible highest order $j\ge2$. The order-one obstruction requires the stronger bound with $1$. None of these statements excludes a scalar with an infinite angular tail.
