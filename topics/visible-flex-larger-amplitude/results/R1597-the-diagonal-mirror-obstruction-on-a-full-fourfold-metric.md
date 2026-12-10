# R1597. A free diagonal mirror is already inaccessible on the fourfold candidate

**Conclusion.** For the metric below, a single scalar strict inequality anywhere on the finite meridian and angle cylinder excludes *every* isometric path from the initial realization to an ambient realization of the next material mirror. No shape, plane position, or other symmetry is imposed at the receiving end. In particular the candidate $(B,c,d,L,e)=(1.25,-.51,.48,.507,.412)$ fails, even if the rest of the surface is left free beyond two small material neighborhoods. At fixed absolute curvature bound there is a positive strain gap for this task. There is no numerical claim on the size of that gap.

## The exact input

Take $L>0$, $P$ smooth and real, $Q=P'/2-P^2$, and
$$
 g''+Qg=0,\quad g(0)=1,\quad g'(0)=0,\quad h=\exp(-2\int_0^x P),\quad
 G=g'/g,\quad r=1/g,\quad z'=Lr^2,\quad z(0)=0.
$$
We only use open sets where $g>0$. In the usual cylindrical frame let
$$
 X=r e_r+z e_z,\qquad a=rh,\qquad b=h(G+P/2)/L,\qquad
 Y=(a\cos^3 q,-a\sin^3 q,b\cos 2q)
$$
where the triple is Cartesian. Start at $F_e=X+eY$ with metric $I_e$. With $\eta=-hg(G+2P)/L$ one has $a'=\eta z'$, $b'=-\eta r'$, $4bz'=-ra'-3r'a$. Thus $dX\cdot dY$ has zero symmetric part and $I_e=I_0+e^2 dY\cdot dY$ exactly. The mirror $\sigma_0:q\mapsto-q$ acts on $F_e$ by the ambient $y$ reflection. A material quarter turn sends $F_e$ to a rotated $F_{-e}$, so the fixed metric also has the adjacent mirror $\sigma:q\mapsto-q-\pi/2$. Both maps leave $x$ fixed. A path to a frame realizing $\sigma$ by an ambient reflection would allow one to append the reversed, reflected and relabelled path to achieve the quarter-turn label change.

## A test using the full second form

Write
$$
 c_2=\cos 2q,\quad s_2=\sin 2q,\quad V^2=1+(g'/L)^2,\quad
 A=z'V,\qquad T=3hV^2,\qquad W=rz'/A.
$$
Use the unit normal $N=(z'e_r-r'e_z)/A$ of $X$. Define
$$
 D=1+e^2\{\eta^2 c_2^2+[(3h/2)^2+4b^2/r^2]s_2^2\},
 \qquad H=1+e^2(a'/2A)^2s_2^2.
$$
The test for opposite elliptic signs at the two $\sigma$-paired points is precisely
$$
 Q>0,\qquad
 (eHT)^2(Q c_2^2-P^2 s_2^2)>Q D^2. \tag{1}
$$
On the axes it reduces to
$$
 Q>0,\qquad 3|e|h(1+(g'/L)^2)>1+e^2 h^2(g'+2Pg)^2/L^2. \tag{2}
$$

Here is a derivation which includes the mixed entry. Write $dY=U\times dX$; the three equations for the polarized metric give exactly this representation in any orthonormal tangent frame. The symmetry $U_i\times X_j=U_j\times X_i$ forces $U_i$ tangent (compare tangential components in that frame). Directly from
$$
 Y_x=a' c_2 e_r-\tfrac12 a's_2 e_q+b'c_2 e_z,\qquad
 Y_q=-s_2(3a e_r/2+2b e_z)
$$
one gets $D=1+e^2|U|^2$ and $H=1+e^2(U\cdot N)^2$. In fact $U\cdot e_q=\eta c_2$, and $U\cdot N$ has magnitude $|a's_2|/(2A)$. The normal $\operatorname{cof}(1+eU\times)N=N+eU\times N+e^2(U\cdot N)U$ has squared length $DH$ and positive scalar product $H$ with $N$. Pairing this normal with the second derivatives of $F_e$ gives
$$
 \sqrt{DH}\,II_e=D\,II_0+eH\,\mathcal B,\qquad
 \mathcal B_{ij}=N\cdot(U_i\times X_j).
$$
The first factor follows from $\det(1+eU\times)=D$, and the second because $U_i\times X_j$ is normal. In coordinates $(x,q)$,
$$
 II_0=W\begin{pmatrix}Q&0\\0&-1\end{pmatrix},\qquad
 \mathcal B=WT\begin{pmatrix}-Q c_2&P s_2\\P s_2&-c_2\end{pmatrix}.
$$
For example $N\cdot(Y_{xq}-r'Y_q/r)=3Paz'V^2 s_2/A$; the $xx$ entry follows from $\eta'=-3hgQ/L$ and the $qq$ entry from $N\cdot(Y_{qq}-U\times X_{qq})$.

On pulling the numerical matrix at $\sigma q$ back by the material reflection, $\mathcal B$ changes sign and the other coefficients are unchanged. The two determinants after multiplication by $\sqrt{DH}/W$ are both
$$
 -QD^2+(eHT)^2(Qc_2^2-P^2s_2^2).
$$
If $Q=0$ this is nonpositive. For positive determinant, the two definite matrices have opposite signs exactly when their sum $2D\operatorname{diag}(Q,-1)$ is indefinite: if the sum is negative definite and the determinants are equal, opposite signs are impossible by strict determinant monotonicity on positive definite matrices. This proves (1).

## The obstruction and the actual input

If (1) holds, the two material normal signs cannot change in an exact strong spatial $C^2$ path, by the Gauss equation as in [R1428](R1428-positive-curvature-signatures-separate-the-polarized-endpoints.md). At a realization of $\sigma$ by an ambient reflection the signs would have to agree: the material and ambient orientation reversals cancel in the normal transformation. In particular the point of first imposed symmetry need not be prescribed. Nor can a closed embedded exact path achieve the full quarter-turn re-registration of $F_e$, even with an arbitrary final rigid motion: the two signs computed using the **exterior** normal are then interchanged. Here the axis mirror $\sigma_0$ preserves exterior signs, and the exterior orientation varies continuously on a path of closed embeddings (the signed enclosed volume stays nonzero).

The half-path conclusion also holds with some positive metric error floor at any fixed finite absolute principal curvature bound. More precisely there cannot be a sequence of continuous movies starting at $F_e$ on the two patches with uniform relative metric error tending to zero, terminal ambient mirror defect tending uniformly to zero, and that curvature bound. One may require all maps on a connected compact smooth cylinder neighborhood containing the patches with smooth positive target metric. Indeed, translate the movies to fix a point and apply the compact connected limit and convex-graph argument of [R1473](R1473-a-qualitative-fixed-curvature-strain-gap-from-elliptic-signs.md), §§1–3. Only interior estimates on the patches are needed: use fixed larger disks, since for two sufficiently close interior points any path exiting a larger disk costs more than a short internal competitor by metric comparison. Thus the chord and second difference argument there applies without a boundary term. The limit set has locally constant definite signs on the patches, so their product is negative everywhere in the connected set. But take a convergent subsequence of the terminal maps and their reflections: the orthogonal parts are compact and translations bounded by the relation at one paired point. In the limit the terminal relation is exact; the two oriented convex graph signs agree. This contradiction also allows initial convergence up to rigid registration. It does not specify a finite tolerance.

In particular if $P(0)=0$ and $Q>0$ arbitrarily close to zero, (2) holds for every $|e|>1/3$ by continuity. For the stated candidate put $t=\tanh x$,
$$
 P=B t^3(1+c(1-t^2)+d(1-t^2)^2).
$$
Here $P=1.25(.97)x^3+O(x^5)$ so $Q>0$ for sufficiently small positive $x$. In the same normalization, moving to $|e|\le1/3$ forces the four axial waist labels' semiaxis gap $2|e|$ to be at most $2/3$. A design relying on that gap alone must therefore keep the **whole initial** diameter at most $10/3$. Neither this diameter restriction nor (1) rules out all changed fourfold metrics.
