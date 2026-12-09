# Stable polar and waist equations expose a resolution failure in the first compact finite Darboux continuation

This follows the actual [complete second response](R940-the-new-free-cylindrical-waist-has-a-bounded-complete-second-response-on-two-true-polar-truncations.md) on the new four-sine mother. The following identities are exact; the finite collocation returns below are explicitly unresolved.

## Exact finite equations

```text
For g=(1+w^2)dr^2+r^2 dtheta^2, h_r=-w, z=h+q u:
L u=u_rr+(w'/w)u_r+(w'/(rw))u_thetatheta
=q E/(rw) [u_rr u_thetatheta+(r/E)u_r u_rr
 -(u_rtheta-u_theta/r)^2-c u_r u_thetatheta+(c/r)u_theta^2], c=ww'/E.
Use u=sum s^k y^7 V_k(y) cos(2k theta), s=r^2=1-y^4.
The linear row divided by y^6*s^(k-1) is:
 y*s V''+[8s-4y^4*s*Ms-(8k+4)y^4]V'
 +[-(24k^2+44k+28)y^3-28y^3*s*Ms+16k(1-2k)y^7*Ms] V.
For stable nonlinear evaluation let Z=y^7 V, Z_s=-(7y^3 V+y^4 V')/4,
Z_ss=(21V/y+11V'+yV'')/16. The flat Hessian determinant can be evaluated using complex signed polynomial modes, det=4(u_zbarz^2-u_zz*u_barzbarz), with exact integer radial powers and signed Fourier convolution. It is not evaluated by FFT or cancellation of leading polar powers.
Define Hm=m^2/(y^6+m^2*s), Hd=2Hm*(Ms+3/(4y^4)), C=Hm+s*Hd.
For each ordered real cosine pair (a,b), Ba=a Za+s Zas and Tb=b(2b-1)Zb+(4b+1)s Zbs+2s^2 Zbss.
Additional radial-metric contribution to (Q/s)/s^(a+b) in the sum channel is
 Hm[2b Zas Zb-2(4b+1)Ba Zbs-4s Ba Zbss]+Hd[4b^2 Ba Zb-2ab Za Zb].
If a*b=0 use twice this coefficient in channel a+b. Otherwise add it once and add difference-channel
 s^(a+b-1-|a-b|)[-2Hm Ba Tb+4b^2 C Ba Zb+2ab C Za Zb].
After adding the flat determinant factored by s^k, multiply all channels by
4*(y^3/m+m*s/y^3) to get the scaled RHS.
One transverse construction parameter is w_beta=w*exp(beta*s*(1-s)); Ms_beta=Ms+beta*(1-2s).
Changing beta while constructing separate finite shapes is not an isometric time path. A chosen material must later be frozen.
```

The physical scalar equation and the regular linear row were independently expanded before the native solve. Every included angular product is evaluated through twice the retained truncation. The output modes above the truncation are measured separately.

The polar Cartesian determinant contains separate Zss Wss=O(y^-2) terms which cancel. Its waist prefactor is O(y^-3), so numerical subtraction can introduce O(epsilon_machine y^-5) error. For y<.6 the corrected source instead evaluates the original five Q products with exact cosine/sine convolution; s>.8704 there. For y>=.6 it uses the polar Cartesian formula. The identical unknown-independent split is applied to the full polarized Jacobian.

## Actual gates and complete unsuccessful refinement

Run 48400140651/J148647274481 stopped before scientific continuation: the unfactored physical PDE agreed to relative 2.59e-15, but the directional Jacobian did not. Artifact 16332388227, 1263 bytes, SHA256 f3d2a209aed374909c97cb8b6fa0ce5ba0d19b51048e9dd890e8eeb38996a755 preserves it. The diagnostic 48400531837/J148648670129 separated coefficient and beta directions: beta passed; coefficient complex-step differed by 2.19e-6. Its artifact 16332113114, 1261 bytes, SHA256 139e31fb8f34c54a637502ff5345d9f13d72e1d2abcfc4125c96400b82a345ed preserves this failure. Neither gate was relaxed.

Corrected [run 48400844026/J148649802170](https://github.com/Rogerhu12/math-research-public/actions/runs/48400844026/job/148649802170), trigger 45cadd43579cbf44ed0cff9664b4ef98fbe43a18, used source 98c86e3c3c21ac5023395a703055025b8157a600 and configuration 8ef19268894956d7645f6e63fd174bb496707b8f. Profile source 1bdf5c06339d2cd7f0ab1c32f9aafcda11b9cbb0 and original mother f18d0d005e375490bf1d16809b191d80a9dacf5e are pinned in its receipt.

The whole-vector complex-step derivative then passed at 3.63e-16, its real centered difference at 1.05e-12, and the independent unfactored PDE identity at 1.72e-15. Both larger resolutions passed their independent vector gates. Scientific computation took 7.667 seconds.

| K | N | last retained root q | beta | independent retained scaled peak | unretained scaled peak |
|---:|---:|---:|---:|---:|---:|
| 3 | 24 | .06 | .1027094458 | 39.4751 | 215.478 |
| 5 | 36 | .15 | .8009950538 | 1563.9660 | 2539999.865 |
| 7 | 48 | .15 attempt failed | .7339047861 at failure | no accepted root | no accepted field |

Even q=0 at N=24 moved beta to .0240567829 although the designed exact kernel has beta=0. Its work-grid residual was 2.45e-9 but its independent scaled residual was 8.92393. Thus the low radial degree did not resolve the known first mode. This supplies a direct, separate explanation of why a small collocation residual cannot be accepted.

At K=5,N=36,q=.15 the retained equations reached 6.96e-10, while the independent height-Hessian principal curvature sample was already 6.54429. These are unresolved finite fields. Positive horizontal projection does not fix the off-grid or unretained errors.

The selected beta=.8009950537937102 was actually frozen. Taking q=1 to define the direct height unknown U, the pole-amplitude slice was removed. The nonzero K=9,N=64 Newton refinement failed after actual backtracks; independent retained peak remained 108713.8 and unretained peak 3.29117e10. The proposed K=12 frozen level therefore did not run.

Artifact 16331259713 has 39480 bytes, SHA256 33a832c9f1c41e986379b35076fe0f245b36a23c15c9bf7a393d296819d182c7. Its failed frozen trial array has SHA256 aa4bf0f68f0cdc7ca8bca93fb59b0420ec120b2f99ebe34fe7832b4ac3175b2b. All actual intermediate fields and failures remain in that artifact, with source and inputs in Git.

The successor first resolves the known e^P radial kernel, then continues the same full equation at higher radial and angular resolution and checks the physical Gauss defect before selecting another seed. This is not a no-go for the exact finite problem. Whole Cartesian reconstruction, embedding and tube, simultaneous macroscopic material displacement and noncongruent images, and a converged frozen-metric limit remain open.
