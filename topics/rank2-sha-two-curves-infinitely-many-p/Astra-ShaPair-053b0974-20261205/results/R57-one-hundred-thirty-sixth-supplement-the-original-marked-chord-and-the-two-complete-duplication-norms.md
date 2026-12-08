# The original marked chord in the fixed divisor left by the four-colour norm

**Status: proved.** These complete function and norm identities are intermediate results; neither usual-primary goal is proved.

Let $q$ be a sufficiently large split Gaussian auxiliary prime on the following base ray. Require $q\equiv13\pmod{24}$, $(73/q)=-1$, a primary generator $\pi=a+bi\equiv3+2i\pmod8$, and the twelve nonsquare conditions $(b_M/q)=-1$ of [R57.97](R57-ninety-seventh-supplement-a-single-norm-one-function-and-the-complete-unweighted-hecke-product-at-the-original-mark.md), formula (8). One may also impose $\pi\equiv-1\pmod3$ when retaining the three-division marking. We use the complete Lang-group formulas of [R57.128](../proofs/R57-one-hundred-twenty-eighth-supplement-one-fixed-chord-on-the-original-graph-and-the-opposite-lang-kernel.md), and the duplication and colour formulas of [R57.134](../proofs/R57-one-hundred-thirty-fourth-supplement-the-complete-original-product-on-two-actual-lang-groups-after-doubling.md). Their proofs use the indicated quadratic signs, the displayed 2-adic marking and nonsingularity of the fixed points. They apply on this base ray independently of the prescribed Frobenius class used in R57.125 and R57.127 for their moving-fibre assertions. The fixed class there, which has $(5/q)=-1$, is not imposed in this note.

Keep the remaining notation of R57.128, R57.130 and R57.134. Set $d=219,\ s^2=-d,\ \iota(x,y)=(-x,Iy)$, and $\tau:E_1\to E_d$, $\tau(Z,Y)=(dZ,d\sqrt d\,Y)$. Let $T_e^{(d)}=(e,0)$ for $e=0,\pm d$. Write $a_Q=507,a_D=144,D=[I]P,a_S=x(S),S=Q+D$; let $c(L)$ be the normalized line function of R57.128 on $E_d$, with $\operatorname{div}c=[Q]+[D]-[S]-[O]$. In this note the parameter called $c$ in R57.134 is denoted by $b$.

Let $V\in\mathcal K_\pm$ from R57.134, $Z=x(V)$, and form the actual translated elliptic point

$$

          L=\tau(V)+T_{-d}^{(d)},\qquad
          a=x(L)=d(1-Z)/(1+Z),\qquad X=3a.

$$

On the selected nonshort orbits $Z\ne\pm1$, by R57.134 and $\iota$-invariance. Both coordinates are therefore legitimate. The map $V\mapsto L$ carries the plus set into the actual opposite Lang group of $E_d$ and the minus set into $E_d(k)$. Because $\iota T_{-d}^{(d)}=T_d^{(d)}$, it carries $V\mapsto\iota V$ to $L\mapsto\iota L+T_0^{(d)}$. The latter order-four action, whose square is negation, is precisely the one defining the quotient $u=a+d^2/a$ in R57.130. Here its square is negation since $T_0^{(d)}$ is fixed by $\iota$. On the nonshort points $a$ is nonzero. The short original point is $V=T_0$, which gives $L=T_d^{(d)}$.

On writing $b^2=w=-Z/(Z-1)$, one has $a=d/(1+2w)$. Define

$$

 A=\left(\frac{949-8s}{67}\right)^2,\qquad
 B=\left(\frac{365+24s}{19}\right)^2,\qquad k_G=(67/19)^2.

$$

A bar changes $s$ to $-s$; $N(a-A)$ denotes $(a-A)(a-\bar A)$. Directly as rational functions on the elliptic abscissa,

$$

 G(w)=k_G\frac{a-121}{a-169}\frac{N(a-A)}{N(a-B)}
     =k_G\frac{X-363}{X-507}\frac{N(X-3A)}{N(X-3B)}.                \tag{1}

$$

Indeed the three distinct zeros in the $w$-coordinate are $49/121$ and $((52\pm3s)/187)^2$, and the poles are $25/169$ and $((-20\pm9s)/187)^2$. For the two quadratic pairs the corresponding $1+2w$'s are $(13\sqrt d\pm24I)^2/187^2$ and $(5\sqrt d\mp72I)^2/187^2$, taking $s=I\sqrt d$. Since $13^2d+24^2=187\cdot201$ and $5^2d+72^2=187\cdot57$, this gives the asserted six abscissas. The leading constant is $G(-1/2)=201^2/57^2=k_G$.

On every full $\langle\iota\rangle$-orbit of the old points the two abscissas on the translated grid are $a,d^2/a$. For $v_e=e+d^2/e$ put

$$

 J_{\rm old}(u)=\left(\frac{737}{247}\right)^2
    \frac{u-v_{121}}{u-v_{169}}\,
    \frac{(u-v_A)(u-v_{\bar A})}{(u-v_B)(u-v_{\bar B})}.             \tag{2}

$$

The product of the two values of (1) on this orbit is (2). In fact $(a-e)(d^2/a-e)=-e(u-v_e)$, and $N(A)/N(B)=(19/67)^2$, obtained from $N(1+2w)=(201/187)^2,(57/187)^2$. The constant in (2) is $k_G^2(121/169)N(A)/N(B)$. Consequently $B_*=(-35/97)\prod J_{\rm old}(u)$ over the full orbits arising from both sets of R57.134, including the group inside the rational Lang fibre. On the subcollection from $\mathcal K_+$, this is literally the same $u$-coordinate of the same points and the same four-element orbits appearing in R57.130. Its target factor there is $-a_Qa_D/a_S$ times $(u-v_{a_Q})(u-v_{a_D})/(u-v_{a_S})$. Formula (2) does not replace the original selector by the whole opposite Lang group.

There is also an oriented comparison on the fixed genus-two curve of R57.91. For $W$ on this curve write $L_2=\phi_2(W)$, $L_1=\iota\phi_1(W)$, so $x(L_2)=X$, $x(L_1)=(X-d)/2$; indeed $X=3dr^2/(r^2+2)$ and $b=-1/r$ gives $X=3d/(1+2b^2)$. This uses the same $w$ and $X$ as (1). Consider the single fixed rational function

$$

                         H(W)=G(w)\,c(L_2)c(L_1).                    \tag{3}

$$

The fibre $X=507$ consists of the four points labelled independently by $L_2=\pm Q,\ L_1=\pm D$. The values of $r$ are $\pm13/5$ and the two signs of the ordinate give the other involution. All intersections on this fibre are simple: the rational function $3dr^2/(r^2+2)$ has nonzero derivative at both $r$'s, and the genus-two double cover is unramified there. At the marked $W_*$ one has $L_2=Q,L_1=D$; the hyperelliptic involution $\jmath$ negates both. Thus the restriction of $\operatorname{div}H$ to this fibre is exactly

$$

                         [W_*]-[\jmath W_*].                         \tag{4}

$$

Both mixed-sign points have order zero. Indeed (1) has a simple pole at each point of the fibre and each relevant positive chord mark contributes one simple zero. In particular the denominator at $X=507$ does detect the two physical oriented marks together.

All other terms are the following explicit fixed cycle. Writing $L_2,L_1$ also for the maps to the elliptic curve, it is

$$

 X^*([363]+[3A]+[3\bar A]-[3B]-[3\bar B])
 +L_2^*([D]-[S]-[O])+L_1^*([Q]-[S]-[O]).

$$

Adding (4) gives the complete divisor of (3). In the local parameter $v=X-507$ put

$$

 g_{-1}=\lim_{X\to507}vG=\frac{400\cdot107\cdot29}{19\cdot61\cdot97},
 \qquad \kappa=a_Q-a_D=363.

$$

To check this constant, at $w=25/169$ the quadratic fraction in R57.134 equals $2140\cdot15660/(18468\cdot23668)$, and the single linear fraction has $v$-residue 144. At $R=Q,D$, the derivative in the abscissa is $c'_Q=-\kappa/(2y_Q)$ and $c'_D=\kappa/(2y_D)$. This follows from $c(V)c(-V)=-(x-a_Q)(x-a_D)/(x-a_S)$ and $c(-R)=2y_R/(a_R-a_S)$. The actual leading values at the two marked points are

$$

 \operatorname{lc}_{W_*}H=-g_{-1}\frac{\kappa^2}{8y_Qy_D},\qquad
 \operatorname{lc}_{\jmath W_*}H=g_{-1}\frac{4y_Qy_D}{(a_Q-a_S)(a_D-a_S)}.

$$

The $1/2$ in the first expression comes from $x(L_1)=(X-d)/2$. The mixed points retain their respective finite chord value and the same $g_{-1}$. Taking the product at $W,\jmath W$ gives the entire unoriented identity

$$

 H(W)H(\jmath W)=\frac{k_G^2}{2}
 \frac{(X-363)^2(X-144)(X-1233)}
      {(X-a_S)(X-d-2a_S)}
 \left[\frac{N(X-3A)}{N(X-3B)}\right]^2 .

$$

It retains all four conjugate old branches. In (3) the two abscissas generally require an extension to lift to $W$; (1) and (2) themselves use the original full finite products. The occurrence of the oriented fixed marking in (4) does not evaluate the remaining moving product.


## The complete two multiplication-by-two norms of the target chord

Use the translated parameter obtained from $-x/y$ at every point when taking a leading coefficient. Put $N=n_+$, and let $A_+$ now denote the product of the leading coefficients of $c$ on $E_d(k)$, as in R57.128. The opposite product there is $A_-$. Let $c_2$ denote the chord of $2Q,2D,-2S$, divided by its vertical line at $2S$ with leading coefficient one at $O$. Enlarge the fixed exclusion to make the three points $2Q,2D,2S$ of distinct full $\mu_4$-orbits and free of all two-torsion; these facts hold in characteristic zero, either by the Gaussian independence of the original $P,Q$, or by checking abscissas of their doubles. Let $c_{\rm fin}=\prod_{T\in E_d[2]-\{O\}}c(T)$. The exact isogeny norm is

$$

              \prod_{T\in E_d[2]}c(W+T)=2c_{\rm fin}\,c_2(2W).

$$

Its divisor on the target is the pushforward of $[Q]+[D]-[S]-[O]$. At the origin the derivative of $[2]$ on the parameter is $2$; the three finite values give precisely the displayed constant. In a complete fibre above $V$, taking translation parameters therefore contributes $2^{\operatorname{ord}_V(c_2)}$ compared to the target leading value. The order sum on $2\ker(1+\Phi_{E_d})$ equals $-1$, from the origin alone. On $2E_d(k)$ it equals zero, since all four divisor points occur.

Define $P_\pm(B)$ to be the monic polynomial with one root $B=x(V)^2$ per full $\mu_4$-orbit of $2E^\pm$, on the untwisted model. Define $H_\pm(B)$ by the same rule using the respective subset $\mathcal K_\pm$. All roots are simple: away from $E_1[2]$, equality of the squares means precisely that the points differ by an element of $\mu_4$. Thus $H_\pm\mid P_\pm$ in $k[B]$. Write $r_+=(2n-2)/4,r_-=(N/4-1)/4$ for the degrees of $P_\pm$, and $B_T=(x(2T)/d)^2$ for $T=Q,D,S$. At an ordinary full orbit the product of $c_2$ is

$$

                     -d^2\frac{(B-B_Q)(B-B_D)}{B-B_S}.

$$

In fact pair a point first with its negative, using the line and its vertical denominator, and then pair its abscissa with its negative under $\iota$. The short points of $2E^+$ are $O,T_0$ and $2E^-$ has only $O$. In the first case there are no collisions on any full orbit. This proves

$$

 A_-=\frac{(2c_{\rm fin})^{2n}}2\,c_2(T_0^{(d)})\,d^{2r_+}
                   \frac{P_+(B_Q)P_+(B_D)}{P_+(B_S)}.                \tag{5}

$$


In the other case the three marked values are simple polynomial roots. At the selected representative $V=2T$ on $E_d$, in its local translated parameter $t$ one has

$$

 (x(V+t)/d)^2-B_T
                  = (4x(2T)y(2T)/d^2)t+O(t^2).

$$

This is the invariant differential $dx/(2y)$. The other three members of that orbit have ordinary nonzero values; the parameter $t$ just selected varies them by the same group automorphism and does not change their values at $t=0$. For a missing root in degree $r_-$, the product of all the other $(B-B_T)$'s is $(-1)^{r_--1}P_-'(B_T)$. Combining the three orders $1,1,-1$ and the $(-1)^{r_-}$ from the orbit constant gives exactly one minus sign. Consequently

$$

 A_+=-(2c_{\rm fin})^{N/4}d^{2r_-}
      \frac{4x(2Q)y(2Q)x(2D)y(2D)}{d^2x(2S)y(2S)}
      \frac{P_-'(B_Q)P_-'(B_D)}{P_-'(B_S)}.                         \tag{6}

$$

In particular these are ordinary values on one full Lang polynomial and actual derivatives at the collisions on the other. They do not involve an implicit division by a vanishing value.

The full factor in R57.134 can likewise be used on exactly this $B$-line, since the shared orbit coordinate above is $u=2d(1+B)/(1-B)$. For every nonshort orbit (2) therefore evaluates at precisely the point $B=x(V)^2$ occurring as one of the roots of $H_+$ or $H_-$. This identifies the actual old factors in the two full Lang polynomials together with their residual selector.

## The colours of the three collision fibres on a fixed subray

One may additionally arrange that none of $B_Q,B_D,B_S$ is a root of $H_-$. This is an assertion about three actual supersingular colours and the current geometric factorization. In the split Hamilton representation the source slopes are $\ell=I x(T)/d$, since one starts before doubling at $\tau^{-1}T$. First columns $(A,B)$ giving each such slope, in the order $Q,D,S$, are

$$

          (169I,73),\qquad(48I,73),\qquad(12480+4991I,8833).

$$

Complete each to the genuine Hamilton element $g=\left(\begin{smallmatrix}A&-\bar B\\ B&\bar A\end{smallmatrix}\right)$; conjugation of the Gaussian coefficients in this matrix is the ordinary one. Its norm $M=N(A)+N(B)$ is respectively $33890,7633,258682370$, factoring as $2\cdot5\cdot3389,\ 17\cdot449,\ 2\cdot5\cdot17\cdot449\cdot3389$. Choose the primary generator $\pi=a+bI$ to satisfy $\pi\equiv1\bmod 5\cdot17\cdot449\cdot3389$ in the Gaussian integers. These conditions are compatible with the weaker base ray specified above. For this additional assertion take the first alternative of [R57.106](R57-one-hundred-sixth-supplement-fixed-fourfold-lang-quotients-and-the-original-marked-point.md): at every odd prime occurring in the last column of the twelve rows of R57.97 (8), impose positive quadratic character. Impose $\pi\equiv1$ at $5,17,449,3389$. At every overlapping odd modulus this value has square norm and thus gives exactly the first alternative. Those odd sign moduli are prime to $2,3,73$; the conditions at $3,73$ and the dyadic prime are retained independently by the Chinese remainder theorem. The fixed witness class with $(5/q)=-1$ in R57.125 and R57.127 is a different subray and is not used here. The prime-ideal theorem on the resulting fixed Gaussian ray gives positive density.

At the line $\ell=\infty$ the normalized original norm-$q$ endomorphism is $\beta_\infty=-\pi$ with the chosen reduction $\pi(I)=0$; taking the opposite embedding only reverses the sign of its imaginary coordinate. Its real part is $1\bmod4$ and that imaginary coordinate is $2\bmod4$. The normalized quaternion at $g\infty$ is $g\beta_\infty\bar g/M$: its norm and real part are unchanged, it kills the stated line, and the integrality and the normalization of its three imaginary components follow directly from

$$

 (N(A)-N(B),\,-2\operatorname{Im}(A\bar B),\,-2\operatorname{Re}(A\bar B))/M

$$

for $g i g^{-1}$, up to a harmless simultaneous sign convention on the last axis. Every odd denominator divides the imaginary coordinate of $\beta_\infty$, and for even $M$ all three displayed numerators are even. In the first and third columns their halves modulo two are $(0,1,0)$; in the second column their reductions modulo two are $(1,0,0)$. Hence the original signed labels are $j,i,j$, by R57.124 (2). The choice of a different point over duplication changes the label by the action computed in R57.134; translations by $E_1[2]$ only permute $i,j$ on this pair. Thus no such fibre has label $\mathbf k$. All three belong to the complementary factor $P_-/H_-$ as simple roots, and in (6) one has the genuine equality

$$

        P_-'(B_T)=H_-(B_T)\,(P_-/H_-)'(B_T),\qquad T=Q,D,S.

$$

This distinguishes the evaluation on the selected subfactor from the collision in the complementary subfactor. A lower bound for the originally specified product over these selected groups still requires information on the factors at the other marked values.

For an independent numerical check on the two complete norms, the degrees $(r_+,r_-)$ at $q=157$ are $(8,11)$ and the three reduced $B_T$'s are $49,13,127$. The value and derivative quotients in (5), (6) are $8,58$; the resulting two complete products are $113,130$. At $q=2293$ the degrees are $140,146$, the three values $1615,187,1016$, the quotients $1247,1129$, and the products $1573,239$. These checks of the full-group identities use neither an extra ray nor a collision assignment for the selected subfactor.
