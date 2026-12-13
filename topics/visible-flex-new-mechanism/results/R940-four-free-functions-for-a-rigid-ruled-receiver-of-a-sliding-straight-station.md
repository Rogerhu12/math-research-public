# Four free functions for a rigid ruled receiver of a sliding straight station

**Proved.** The [plate-to-helicoid joint](R940-a-sliding-straight-line-drives-a-rigid-helicoid-from-a-fixed-flat-plate-through-an-exact-saddle-strip.md) admits a local extension with four independently prescribed real analytic functions of the material station $x$. The new metric can depend on $x$. The output can be a rigid piece of a nonhelicoidal ruled surface, and the rotation of its frame relative to the initial plate can be controlled in addition to the shape of that piece.

Specifically take a small positive constant $\delta$ and
$$
       u_*(s)=\delta s^2 e^{-2s}/R_*(s),\qquad
       R_*''=u_*^4 R_*,\qquad R_*(0)=1,\quad R_*'(0)=0,\qquad 0\le s\le1 .
$$
Use the four positive constants
$$
      R_*(1),\quad R_*'(1),\quad R_*(1)^2 u_*(1)^2,\quad
                          \int_0^1 u_*^2\,ds
$$
as central values. Prescribe four real analytic functions $r(x),p(x),b_1(x),\chi(x)$ near zero with the four values at zero sufficiently close to these constants. On a sufficiently short interval we obtain one exact metric
$$
                           ds^2+R(s,x)^2 dx^2
$$
on a strip containing $0\le s\le1$, and $C^2$ embeddings $X_\alpha$ depending continuously in $C^2$ on a sliding parameter $\alpha$ close to zero, with these properties.

* The part $s\le0$ is the pointwise fixed plane $s e_1+x e_2$. At every pose the station $x=\alpha$ is straight throughout, $X_\alpha(s,\alpha)=s e_1+\alpha e_2$.
* At $s=1$, $R=r,\ R_s=p$. The full part $s\ge1$ moves rigidly and is ruled by its straight meridians. Write $T=X_s,\ E=X_x/R,\ N=T\times E$. On the receiving edge its frame satisfies
$$
        T_x=p E-(b_1/r)N,\qquad E_x=-p T,\qquad N_x=(b_1/r)T .               \tag{1}
$$
  Together with $X_x=r E$ these equations prescribe the entire receiving edge and its frame, up to one direct Euclidean motion. In particular the ratio and the individual coefficients in (1) may vary.
* At the moving station on that edge,
$$
        T=e_1,\qquad E=e_2\cos\chi(\alpha)-e_3\sin\chi(\alpha).
                                                                            \tag{2}
$$
  Thus once the three edge functions have been chosen, the fourth function still controls the rigid motion. Its spatial angular velocity and the instantaneous velocity of the material point currently at $e_1+\alpha e_2$ are respectively
$$
       -\chi'(\alpha)e_1-\frac{b_1(\alpha)}{r(\alpha)}E-p(\alpha)N,
                       \qquad e_2-r(\alpha)E .                              \tag{3}
$$
* The curvature is strictly negative on $s>0$. The images at $\alpha=0$ and at sufficiently small nonzero $\alpha$ are noncongruent. For inputs sufficiently close also in the first derivative at zero, a choice of window gives reach at least a tenth of the diameter at every pose.

The functions are local inputs. The width and parameter interval are allowed to depend on them. In particular (3) prescribes four functions in a contact geometry, without asserting six arbitrary velocity functions. The two free sides and the size of any usable rotation remain to be dealt with in a closed construction.

## 1. Two compatibility equations on the metric

Choose a positive function $u=s^2 U$ for $0<s\le1$, with $U$ positive and real analytic through the whole interval and in $x$. Define
$$
     R_{ss}=u^4 R,\qquad R(0,x)=1,\quad R_s(0,x)=0,\qquad
             b=R^2u^2,\quad D=R^2\partial_s,\quad a=\frac{Db}{2b}.
$$
Thus $K=-u^4$. Put
$$
    L=R_x/R,\qquad v=u_x/u,\qquad Z=-R_s/R,\qquad
    C_0=-\frac1{Ru}\int_0^s\frac{u_x}{R}\,d\sigma .
$$
In this integral all functions inside are evaluated at $(\sigma,x)$. We have $D C_0=-a C_0-v$. Near zero $C_0=O(s)$, $a=2/s+O(1)$ and
$$
                  W=Z+\partial_x C_0+(L-v)C_0-a C_0^2=O(s).
$$
The compatibility equations we impose are
$$
      I_0(x)=\int_0^1 u_x/R\,ds=0,\qquad
      I_1(x)=\int_0^1 a W/R^2\,ds=0 .                                      \tag{4}
$$
They are regular analytic expressions in the coefficients used below despite the displayed denominators. The first gives $C_0(1,x)=0$. We also impose the five conditions
$$
   R(1)=r,\quad R_s(1)=p,\quad u(1)=\sqrt{b_1}/r,\quad
   u_s(1)=-p\,u(1)/r,\qquad \int_0^1u^2\,ds=\chi.                            \tag{5}
$$
These give $a(1,x)=0$ and include the edge and rotation data. The reference function $u_*$ satisfies (5) for the central constants. It need not itself satisfy the second equation of (4).

## 2. Solving the metric conditions with seven coefficients

Use
$$
                 u=u_*+s^2\sum_{i=1}^7 c_i(x)P_i(s)
$$
with polynomials $P_i$ independent of $x$. We show how to choose them. At the reference profile the five linearized functionals of (5), together with the coefficients of the highest $x$ derivatives in (4), are linearly independent on variations $\dot u=s^2 P(s)$.

For this calculation regard the fourth target in (5) as the given function $-p\sqrt{b_1}/r^2$. The two endpoint functionals on $u$ are independent value and derivative. The variations of $R(1),R_s(1)$ are integrals against weights $4u^3 R y_i$ with $y_i$ independent solutions of $y_i''=u^4 y_i$. This follows from variation of the scalar equation with zero initial variation, or its Wronskian with terminal data $(0,-1)$ and $(1,0)$. The integral for $\chi$ gives weight $2u$. In $I_0$ the highest derivative is $u_x$ and its weight is $1/R$. In $I_1$ the highest derivative $u_{xx}$ enters only through $\partial_x C_0$. Its weight is
$$
                     -\frac1{R(s)}\int_s^1\frac{a(w)}{R(w)^3 u(w)}\,dw .
$$
After multiplication by $s^2$ this last weight has a finite nonzero limit at zero. The weights of $I_0$ and $\chi$ have leading powers two and four. The remaining two have common factor $4s^2 u^3 R$ of order eight and independent factors $y_i$. Thus the five integral weights are independent. Nor can their linear combination produce a nontrivial endpoint value or derivative. For example polynomials are dense in $C^1$ by approximating the derivative and integrating, and one can first test on functions supported in the interior. This proves independence and permits seven fixed polynomials with invertible matrix.

Solve (5) for five coefficients by analytic inversion, relabeling if necessary, keeping the last two coefficients as unknowns. In the two remaining equations
$$
                         \partial_x I_0=0,\qquad I_1=0
$$
the matrix on the last two second derivatives is the Schur complement of the five solved rows, hence invertible near the reference values. Indeed the coefficients of the highest derivatives in the remaining rows are exactly those just computed, unaffected by terms of lower derivative order. This gives an analytic ordinary differential system solved for the two second derivatives. Choose the two remaining values zero at $x=0$ and their first derivatives to give $I_0(0)=0$, possible by the independence of that row modulo the five solved rows. If the target first derivatives are small these initial derivatives can be chosen small. Local existence gives all equations (4),(5) after reducing the angular interval. This construction handles arbitrary higher derivatives of the four analytic input functions, without a uniform interval claim.

## 3. The sliding fields with an angularly variable metric

Write $k,m,n$ for the meridian, mixed and transverse components of $dN$ in the frame $T,E$. As in the single joint, use
$$
         P=Rn,\qquad M=R^2m,\qquad Q=R^3 k .
$$
Here the two Codazzi equations in the unit frame give $(Rn)_s=m_x+R_s k$ and $(R^2 m)_s=R k_x$. Consequently Gauss and Codazzi become
$$
       PQ=M^2-b^2,\qquad
       DP=M_x-2LM-ZQ,\qquad DM=Q_x-3LQ .                                   \tag{6}
$$
Keep the representation
$$
      P=-2bC/(1+AC),\qquad M=b(1-AC)/(1+AC),\qquad Q=2bA/(1+AC).
$$
Since $b_x/b=2L+2v$, substitution in (6) gives the following sufficient system.
$$
 \begin{split}
 A_x+C DA&=a(1+AC)-ZA^2+(L-v)A-v A^2 C,\\
 DC-A C_x&=-a C(1+AC)+ZA+L AC-v(1+AC).
 \end{split}                                                               \tag{7}
$$
For instance, before the $L,v$ corrections the two left-minus-right differences are
$F=A_x+CDA-a(1+AC)+ZA^2$ and $G=DC-A C_x+a C(1+AC)-ZA$. The two required linear combinations are $F+AG=(L-2v)A(1+AC)$ and $CF-G=v(1-A^2 C^2)$. Solving gives (7).

Set $C=C_0+Y$. The second equation becomes
$$
                DY=A Y_x-aY+A(W+VY-aY^2),\qquad
                           V=L-v-2a C_0.                                  \tag{8}
$$
Now $W=O(s)$ and $V=O(1)$ at the initial end. Use the variable $z=x-\alpha$ and seek
$$
                 A=\sum_{j\ge1} A_j(s,x)z^j,\qquad
                 Y=\sum_{j\ge1} Y_j(s,x)z^j .
$$
The total angular derivative in (7),(8) is $\partial_x+\partial_z$ on these series. The coefficients themselves have no dependence on $\alpha$. From (7) compute
$$
 (j+1)A_{j+1}
  =[z^j]\left(a+aAC-ZA^2+(L-v)A-v A^2C-C DA-\partial_x A\right),             \tag{9}
$$
where $\partial_x$ on the right differentiates coefficients only. In particular $A_1=a$. From (8) compute
$$
 \begin{split}
     D Y_j-(j-1)aY_j&=S_j,\qquad Y_j(1,x)=0,\\
 S_j&=W A_j
  +\sum_{i+k=j}A_i(\partial_x Y_k+VY_k)
  +\sum_{\substack{i+k=j+1\\i\ge2}}k A_iY_k
  -a\sum_{i+k+l=j} A_iY_kY_l ,
 \end{split}                                                               \tag{10}
$$
with all indices positive. These formulas are sequential. In particular $D Y_1=aW$, and $Y_1(0,x)=0$ by (4). Thus $Y_1=O(s)$. For higher indices write $B=Ru$, so $DB=aB$, and integrate
$$
                Y_j(s,x)=-B(s,x)^{j-1}
                  \int_s^1\frac{S_j(\sigma,x)}
                  {R(\sigma,x)^2 B(\sigma,x)^{j-1}}\,d\sigma .             \tag{11}
$$
Every $A_j(1,x)=0$ by induction in (9), since $a,C_0$ vanish there, all $Y_j$ have zero terminal data and the $x$ derivative of an identically zero terminal trace vanishes.

## 4. Uniform convergence to the straight lip

We give the estimates for this variable-coefficient problem, where both $x$ and $s$ derivatives of earlier coefficients occur. Use $w=-\log s$ and extend analytically to
$$
       \Re w>-\zeta,\quad |\Im w|<\zeta,\quad |x|<\zeta
$$
for some $0<\zeta<1/2$. We may do this because the coefficient functions after extraction of their indicated powers are analytic on a neighborhood of $[0,1]\times\{0\}$. Shrink $\zeta$ so that $R$ and $B/s^2$ stay bounded away from zero and have bounded derivatives in $w,x$. Set
$$
        \rho=\min(\zeta,\zeta+\Re w,\zeta-|\Im w|,\zeta-|x|),\qquad
        H=\frac{\exp(4\min(|w|,3))}{\rho\,|B/s^2|}.
$$
This positive weight is bounded below, and is bounded above for real $w\ge0$ and $|x|\le\zeta/2$. We claim
$$
            |A_j|\le U_j |s|^{-1} H^{j-1},\qquad
            |Y_j|\le V_j |s| H^{j-1}                                     \tag{12}
$$
with at most exponential growth of the positive constants $U_j,V_j$. The first index has already been verified. For coefficient differentiation in $x$ or $w$, increasing the power of $H$ by one and multiplying the bound by $Kj$ suffices, for a fixed $K$. This follows by Cauchy's estimate on a circle of radius $\rho/(2j)$ in the differentiated variable. The inverse distance factor raised to $j-1$ changes by at most a constant multiplier, as do the other factors by the Lipschitz bound on their logarithms. Differentiation in $s$ costs the additional $1/|s|$.

Use (9) with $C_0=O(s)$, $a=O(1/s)$, $Z=O(s)$, $L,v=O(1)$. Each term has size at most a constant times $|s|^{-1}$ times its indicated weights and scalar factors. In particular $C_0 DA_j$ costs one extra power of $H$, with the derivative factor paid by $j+1$. Thus a sufficient recursion for $j\ge1$ is
$$
      U_{j+1}=K_1\left(U_j+
          \sum_{i+k=j}(U_i V_k+U_i U_k)
                            +\sum_{i+k+l=j}U_i U_k V_l\right).             \tag{13}
$$
In (10) the powers $|s|^{-1}$ are all cancelled. The differentiated term has weight $H^{i-1+k}=H^{j-1}$ and the term with $i+k=j+1$ has that same weight. This bounds $|S_j|$ by $KjH^{j-1}$ times
$$
           U_j+\sum_{i+k=j}U_i V_k+
            \sum_{\substack{i+k=j+1\\i\ge2}}U_i V_k+
                                      \sum_{i+k+l=j}U_i V_k V_l .           \tag{14}
$$

For $j\ge2$ use the straight integration segment from $0$ to $w$ in (11), holding $x$ fixed. With $z_0$ on this segment and $\sigma=e^{-z_0}$,
$$
     \left|\frac{B(s,x)}{B(\sigma,x)}\right|
           \frac{H(z_0,x)}{H(w,x)}
                       \le \exp(-3|w-z_0|/2).
$$
The factors $B/s^2$ cancel, and $\rho$ is larger toward the origin. For $|w|\le3$ the weight contributes $\exp(-4|w-z_0|)$ against a possible loss $\exp(2|w-z_0|)$. On longer segments $\Re(w-z_0)\ge3|w-z_0|/4$ by the strip geometry. After raising to the power $j-1$ we need one further factor $|\sigma/s|\le\exp(|w-z_0|)$ for the integration element and the desired $|s|$ in (12). The remaining exponential integrates to at most $K/j$, since $3(j-1)/2-1\ge j/4$. Thus for $V_j$ take (14) times a fixed $K_2$.

The generating functions $U^\circ(y)=\sum_{j\ge1} U_j y^{j-1}$ and $V^\circ(y)=\sum_{j\ge1} V_j y^{j-1}$ converge near zero. Suppressing circles in this display, their scalar equations are
$$
 \begin{split}
 U&=U_1+K_1(yU+y^2 UV+y^2U^2+y^3U^2V),\\
 V&=V_1+K_2(U-U_1+yUV+(U-U_1)V+y^2 UV^2).
 \end{split}
$$
The implicit derivative on the unknowns at zero is triangular with diagonal one. This proves (12) and convergence for a uniform small real $|x-\alpha|$. The differentiated equations hold inside. In particular
$$
       A=O(|x-\alpha|/s),\qquad C=O(s),\qquad
                      1+AC\ge1/2
$$
on a sufficiently narrow rectangle. The three entries $k,m,n$ are respectively $O(s^3),O(s^4),O(s^5)$, uniformly up to the planar edge.

## 5. The actual receiver and the motion

Continue to the left by $R=1$ and the zero shape operator. To the right of $s=1$ continue $b=b_1(x)$ constant along each meridian and use $R_{ss}=b_1^2/R^3$ with the existing data. Use $Q=0,\ M=b_1$ and
$$
           P_s=(b_1/R^2)_x,\qquad P(1,x)=0 .
$$
These are the exact equations (6), and match the terminal traces just proved. Thus this is one fixed set of intrinsic and extrinsic data on the receiver for **every** $\alpha$. All shape entries are continuous across the two joins. Equations (6) hold in the weak sense, using the continuous traces of the fluxes. The same radial frame integration as in Section 4 of the single joint now yields actual $C^2$ immersions, starting with the standard frame and $X(0,x)=x e_2$. The frame equations are unchanged in form for $R$ depending on $x$, since the unit frame uses $E=X_x/R$. Continuity in the parameter follows from (12) and the integrated equations. On the receiver a single frame and position determine the entire image by integration, so it moves rigidly. Also $T_s=0$ there, giving straight rulings.

Along the station $x=\alpha$ we have $A=0$, so $k=0$ and $m=b/R^2=u^2$ on the transition. This keeps $T=e_1$ and the whole line straight while rotating the other two frame vectors through the signed angle specified in (2). The receiver edge has $P=0,\ M=b_1$, giving (1). In particular its angular frame velocity along $x$ is $(b_1/r)E+pN$. As $\alpha$ advances, the frame at the contact point in (2) rotates with velocity $-\chi'e_1$. Subtracting its velocity from traversing the material edge gives the first expression in (3) for the motion of the rigid body. Likewise the observed station position has derivative $e_2$ and material edge derivative $r E$, giving the second expression. All these rigid velocities are defined since the edge frame and contact data are smooth.

The statement allows receivers that are not patches of the straight helicoid of the single joint. For example take $r,b_1$ constant and $p$ strictly positive with positive derivative. The edge then has varying space curvature $p/r$. On the rigid side $P_{ss}(1,x)=-2b_1 p'(x)/r^3\ne0$. Thus the mean curvature, which there is $P/(2R)$ in the chosen convention, does not vanish identically. The straight helicoid in the single-joint formula has both diagonal entries zero everywhere.

To see embedding for general local inputs, the center line at $\alpha=0$ has $X_s=e_1$ throughout. Along it the transverse tangent has a positive component in $e_2$ for sufficiently small $\delta$ and central data close as stated. Indeed the rotation up to the terminal edge is bounded by $\chi(0)$ and it changes by arbitrarily little on a short terminal continuation. The same positivity holds on a thin rectangle for small parameters, with the meridian derivative uniformly close to $e_1$. In particular the projected map to the $(e_1,e_2)$ plane can be made uniformly close in derivative to the identity there, since $R(s,0)$ stays close to one through the choice of the initial metric coefficients. This gives injectivity by integration along segments.

When the four input derivatives at zero are sufficiently small, the metric coefficient derivatives in $x$ at zero and $C_0(s,0)$ are uniformly small by Section 2. Along the center station at $\alpha=0$, $k=0$, $m$ is uniformly small and $n=-2b C_0/R$ is small. The position equations and frame equations give second derivatives uniformly small on this line including both extensions, choosing a sufficiently short receiver. Choose the initial plane through $s=-1$, a receiver length below $.25$, and then a narrow rectangle and parameter interval so that $\|DX-(e_1,e_2)\|<1/2$ and $\|D^2 X\|<1/4$ everywhere with diameter less than four. The segment and nearest-point inequalities of Section 5 of the single joint give reach at least one, even at edges.

Finally the midpoint of the top edge of the planar plate on a symmetric $x$ window is identified by the image, since that edge separates zero from strict negative curvature. Follow the intrinsic meridian from the midpoint for length one and compare its end tangent with its initial tangent. At $\alpha=0$ these agree. At the same material end station $x=0$ the derivative of the end tangent with respect to $\alpha$ at zero is the angular velocity in (3) crossed with $e_1$, nonzero because $b_1>0$. The initial tangent remains fixed, so the two images cannot be congruent for small nonzero $\alpha$.
