# The even Cartesian position and two square roots determine an exchange motion

## Fixed inputs and unknowns

**Exact reduction.** Use the material two-sphere with its three coordinate reflections and horizontal interchange $j:(x,y,z)\mapsto(y,x,z)$. The corresponding world maps are the same orthogonal matrices, denoted by $R$ for a reflection and $J$ for the interchange. Assume one positive metric $g$ invariant under all four maps. A realization $F$ respects the three individual reflections, but need not respect the interchange. Write
$$
        \widehat F=J F\circ j,\qquad
        U=(F+\widehat F)/2,\qquad V=(F-\widehat F)/2 .
$$
Assume **the even position $U$ is an immersion**. It suffices that the two differentials have no nonzero input on which they are exact negatives. In a family this is automatic sufficiently near a symmetric immersed position. It must be checked if the family continues to a large exchange. A convenient quantitative test, also valid for approximate positions, is
$$
 H=\tfrac12(dF^\top dF+d\widehat F^\top d\widehat F),\qquad
 dU^\top dU=H-\tfrac14(dF-d\widehat F)^\top(dF-d\widehat F).
$$
Thus any strict uniform upper bound below two for the operator norm of $dF-d\widehat F$ from $H$ supplies a positive lower bound on the even metric relative to $H$.

To build the two realizations with the common metric $g$, take as continuous unknown **only the even immersion $U$**, satisfying $U\circ j=JU$ and the three individual reflections. Make these tests:

1. Set $W=dU^\top dU$ and $B=g-W$. Require $B\ge0$. Write $\mu\le\nu$ for the two eigenvalues of $B$ relative to $W$.
2. Choose a one-form $\beta$ and scalar $a$ with
$$
          \beta\otimes\beta=\nu W-B,\qquad a^2=\mu .
$$
There are at most four choices at any point, counting both signs. A zero factor has only one choice. With any fixed continuous unit normal $N$ of $U$, put
$$
            \omega=dU(W^{-1}\beta)+aN .
$$
Require a globally $C^1$ branch satisfying
$$
            \omega\circ j=J\omega,\qquad
            \omega(Rp)=-R\omega(p)
$$
for each coordinate reflection.
3. Check the three scalar components of
$$
            d(\omega\times dU)=0.                                  \tag{1}
$$

For $U$ of class $C^2$ these tests are necessary and sufficient for realizing the prescribed $g$ as an exchanged pair with this even position. Require spatial $C^2$ continuity of $U$ and spatial $C^1$ continuity of the chosen $\omega$ in a time parameter for the family version. In particular, for one common $g$ take a whole path of successful even positions ending at a position with $W=g$. The odd term then vanishes at this last time. Reversed interchange supplies the other half of a spatially $C^2$ continuous full motion. Embeddedness, thickness and amplitude are geometric conditions to check on the recovered positions. No sign choice based on principal square roots alone guarantees regularity through zeros.

## Proof and reconstruction

The equality of the two metrics is exactly
$$
 dU^\top dV+dV^\top dU=0 .
$$
In particular $V$ is an infinitesimal bending field of $U$ even if its size is large. At any point take a $W$-orthonormal pair mapped by $dU$ to $e_1,e_2$ with normal $N=e_1\times e_2$. The two columns of $dV$ have the form
$$
          c e_2+b_1N,\qquad -c e_1+b_2 N .
$$
Consequently there is a unique vector $\omega=b_2e_1-b_1e_2+cN$ with
$$
                 dV=\omega\times dU .                              \tag{2}
$$
The formula is local in the derivatives and unique independently of frame. This proves the asserted regularity. Under $j$, the sign change of $V$ and the negative determinant of $J$ cancel in the cross product. Under a single coordinate reflection only the determinant contributes a sign. This gives exactly the transformation rules in step 2.

The common first form is $W+dV^\top dV$. Equation (2) gives
$$
   dV^\top dV=|\omega|^2W-\beta\otimes\beta,\qquad
   \beta=\omega\cdot dU .
$$
Its eigenvalues relative to $W$ are $(\omega\cdot N)^2$ and $|\omega|^2$ including the repeated-eigenvalue case. This proves necessity of both square roots. Conversely the first square root always exists pointwise because $\nu W-B$ is nonnegative of rank at most one. Its squared norm is $\nu-\mu$, so with either scalar root the reconstructed vector has squared norm $\nu$. Step 3 on the simply connected sphere gives a single-valued primitive $V$ in (2). Choose its mean with respect to the fixed round material measure to be zero. Its transformation rules follow by differentiating and using the mean for the constant parts. In particular $V\circ j=-JV$ and $V(Rp)=RV(p)$. Then $F=U+V$ and $\widehat F=U-V$ are exchanged and have metric $g$ exactly. For time dependence the normalized primitive varies continuously in $C^2$, as follows by integrating along uniformly bounded paths from a fixed base point and using (2) for both spatial derivatives. At $W=g$ the only allowed roots vanish, and $V$ vanishes by normalization.

Equation (1) does not involve second derivatives of an unknown odd position. In the same frame write $d\omega_i=d\omega((dU)^{-1}e_i)$. Then it says
$$
   d\omega_1\times e_2-d\omega_2\times e_1=0 .
$$
Equivalently both derivatives are tangent to $U$ and the tangent endomorphism $(dU)^{-1}d\omega$ has trace zero. On a smooth patch with invertible shape operator $S$ defined by $dN=-dU\,S$, the first condition is $\beta^\sharp=-S^{-1}\nabla_W a$. There the remaining equation is
$$
         \operatorname{div}_W(S^{-1}\nabla_W a)
                    +(\operatorname{tr} S)a=0 .
$$
Use the first-order form (1) through parabolic points.

## Boundary data and the macroscopic condition

The reflection rule forces $\omega$ to be parallel to the world mirror normal on every mirror circle. Equivariance of $U$ maps the transverse material line to that normal line. Thus $dV$ vanishes on the transverse line there. In particular $B$ has zero transverse row, and $W$ and $g$ agree on it. At each of the six crossings the two normal lines have trivial intersection, giving $\omega=0$, $dV=0$ and $W=g$ on the entire tangent plane. These restrictions hold without choosing a gauge for the two roots away from the edges.

Let $p_x,p_y$ be the two positive horizontal axis labels. The transformation rules give $V(p_x)=(c,0,0)$ and $V(p_y)=(0,-c,0)$. For any material path from $p_x$ to $p_y$,
$$
       2|c|=\left|(1,1,0)\cdot
                     \int_{p_x}^{p_y}\omega\times dU\right|.
$$
If the positive axial labels lie on the corresponding positive rays for $F$ and its exchange, this is the change of the marked half-chord and gives a lower bound on the registered material displacement. For a full motion by reversed interchange, the two endpoint images are congruent. If the displayed value strictly exceeds $.3D_0$, the continuously attained values on a short interval before the endpoint can be used for both displacement tests. Indeed the center of inversion of a bounded centrally symmetric set is unique. At a coordinate axis point squared distance to the center has zero tangential derivative. Choose an attained half-chord whose square is a regular value of initial squared radius by Sard's theorem on the $C^2$ sphere. Congruence is impossible then, since congruence must preserve centers and critical values. Compactness of rotations and boundedness of any relevant translations give strictly positive registered image distance.

## Affine equations for alternating physical solves

These identities are useful even before solving (1). Define
$$
   D=\tfrac12(dF^\top dF-d\widehat F^\top d\widehat F).
$$
At a given material point $H$ is an optimal common tensor for comparing these two positions, with full relative error $\|H^{-1/2}DH^{-1/2}\|$. Indeed a comparison within $e$ on a direction with two squared lengths $a,b>0$ requires $e\ge |a-b|/(a+b)$, and the arithmetic mean gives equality on every direction.

For an added field $P$ of parity $\widehat P=\sigma P$, $\sigma=\pm1$, set $A=dF$, $C=d\widehat F$, $L=dP$. Under the actual simultaneous changes $F\mapsto F+P$, $\widehat F\mapsto\widehat F+\sigma P$, one has exactly
$$
 \begin{aligned}
   D'&=D+\operatorname{sym}((A-\sigma C)^\top L),\\
   H'&=H+\operatorname{sym}((A+\sigma C)^\top L)+L^\top L .
 \end{aligned}
$$
Here $\operatorname{sym}M=(M+M^\top)/2$. Thus the equation $D'=0$ is linear in the new coefficients for either update separately, with no omitted quadratic term. For a fixed tolerance $e$, replace the final $L^\top L$ by $L_0^\top L+L^\top L_0-L_0^\top L_0$ using a fixed trial differential $L_0$. The resulting positive lower support $H_-$, together with $-eH_-\le D'\le eH_-$, is a convex sufficient test for the true paired price. It becomes exact at $L=L_0$. Retaining only paired agreement does **not** fix $H'$ over the clock. The square-root and closure conditions above retain one prescribed $g$ over the full clock.

[The first alternating computation on the physical macroscopic pair](../notes/R940-even-and-odd-physical-corrections-at-the-two-swapped-macroscopic-positions.md) evaluates the updated mean at every trial.
