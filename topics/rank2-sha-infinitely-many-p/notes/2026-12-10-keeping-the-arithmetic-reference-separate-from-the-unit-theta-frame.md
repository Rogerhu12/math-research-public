# Keep the arithmetic toric reference separate from the unit theta frame

This corrects the full-spectrum assertion in the first version of [the rational-scalar convolution](2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). The original first-moment conclusions are unchanged.

On the common degree-$90$ line let $C$ be the fixed original target section and let
$$
 B=(x\sigma^2)^{45},\qquad
 R_0=a_{5625}/a_{5625}(0).
$$
Both references have value one at the origin. They have different divisors and must not be identified as toric test vectors. The primitive Yang ratio for the arithmetic reference curve uses $R_0$.

Write $D_A$ for the coordinate of the tame sum of a section $A$ in one common invariant frame and $r=p+1$. Since $D_B(0)=D_{R_0}(0)=r$ is a unit, the two original quotients and their change of reference satisfy
$$
 F=D_C/D_B,\qquad F_0=D_C/D_{R_0},\qquad
 U=D_{R_0}/D_B\in\Lambda^\times,\qquad
 U(0)=1,\quad F=UF_0.
$$
In particular $F(0)=F_0(0)=0$ and $F'(0)=F_0'(0)$, although the two full power series need not agree.

For the complete graph pairings, evaluation on each permitted character, the inverse character, and the augmentation gives
$$
 b_h^{C,C}=F_0F_0^\iota b_h^{R_0,R_0}
          =FF^\iota b_h^{B,B},\qquad
 b_h^{R_0,R_0}=UU^\iota b_h^{B,B}.
$$
These are identities in the actual finite group rings; the absent characters vanish on every side. The complex period comparison with the arithmetic reference gives
$$
 \Theta_T=\kappa_p\Theta_R F_0F_0^\iota
         =\kappa_p\Theta_R\frac{FF^\iota}{UU^\iota}.
$$
The corrected full comparison proves that $\kappa_p$ belongs to a fixed pair of nonzero rational numbers $\{\kappa,-\kappa\}$, using the rational descent of the normalized arithmetic reference. Thus the two correct full convolution identities are
$$
 P_{T,h}*b_h^{R_0,R_0}
       =\kappa_p P_{R,h}*b_h^{C,C},
$$
$$
 (UU^\iota)_h*P_{T,h}*b_h^{B,B}
       =\kappa_p P_{R,h}*b_h^{C,C}.
$$
The factor $UU^\iota$ cannot be suppressed from the second identity.

Nevertheless, its augmentation is one. With $S=X+X^{-1}-2$,
$$
 F_0(Y)F_0(\iota Y)=-F'(0)^2S+O(S^2).
$$
The original symmetric first moment
$$
 B_{p,h}=p^{1-h}\sum_jj\,b_h^{C,B}(j)
       \equiv-rF'(0)\pmod{p^h}
$$
therefore still gives
$$
 (-1)^{h-1}p^{1-h}\sum_{k>0}k^2h_h(k)
       \equiv\frac{\kappa_p f_R(1)}{6(p+1)}B_{p,h}^2\pmod{p^h}.
$$
No replacement of $B$ is required in this first moment. The original usual-primary order comparison, the three complete sphere checks at $17,29,41$, and the fixed weight-two construction for the actual $C,B$ rows use either orders, units, or these first derivatives, and do not use the erroneous identification of the two full reference spectra.

The source and its reproduced proof in R1568 must be read with the arithmetic reference and the displayed unit retained. This correction supplies no infinite-prime nonvanishing result.
