# A necessary three-time bound on the outer R395 annulus

Let \(t\in[0.56,1]\) denote the **radial variable of native chart 5**. Physical time is \(h\in[0,\pi/2]\). Fix the same native point \((t,\xi)\) in the rotating body frame. At each of the three times below the actual material label is \((t,\xi+h)\). This change of material label is legitimate for a supremum over all material points and times. At these points the material registration is the identity. The angular registration and its derivatives vanish above the cutoff at radial variable 0.5564285714285715. The four stationary height markers are supported on native chart 4. The original target at all three labels is the same \(g_*=dq^2+g(q)\,d\theta^2\), with \(q\) the true R395 meridian arclength and \(g\) independent of azimuth.

On this annulus the entire native field and all static physical increments have first derivatives independent of time in body coordinates. World rotation about the vertical axis is constant in the spatial derivatives and preserves their Gram matrix. All spatial differentiation here is at fixed \(h\). These facts apply to the complete physical derivative at the three actual labels. They permit the following necessary inequality for the specific independently varying family `9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08`.

Take either consecutive pair of its three time nodes. The coefficient weight between the pair is \(S(x)=x^3(10-15x+6x^2)\), with \(S(1/2)=1/2\). Let \(A,B\) be the complete body first-derivative matrices at the two endpoints. The complete middle derivative is \((A+B)/2\). With \(G(X)=X^TX-g_*\),
\[
G(A)+G(B)-2G((A+B)/2)=(A-B)^T(A-B)/2 .
\]
Conjugating by \(g_*^{-1/2}\) and bounding the three individual residual norms by the whole-family error gives
\[
\varepsilon_{\rm whole}\ \ge\ \| (B-A)g_*^{-1/2}\|_{\rm op}^2/8 .
\]
The endpoint derivative difference uses only the actual two sets of 1,365 coefficients. A material ray \((p,s)\) gives the lower bound \( |p\Delta X_q+s\Delta X_u|^2/[8(p^2+g(q)s^2)]\).

The consumer binds the SHA of the concatenation of all three actual coefficient rows and verifies each individual SHA, dimension and time. It encloses the full R395 arclength and target, rejects a site if the cutoff might be active, evaluates the real Fourier/cubic derivative boxes and computes the signed Rayleigh lower bound using outward arithmetic. A floating eigenvector chooses one additional test ray. The axes are also tested. For the elementary reference pair \(g=4,\Delta X_q=(1,0,0),\Delta X_u=(0,3,0)\), the exact bound is 9/32 and the independent interval call returned 0.2812499999999994. No numerical lower bound for the actual three-time field has been inferred from this elementary check.

```sh
node scripts/3f95_short_waist_d2_temporal_secant_obstruction.cjs THREE_VERTEX_MANIFEST 256 48
```

Source commit `3cf134a986501c4e285af671cb05449361e2c87a`. The fixed one-row family defined separately in `3f95_short_waist_d2_frozen_first_temporal_vertex.cjs` has zero temporal coefficient difference on this annulus. Its uniform whole-time upper bound does not upper-bound the independently varying three-row field.
