# One actual radial-control correction of the compact finite carrier, and the exact physical residual scale

Status: the residual identity below is proved; the finite computations are numerical evidence, with their failed gates retained.

This continues the [two frozen-metric refinements](R940-two-actual-frozen-metric-refinements-of-the-selected-compact-polar-material.md). It restores their last actual K12,N224 state, rather than recomputing the previous continuation. The new construction changes its metric; it is not an isometric time path.

Run 48410176470/J148683287550, trigger 6f73b0a393a4072cadac05df648698a0c276af54, used source f03c5b5aac1dc80a111c5e5473301d8a41430824, configuration abd785ef4729e50b792bd6164788859a08cf9b30 and equation source e2ab8cfc8aea039175fd10612238a08c474413df. The six-control complex-step derivative agreed with a centered physical equation difference to relative 4.82e-11. Every actual trial was corrected by the full retained nonlinear equation and checked on an independent physical grid.

Put chi=s(1-s), x=2s-1. The additional log-m controls multiply chi*x, chi*(x*x-1/3), chi*sin(2*pi*s), chi*sin(4*pi*s), chi*sin(6*pi*s), and 1. The original transverse control still multiplies chi. One real .1-length control step was accepted at the unchanged pole amplitude .06000006269116145:
$
 c=(.0023760995856862356,-.005568420437913419,
 .0028192897351111733,-.026090836148792713,
 .019239073307437755,-.09436378954505227),
$
with beta=.04986471903310596. These values define a genuinely changed radial metric.

The independent height-Hessian principal-curvature sample decreased from 3.18126729 to 3.07505229. The diameter steering proxy decreased from 2.13066599 to 2.03748021, while the conditional vertical paired-chord quantity decreased slightly, from .03083275 to .03066888. Consequently the proxy-normalized witness improved, but this is not a proved diameter, reach or macroscopic displacement. Independent physical Gauss defect increased from 1.81306e-5 to 5.30533e-5 and remains unresolved.

The second shape step had five actual unsuccessful trials. The next amplitude .065 did not close under the original residual merit function: accepted fractions fell to 2^-17 and then all tested fractions failed. This is a recorded nonlinear numerical failure, not a nonexistence result.

The 102.946-second scientific run preserved artifact 16337047304, 65004 bytes, ZIP SHA256 043b6680ba3394992b3dfb1a52006a9507272a2b76b3226aeac78e445c208f69. Its accepted-amplitude-0.npz is 23820 bytes, SHA256 eb09857b5415927da9e5901051c665f972e59087ab00ac6ecc79274800913619. All failed trial histories and the exact restored ancestor identities remain in the artifact.

## Exact relation to the physical Gauss defect

The polar-scaled coefficient residual is not the physical curvature error. For a direct height z=h+U, define
$
 R_k={ (L_yU-N_y(U))_k\over y^6s^{k-1}},\qquad
 d=y^6+m^2s,\qquad
 J={\nu^2\over\nu_0^2}
   ={\det(g-dz^2)\over r^2r_y^2}>0.
$
All output modes, including the unretained ones, are included in this identity:
$
 \det S-K_g
 =-{m y^3\over4d\,J}
       \sum_{k\ge0}s^k R_k\cos(2k\theta).
$
Indeed the original Darboux determinant residual is -(rw/E)R_r, with E=1+w^2, while det(g)=Er^2, nu_0^2=1/E, R_y=r_y^2 R_r, and r_y^2=4y^6/s. Substitution gives the displayed exact formula. It is independently checkable against the actual height Hessian and the actual reference curvature.

For every finite interior collocation node the weights m*y^3*s^k/(4d) are strictly positive. Multiplying the retained residual by these weights leaves its exact zero set unchanged. It gives its physical angular coefficients before division by J. On J>=J_min, their absolute sum divided by J_min bounds the retained physical error. This does not remove the unretained outputs, and does not retroactively turn a failed original unweighted 3e-9 gate into a success.

The successor keeps every original equation, uses the displayed positive physical weights for Newton merit and a separately stated 3e-12 retained physical tolerance, reports the original scaled residuals too, and still tests the full independent Gauss defect. An amplitude predictor scales the actual direct height to the requested pole value before correction; it does not accept that predictor as an isometry. It starts from the saved accepted six-control field. Final inputs would still have to be frozen, reconstructed in space, and pass the whole topic requirements.
