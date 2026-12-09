# The original two physical points and the Miller norm on the same genus-two curve

**Status: proved.** The two exact moving evaluations below use the same fixed function. Their equality and either original finiteness target remain unproved.

Let $E=E_{219}$, $d=219$, $K=\mathbf Q(i)$, $D=iP$, $S=Q+D$ and $\bar S=Q-D$. Use the Frobenius packet of R57.125 and R57.127, refined by finitely many additional fixed division data below. Write $\Phi=-\pi$ on $E/\mathbf F_q$, $\pi=a+bi$, $N=q+1+2a$, and $k=\mathbf F_q$. The rational functions of R57.136 are defined over this packet as well; its additional three-mark ray is not imposed. On the fixed curve and its two physical maps write

$$

 C:\quad d s^2=3(r^2-1)(2r^2+1)(r^2+2),\qquad
 L_2=\phi_2,\quad L_1=i\phi_1,\qquad X=x(L_2)=\frac{3dr^2}{r^2+2},\quad
 x(L_1)=\frac{X-d}{2}.

$$

The fixed original point $W_*=(13/5,396/125)$ maps to $(L_2,L_1)=(Q,D)$. The hyperelliptic involution $\jmath$ negates both points. Over the generic $X$ the four sheets have the two signs independently. In particular the involution over $L_1$ fixes that map and negates $L_2$.

Let $c=c_{Q,D}$ be the chord with divisor $[Q]+[D]-[S]-[O]$ and leading value one at $O$ in parameter $-x/y$. Put

$$

 A(X)=G\big((3d/X-1)/2\big),\quad
 H(W)=A(X)c(L_2(W))c(L_1(W)).

$$

Here $G$ is the actual R57.134 norm factor. In particular $A\in\mathbf Q(X)$, with its six finite abscissas and constant specified in R57.136. The formulas below use this same fixed $H$ for the source and the target.

## Six further regular evaluations of the original surface

Take the actual two-parameter surface function $\mathcal M_q$ of R57.121 and use the separable graph of slope $-i$ and its Frobenius counterpart:

$$

 f(t)=\frac{\mathcal M_q(t,P-i(t-Q))}
              {\mathcal M_q(t,P-i\Phi(t-Q))}.

$$

The local graph calculation of R57.121 after (3) applies to a separable morphism with nonzero differential and to Frobenius followed by a separable isogeny. In particular $f(Q)=L_q^{-8}$ in the original normalization. At every $t\in E(k)$ away from the exceptional pair the two arguments agree as points. Their restrictions have ratio one if the common surface point is regular and nonzero in the full construction. We establish that property at the six required places:

$$

             f(O)=f(D)=f(S)=f(-Q)=f(-D)=f(-S)=1.               \tag{1}

$$


We use the same rational prime $q_0=220018333$ as R57.125, with $\pi=-13957-5022i$ and $I=185101044$ its chosen square root of $-1$ in $k$. For the proposed pair $(t,X_0)$, $X_0=P-i(t-Q)=(x,y)$, the entire fixed $g$-fibre test is that of R57.125. In coordinates its two sign choices can be written

$$

 r^2=(d-2x)/(d+x),\quad V=(d-2x,2ry),\quad
 k_0^2=2d^2(r-13/5)/(r+13/5),\quad x(U)=d+k_0,\quad
 x(T')=k_0^2+4d^4/k_0^2+1 .

$$

Both signs at each square root, and each elliptic ordinate where involved, are included. The first component of the true translated test is $\delta_j\psi(0,t-V)$ by R57.121. In the second component the central term is $\beta'\psi(-3T',U)$ as in R57.125. Put $\theta=[(\pi^2-1)/3]=[56525788]+[46728036]i$. On $E(k_2)$ the nonzero value of $\theta$ detects precisely the nonzero class modulo $3E(k_2)$. The R57.125 proof needs in this translated test

$$

       R,U,T'\text{ defined over }k_2,\qquad
          \theta U\ne O\quad\hbox{or}\quad\theta(t-V)\ne O.    \tag{2}

$$

Indeed on $3$-torsion the first summand is isotropic. If $\theta U\ne O$ the second is anisotropic by $\beta'$ of norm prime to three on the indicated line, so they cannot cancel. If only the second test in (2) is nonzero, the $\delta_j$ summand survives on its column. Thus the target centre is outside the exceptional subgroup $L'$ in every actual $\beta'$-row. Every relevant preimage under the dual isogeny, whose kernel is killed by three, lies in $k_6$ and avoids the zero preimage by the same division test in R57.125. Now $\Phi^6$ on every old $R_0$ above a theta root is the hyperelliptic involution. After subtracting the fixed old two-torsion translate, a $k_6$-rational point of both $\Theta_{R_0}$ and $\Theta_{\jmath R_0}$ must be zero. Indeed equality of the corresponding effective degree-two divisor classes either gives the canonical class or forces equality of the two effective divisors themselves, in which case the unordered pair is again $R_0,\jmath R_0$. This is the old support avoidance used before projecting to the actual chord.

For reproducibility the test table gives $x(X_0)$, followed by the two bits packed as $[\theta U\ne O]+2[\theta(t-V)\ne O]$ for the two choices of $k_0$. For one choice of $r$ these are the two reported entries; changing $r$ gives the same pair as a multiset in the present calculation. Negating the other ordinates does not affect the test. All denominators are nonzero and the tested ordinates of $U,T'$ exist in $k_2$.

$$

\begin{array}{c|r|cc}
 t&x(X_0)&\multicolumn{2}{c}{\text{packed tests}}\\\hline
 O&52354398&1&1\\
 D&18241777&3&2\\
 S&210321235&3&2\\
 -Q&62562948&2&3\\
 -D&220017826&2&2\\
 -S&202430076&3&3
\end{array}

$$

The entries can be checked using the field and elliptic helpers of the R57.125 certificate. More explicitly take $k_2=k[w]/(w^2-2)$. For each indicated $X_0$ computed by the elliptic group law use both roots of the two displayed equations. Compute the ordinate square as $x(x^2-d^2)$ and test that it has a square root at $x(U),x(T')$. Compute the two indicators with ordinary elliptic addition and doubling over $k_2$, using $(x,y)\mapsto(-x,Iy)$ for $i$. The table records all these checks, not just the rational abscissas.

Take the finite normal field containing the six displayed fixed fibres, their required $3$-division markings, the earlier Frobenius tests, and the old support data. The branch coordinates, square-root tests and nonzero reductions on the finite $3$-torsion are preserved for Frobenius in the conjugacy class of this same $q_0$, with the appropriate marked place chosen. Exclude the fixed finite bad-reduction set. Chebotarev supplies a positive-density refinement of the original packet, on which every actual row in these six evaluations is a unit. Equality of the arguments now proves (1).

## The complete tame product at the two original points

On $E$ set $s_f(T)=f(T)/f(-T)$, and on $C$ put $F=s_f\circ L_2$. Its values at the six finite marked points and the origin follow from (1):

$$

 s_f(Q)=L_q^{-8},\quad s_f(-Q)=L_q^8,\quad
 s_f(\pm D)=s_f(\pm S)=s_f(O)=1.

$$

At the four geometric points above $X=x(Q)=507$ the divisor of $H$ has coefficient $+1$ at $W_*$, $-1$ at $\jmath W_*$ and zero at the two mixed-sign points by R57.136. Therefore these four points together contribute $L_q^{-16}$ to $F(\operatorname{div}H)$.

Here and below at a common zero or pole the evaluation denotes the leading coefficient in an indicated common local parameter, with residue-field norm on a closed point. We now handle all the other contributions. At $X=x(D)$ and $x(S)$ all the $F$-values are one. At $X=\infty$, where both elliptic maps reach $O$, the value is again one. At every other finite fibre in the support of $H$, the factor $c(L_2)$ is a unit. Hence the orders of $H$ agree on each pair obtained by fixing $L_1$ and negating $L_2$, even if the two individual $c(L_2)$ values differ. In particular this covers the complete additional $G$-support, and the fibres where the first leg takes the values $\pm Q,\pm D,\pm S$. At such finite supports $X-X(W)$ is a local parameter outside a fixed finite set of primes. In characteristic zero its only finite branch values are $0,3d,d,-d$; these do not occur at the remaining finite support. One sees this either directly from the displayed equation for $X$ and the hyperelliptic branch points, or from the two abscissas $X,(X-d)/2$. In this parameter the two leading $F$-values are exact reciprocals, including when they have nonzero orders. Thus every such pair contributes one. This computation is on the entire geometric fibre and descends by residue-field norms; it does not discard points of residue degree two or four.

Write $\operatorname{lc}$ for these compatible leading evaluations on $C$. The product of the tame signs is one: on each of the pairs just considered the valuations of $F$ are opposite and the valuations of $H$ equal, and at the other support $F$ is a unit. Weil reciprocity on the complete fixed curve gives

$$

 \prod_{W\in C}\operatorname{N}_{k(W)/k}
       \big(\operatorname{lc}_W H\big)^{\operatorname{ord}_W F}
 =\prod_{W\in C}\operatorname{N}_{k(W)/k}
       \big(\operatorname{lc}_W F\big)^{\operatorname{ord}_W H}
 =L_q^{-16}.                                                   \tag{3}

$$

The index of the product here ranges over closed points. The source on the left is the entire divisor of the two original surface graph restrictions; the right-hand evaluation is supported, after the explicit cancellations, at the two named physical points. In the R57.121 convention $L_q^3=\mathcal B_q^8 V^{-12a}$, so the cube of (3) reads $\mathcal B_q^{-128}V^{192a}$.

## The original Miller value from a norm of the same fixed function

Use the second elliptic projection to form the fixed field norm $K_2=\operatorname{N}_{K(C)/L_2^*K(E)}H$ on $E$. Put $a_T=x(T)$ and define

$$

 B_c(x)=-\frac{(x-a_Q)(x-a_D)}{x-a_S}.

$$

The equation of the line defining $c$ gives $c(T)c(-T)=B_c(x(T))$. In particular the leading sign is negative, since at $O$ the two values start with $z^{-1}$ and $-z^{-1}$. The generic deck involution over $L_2$ negates $L_1$; therefore, *as a rational function*,

$$

 K_2(T)=A(x(T))^2\,c(T)^2\,B_c((x(T)-d)/2).                 \tag{4}

$$

The norm along $L_1$ similarly equals $A(2x(T)+d)^2c(T)^2B_c(2x(T)+d)$. These identities take leading values after forming the rational functions and so apply at the ramified fibres too.

Apply Gaussian conjugation to the coefficients of $K_2$ over $K$ before reduction at the chosen prime. It fixes $A$, $Q$, $x(D)$, and the map $L_2$ and sends $D$ to $-D$ and $S$ to $\bar S=Q-D$. Define the two actual extra abscissas

$$

             u=d+2a_S,\qquad \bar u=d+2a_{\bar S}.

$$

In particular $u=(56445-74880i)/121$ and $\bar u$ is its conjugate. All six abscissas of $A$, and both numerator factors of $B_c$, now cancel with their true multiplicities. As an identity on $E$ one has

$$

       \frac{K_2(T)}{\bar K_2(T)}\frac{x(T)-u}{x(T)-\bar u}
         = \left(\frac{c_{Q,D}(T)}{c_{Q,-D}(T)}\right)^2.      \tag{5}

$$

This cancellation takes place before choosing a Lang kernel.

For the complete rational Lang group $G_+=E(k)$ take all leading coefficients in the parameter $z=-x/y$ translated to the relevant point. By R57.128 (4), applied with $D$ and with $-D$, their respective products of the chords are exactly $h_{N,Q}(-D)$ and $h_{N,Q}(D)$, where $h_{N,Q}$ has divisor $N([Q]-[O])$ and leading value one at $O$. For example the kernel-divisor proof there gives the first value as $\rho_Q\rho_D/\rho_S$; applying the same proof to the second fixed chord gives the other value with its sign. Consequently, with the R57.128 orientation $Y=h_{N,Q}(D)/h_{N,Q}(-D)$,

$$

 \prod_{T\in G_+}\operatorname{lc}_T(K_2/\bar K_2)
 \;\prod_{T\in G_+}\operatorname{lc}_T
        \left(\frac{x-u}{x-\bar u}\right)=Y^{-2},
 \qquad
 \left[\prod_{T\in G_+}\operatorname{lc}_T
       \left(\frac{K_2}{\bar K_2}\frac{x-u}{x-\bar u}\right)\right]^b
       = C_q^{-N}.                                               \tag{6}

$$

Here the last equality is the full-field $C_q^N=Y^{2b}$ of R57.94 and R57.128. Both factors at every point, including $O$ and the colliding abscissas, are retained. No choice of a square root in $k^\times$ has been made.

## Evaluation of the surviving linear factor

For an abscissa $x(U)=u$ choose either elliptic ordinate; similarly choose $\bar U$ with $x(\bar U)=\bar u$. Enlarge the fixed Frobenius packet to retain their behaviour at $q_0$. At that prime their abscissas are $88344510$ and $115309756$. The quadratic characters of $u(u^2-d^2)$ and $\bar u(\bar u^2-d^2)$ are respectively $+1,-1$ by direct powering modulo $220018333$. Thus $U\in G_+$ and $\bar U\in G_-=\ker(1+\Phi)$ on this refinement. The two labels here specify the original abscissas and have no implication that coefficient conjugation acts on $k$.

Let $F_+$ be the function of R57.128 with divisor $\sum_{T\in G_+}[T]-N[O]$ and leading value one at $O$, and let $\rho_U=\operatorname{lc}_U F_+$. Both $U,\bar U$ and their doubles avoid the short orbits after fixed exclusions. Set

$$

  E_q(u,\bar u)=\prod_{T\in G_+}\operatorname{lc}_T
                    \frac{x-u}{x-\bar u}.

$$

There is a complete-field formula

$$

                   E_q(u,\bar u)=-\frac{\rho_U^2}{F_+(\bar U)^2}.   \tag{7}

$$

Indeed $F_+(V)^2=\prod_{T\ne O,\,T\in G_+}(x(V)-x(T))$, as follows from the complete divisor and the initial value. For $U\in G_+$ the two colliding numerator factors at $U,-U$ have leading values $2y(U)$ and $-2y(U)$; the other $N-3$ finite factors have their order of subtraction reversed. Since $N$ is even these signs give $+\rho_U^2$. At the opposite abscissa no finite factor collides, and reversing the $N-1$ differences gives $-F_+(\bar U)^2$. The origin has leading value one for each abscissa. This proves (7) and explains both the derivative and the sign.

There is also a check including the doubling scalar. For $F_2=-y$ the cubical identity of R57.128 (7) gives, first by the leading term at $U$ and then by the ordinary value at $\bar U$,

$$

 \rho_U^4=(2F_2(U))^N\rho_{2U},\qquad
 F_+(\bar U)^4 F_2(2\bar U)
     =2^{N-1}F_2(\bar U)^N F_+(2\bar U).

$$

In particular the correction is computed at the genuine ordinary and opposite points; the identity $(1-\Phi)\bar U=2\bar U$ leaves these factors in place. Combining (3), (6) and (7) realizes the source and the Miller values through the same fixed $H$, with the indicated single even factor for the target. The source uses the signed graph divisor in (3), whereas the Miller calculation uses the complete rational Lang norm in (6). An identity between those two moving evaluations, or an independent nonzero reading on the original selected product, remains open.

The entire six-point fibre certificate, including both choices of each square root, the genus-two equation, the two elliptic ordinates, all three-division tests, and the two final Lang signs, is reproduced by [the exact field checker](../scripts/r139-six-marked-surface-values-and-extra-lang-signs.mjs). It uses the original witness and direct arithmetic in $\mathbf F_{220018333}[w]/(w^2-2)$; this finite certificate proves the stated Frobenius-class refinement only.
