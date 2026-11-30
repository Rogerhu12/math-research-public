# A free rigid receiver on the same complete initial metric

Work on the same seven physical R382 inputs and complete $g_0$. In the co-rotating cylindrical frame let $X(s,u,h)$ be the actual bridge position, including every accepted temporal group, and $h=\eta-\eta_0$. Write $J(x,y,z)=(-y,x,0)$ and $e=(0,0,1)$. A new physical position and its receiving disk are
$$
\widetilde X=R_{\theta(s,h)}X+z(s,h)e,\qquad
\widetilde X_{\rm disk}=R_{\theta(L,h)}X_{\rm disk}+z(L,h)e .
$$
Both functions vanish at $s=0$ and $h=0$. Their radial derivatives $b=\theta_s$ and $w=z_s$ have clamped quintic controls with their first three and last three full controls zero. Their integrals are taken in physical meridian length, $s=Lt$. Thus $w,b,w_s,b_s$ vanish at both interfaces. The new bridge shares the original collar's complete two-jet and the transformed disk's complete two-jet. Lower copies are reflected through the waist. The receiving disk at a fixed physical phase undergoes a single ambient rigid motion. Its first fundamental form and its standalone reach are preserved. The central patches and both collars keep their original positions. Because $h=0$ gives the identity and zero spatial derivatives of the pose, the complete original initial metric remains $g_0$. R382's full complementary Gram bound continues to hold.

Removing the common rotation in the new spatial frame, the true derivatives are
$$
\widetilde V=V+bJP+we,\quad \widetilde U=U,\quad
\widetilde A=A+2bJV+b_sJP+b^2J^2P+w_se,\quad
\widetilde B=B+bJU,\quad \widetilde D=D .
$$
The full angular component $I_{uu}$ therefore stays fixed. On every actual spacetime observation grid $\max|I_{uu}/(g_0)_{uu}-1|$ is a genuine sampled obstruction to any uniform improvement by these motions alone. The program reports it beside the original four-grid peaks. This test distinguishes a deficient radial/shear correction from an already angularly obstructed position. The scorer uses the complete non-diagonal R382 Cholesky matrix and the exact quadratic metric of the proposed position.

At each real negative phase node, an angularly resolved weighted least-squares search fits $w,b$ in one radial spline space. Temporal interpolation uses $\cos(3kh)-1,\sin(3kh)$ and preserves the initial phase exactly. The material surface and frozen metric stay fixed. The explicitly integrated $z(L,h),\theta(L,h)$ carry all disk material points, including all of its small native harmonics. An outward sum of the true B-spline integrals and the temporal coefficient magnitudes bounds the entire phase interval's receiving motion. The whole bridge's six jets and pose are evaluated on independent geometric grids for each selected field. The nonlinear Gram and geometry samples do not supply a continuous normal-tube or full spacetime error certificate.

The new source is `scripts/3f95_strong_free_rigid_receiver.py`. `--fixture` checks all six material derivatives against an explicit Cartesian transformation. `--prefix INFO --work DIR --bare-prefix` tests only the actual original h24. To test a genuine later f09b field, supply `--prefix INFO --work DIR --physical-log LOG --expect TERMINAL --directories GROUPS...` and all physical coefficient files from that job. Each previously accepted temporal group is read by its exact SHA.