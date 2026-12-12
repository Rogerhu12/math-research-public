# R2647. Simultaneous tangent, normal and remaining normal-curvature controls on actual physical interfaces

Apply R2643 to the four full circles $x=.16,.22,.28,.34$ of the R2623/R2631 original-sphere experiment. All five physical pieces enter: the three independently developed annuli and the original outer pieces. Write $U=Y_x,V=Y_q,\ n=(U\times V)/|U\times V|$, and compute the material unit conormal $a=(1,-g^0_{xq}/g^0_{qq})/\sqrt{g^0_{xx}-(g^0_{xq})^2/g^0_{qq}}$ of this same fixed initial metric. On approximate charts use $T=V/\sqrt{g^0_{qq}}$ and $b=n\cdot Y_{aa}$, where $Y_{aa}=a_x^2 Y_{xx}+2a_xa_qY_{xq}+a_q^2Y_{qq}$. Recover the actual second radial derivative of the Cartesian developing polynomial at each join from its stored RK/Hermite endpoint acceleration.

Fit the two free angular seed functions on each annulus and four infinitesimal rotations using $T,n,b$. The first normal variation is the perpendicular projection of $\delta U\times V+U\times\delta V$ divided by $|U\times V|$, and $\delta b=\delta n\cdot Y_{aa}+n\cdot\delta Y_{aa}$. Use $b$-row weights .01,.1,1, regularization floors .02,.001, and include zero controls. Apply a new proper Procrustes rotation to the actual $T,n$ on each training edge, align position by weighted translation, and compose the rigid motions. Recompute the three squared discrepancies independently on an angular shift of .371 grid-cell. Test actual physical positions interpolated between the original and this positioned chain with factors 0,1/16,1/8,1/4,1/2,1. All peaks include both outer transitions in $[.13,.37]$.

| Clock | Sum of three held energies, zero controls | Best such energy | Original whole collar (ppb) | Best positive-strength whole collar (ppb) |
|---:|---:|---:|---:|---:|
| 0.015225380246798 | 1.37166e-11 | 1.00440e-11 | 1.674978 | 1.706046 |
| 0.972 | 5.50747e-11 | 4.71800e-12 | 0.378880 | 0.422518 |
| 0.9857955337261094 | 6.45019e-11 | 1.00044e-11 | 0.528539 | 0.629362 |

Even the smallest positive tested strength raises each fine-grid physical full-collar peak, although the best sum of the three measured energies falls by more than a factor ten at $t=.972$. At that clock the curvature-square component alone falls from $5.5070\,10^{-11}$ to $4.1553\,10^{-12}$ for the unit curvature weight and smaller floor, while both tangent and normal discrepancies grow. None of these finite held measurements supplies the uniform, vanishing whole-sphere seam energy required by R2643. Correcting one family of edge data can expend more of the three-dimensional transition budget elsewhere.

Reproduce with both resolutions (144,24,18), (224,48,32), at commit `008c1ec43cd49a77585f2b82dccbc65b46554953`, public [run 48965225064](https://github.com/Rogerhu12/math-research-public/actions/runs/48965225064). SHA-256 of the complete data for cases 0,2,5:

- `c0410e1671b84979a415c9d8e64eaa13d30613f3e6e8dd80a9927fe3643e5e44`
- `e675d088edbadcbca0115fcff884ec2223f20506a357561dda6889e8d88ab778`
- `9aa527b4fd33968af640e037760c213d8819b27d2c95755ca4afb3a1308efd52`
