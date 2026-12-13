# Moving exit positions and entire frames with the same intrinsic data on both ends

**Proved.** Use either a flat end of the [actual moving belt](./R940-the-tilted-moving-belt-passes-through-positive-curvature-to-two-prescribed-flat-ends.md) with transverse direction chosen toward that end, or a flat collar with the hypotheses below. Fix finitely many pairs of material angles and times $(s_i,t_i)$, with **distinct angles**. Require $a_i b_i\ne0$ at the chosen starting station, in the frame convention below, and $a$ bounded away from zero on the collar. This is possible on the constructed belt, for example by avoiding the axes of the varying profiles at the specified times and working sufficiently close to the original ring.

There is a single smooth family of designs of the **intrinsic metric in a narrow band**, independent of time, giving an open set of independent changes in the exit positions and all three frame rotations at those pairs. The entrance side is fixed, the two end metrics are fixed exactly on neighborhoods, and each design has a whole isometric belt movie. The initial physical orientation is kept, so these are changes relative to an unchanged open portion of the surface. One can keep the geometric bounds of the thick closed extension. The attainable open sets here are local about a small nonzero control and have radius at least a constant times the cube of the transverse width. The constants may depend on the specified finite list. This is not yet a right inverse for a seam function on the whole circle through all times. Also the intrinsic metric **inside** the band is a design choice and changes between designs.

## A time-independent change of metric

Translate the start of the adjustment to $v=0$. The original flat collar has $f=F+\alpha v$, $F>0$. Put $u=v/\epsilon$ for $0\le v\le\epsilon$ and change the metric coefficient to
$$
                f_\epsilon=F+\alpha v+\epsilon^2 w(s,u).            \tag{1}
$$
Here $w$ is analytic and periodic in $s$, smooth in $u$, and identically zero near both ends in $u$. We will only need a small ball of coefficients in a fixed finite span of such functions. The metric is $dv^2+f_\epsilon^2 ds^2$ and the controlled curvature is $-w_{uu}/f_\epsilon$. In particular neither a derivative jump nor a concentrated curvature measure is used. Employ the analytic-in-angle continuation of the preceding result with the actual incoming data. It applies uniformly for small positive $\epsilon$, including on a short new flat collar past the exit. Its series estimates also hold under bounded complex variation of the finitely many control coefficients on a smaller neighborhood, so all expansions below hold after a parameter derivative by Cauchy's formula. Angular derivatives of any fixed order are covered by shrinking the complex angular neighborhood.

The entrance frame is denoted $E,W,n$, with $X_s=F E$, $X_v=W$, $n_s=F(aE+bW)$, $n_v=bE+cW$. Write
$$
       P=1/(Fa),\quad c=b^2/a,\quad
       I(s)=\int_0^1w(s,u)\,du,\qquad J(s)=\int_0^1w_u(s,u)^2\,du .
$$
All frame data and shape entries at the entrance may depend on time. The same $I,J$ are used at all times.

## The third-order exit formula

Compare the perturbed and original continuations at identical coordinates and times, writing $\Delta$ for their difference and subscript 0 for the continuing unperturbed quantities. At the exit,
$$
 \Delta X(s,\epsilon)=\epsilon^3 V(s)+O(\epsilon^4),\qquad
 V=A E+B W+C n ,
$$
where
$$
 \boxed{\displaystyle
     A=-2bP I,\qquad B=-cP I-\tfrac12 P^2 J,\qquad
                     C=-P(A_s+\alpha B).}                          \tag{2}
$$
In particular even a zero-mean control produces a strict signed displacement in the transverse direction at every station where $J>0$.

To prove it, $a,b$ differ from their entrance values by $O(\epsilon)$ throughout the width, by (1) of the preceding construction. The transverse curvature coefficient differs from the unperturbed one by $-P w_{uu}+O(\epsilon)$. Using $W_v=-c n$ at each actual value of $c$, and then $X_v=W$, gives
$$
 \Delta W=\epsilon P w_u n+O(\epsilon^2),\qquad
 \Delta X=\epsilon^2 P w n+O(\epsilon^3).
$$
The identity $X_s=f E$ now shows, **inside** the band,
$$
     \Delta E=\epsilon^2\{F^{-1}(P w)_s n+P w b W\}+O(\epsilon^3).
$$
Indeed the term along $E$ from differentiating $n$ cancels the metric change. Unit length, orthogonality, and the expansions
$W-W_0(v)=v c n+O(v^2)$, $E-E_0(v)=v b n+O(v^2)$, yield
$$
 \begin{aligned}
 W\cdot\Delta W
   &=-|\Delta W|^2/2+(W-W_0(v))\cdot\Delta W\\
   &=\epsilon^2(-P^2 w_u^2/2+u c P w_u)+O(\epsilon^3),\\
 E\cdot\Delta W
   &=-\Delta E\cdot(W_0(v)+\Delta W)+(E-E_0(v))\cdot\Delta W\\
   &=\epsilon^2 bP(u w_u-w)+O(\epsilon^3).
 \end{aligned}
$$
Integrate in $v$, using $\int_0^1 u w_u=-I$. This proves the two tangential formulas with fourth-order remainders in any fixed angular norm. At the exit the coarse estimates already give $\Delta X=O(\epsilon^3)$ and hence $\Delta E=O(\epsilon^3)$. Equal angular length gives $E_0(\epsilon)\cdot\Delta X_s=O(\epsilon^6)$. Replace the frame there by the entrance frame at cost $O(\epsilon^4)$ and use $E_s=-\alpha W-Fa n$. This determines the remaining normal component by (2), to the same accuracy.

## Rotation data come from the same two functions

At the exit use smooth frame coordinates given by the two components of $\Delta E$ on the unperturbed $W_0,n_0$ and the component of $\Delta W$ on $n_0$. The derivative on infinitesimal rotations is invertible. After division by $\epsilon^3$ these three coordinates are $(p,q,h)+O(\epsilon)$ with
$$
      p=B_s/F-\alpha A/F+bC,\qquad
      q=C_s/F-aA-bB,\qquad h=P(p_s+F b q).                            \tag{3}
$$
The first two follow by differentiating the position formula. For the last, the preliminary $\Delta W=O(\epsilon^2)$ at the exit and orthogonality give $\Delta W\cdot E_0=-\epsilon^3 p+O(\epsilon^4)$, $\Delta W\cdot W_0=O(\epsilon^4)$. Subtract the exact identities $W_s\cdot E=\alpha$ at the exit. In the term $\Delta W_s\cdot E_0$ differentiate the scalar product and use $(E_0)_s=-\alpha W_0-f_0 a_0 n_0$. This first gives $\Delta W\cdot n_0=O(\epsilon^3)$ since $f_0a_0$ is bounded away from zero. Replacing coefficients by the ones at the entrance now costs $O(\epsilon^4)$, giving the last formula.

At a specified pair the linear map from $(A,B)$ and their first two angular derivatives to $(A,B,C,p,q,h)$ is invertible. Indeed $C$ gives $A_s$, $p$ gives $B_s$, $q$ gives $C_s$ and thus $A_{ss}$, and $h$ gives $p_s$ and thus $B_{ss}$. The map from the corresponding jets of $(I,J)$ to those of $(A,B)$ is also invertible, by the triangular first two formulas in (2) and the nonzero $b$ hypothesis.

Choose smooth compactly supported functions $g_1,g_2$ of $u$ in $(0,1)$ with disjoint supports, integrals one and zero respectively, and $g_2$ nonzero. Use
$$
       w(s,u)=x(s)g_1(u)+y(s)g_2(u).
$$
Then $I=x$ and $J=\|g_1'\|_2^2 x^2+\|g_2'\|_2^2 y^2$. At $x=0,y=y_*>0$ constant and sufficiently small, the derivative on both jets is onto. Arbitrary second jets of two real trigonometric polynomials at distinct angles can be chosen independently. For each $i$ use the product of $(1-\cos(s-s_j))^2$ for $j\ne i$, multiplied in turn by $1,\sin(s-s_i),1-\cos(s-s_i)$. This gives an invertible triangular jet matrix at $s_i$ and zero jets at all the other nodes.

Restrict the two coefficients to these finite spans. Equations (2) and (3) give uniform $C^1$ convergence in the control parameters of the scaled exit map to a map with nonsingular derivative. Consequently the scaled image contains a ball of uniform positive radius about the actual output at the base control for small $\epsilon$. For example on a sufficiently small fixed coefficient ball multiply the derivative by the inverse limiting derivative at the base. It is within $1/2$ of identity, so the contraction mapping theorem solves for every target within half that coefficient radius in the transformed output. This is an exact finite interpolation conclusion for nonzero width, beyond the leading order formulas.

For the actual thick torus take the insertion strictly inside a flat part before the exterior cutoff. The bound on $K$ stays in the previous allowed range by smallness of the control coefficients. Uniform continuation and the same common first jet at the original central circle give the same gluing estimates, with strict slack, and the new strip is common to all times. Equivalently one may continue (1) of the preceding result directly from the original central circle with this extra prescribed control further out. Take the coefficient ball sufficiently small for those estimates on the fixed angular neighborhood. The positions and frames on the incoming side have been kept fixed.
