# Mean height derivative at the inner boundary of the moving exact collar

Fix any member of the positive R449 family, with the reciprocal registration of the four marked disks. The circle of material radius one is disjoint from all marked disks. Let s be meridian arclength from this circle toward the inner equator. The fixed b11c metric is (ds^2+f(s)^2du^2) there, with (f(0)=1) and (f'(0)=-1). Orient the upper normal by (N=X_s\times X_u/f), which points nearly down at the upper boundary. Write (c=II_{uu}/f^2). The flat-start material connection and the periodic position give
\[
 X_{uu}=-ff'X_s+f^2cN,\qquad
 \overline{X_s}=(f/f')\overline{cN}.
\]
Only the value at the inner boundary uses this division.

Here is a quantitative sign calculation. In the R449 ruling variables let (a) be the angular foot, (p\le0) its radial ruling parameter, (J=R+p(1-\beta'+\beta^2)), and (D=R+p(1+\beta^2)>0). At radius one, direct inversion of the planar ruling gives (a_u=D/J), while the circular curvature is (c=\lambda D^2/J). Therefore (c\,du=\lambda D\,da). The actual upper normal is the vertical reflection of the original moving normal. R449 gives (N_z\le-\cos(.05812)) and (D^2>.5089684) uniformly. Rigid azimuthal rotation leaves these bounds unchanged. Since (\lambda\ge\lambda_0/10), the mean upward speed of the full upper boundary satisfies
\[
 \overline{X_{s,z}}\ge .1\lambda_0\sqrt{.5089684}\cos(.05812)>.0021 .
\]
For completeness put (w^2=\cos^2(\sin(3a)/64)+9\cos^2(3a)/4096). Pointwise (w\ge\sqrt{1+x}), where (x=(9\cos^2(3a)-\sin^2(3a))/4096). Its mean is (4/4096), and (\sqrt{1+x}\ge1+x/2-x^2) on the whole range. Thus the mean speed defining (k) exceeds (1+2/4096-(9/4096)^2), which yields (\lambda_0=\sqrt{k^2-1}>.031).

An opposite constant translation of the two annuli changes neither derivative. The lower reflected boundary moves down by the corresponding mean speed. Thus any exact continuation of these particular boundary jets at fixed material metric initially increases the mean vertical separation of the two collars. This sign constrains the Cauchy input and its immediate continuation. It supplies no total-distance obstruction to a different global bending of the returning walls. Reflecting the upper and lower collars in their respective original horizontal planes reverses the sign exactly and preserves all four marked first forms. The source at `e8da95ef79a25b987aff5ade907ee75bdc66b38d` implements that distinct input and recomputes its complete surrounding walls.

Run 46601329262, job 142482985318, integrated one set of meridian frames at five phases and built a single 112-span, 96-mode finite position (archive `d27286ce806641fe29ccfcf5b9d53ca074a0d863a009f0cce7ab6adfb4393867`). The incoming position and its first two radial derivatives agreed with the exact collar to (4.37\cdot10^{-15}). All six spatial derivatives in the independent checks came from this same radial quintic and its angular Fourier position, plus the original analytic boundary lift. On a 13-phase grid, the two wings through v=.15 had peak Gram error .000003604 and maximum absolute principal curvature 2.551. The original axial-height quintic joining them through the equator failed. Among seven cuts the lowest combined error and curvature occurred at v=.25, with complete 17-phase Gram 7.83954 and curvature 58.52. These measurements concern bounded wings and a failed closed interpolation. The full two-wall accepted parent remains the separate ac5b field recorded in the preceding note.
