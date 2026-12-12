# R2279. A physical common initial sphere after eliminating the moving normal fields

**Numerical result.** Construct one actual new initial sphere from 20 distinct training times. On a separate grid of $(241+171)\times173$ material points and 88 audit times its worst relative spectral error, measured against its own induced metric, is $2.6288972845$ ppb before the moving fit ($t=.359375$). The first moving world-field fit gives $1.6184797583$ ppb ($t=5/256$). Adding the second and third normal widths gives the same value at this peak.

**Common initial position.** At 32 centers on the actual surface, estimate the tangent derivative of the unit normal from two independent centered secants. Cap its Frobenius norm by $3.1$. For displacement center $a$, normal $n$, and tangent differential $H$, the local world field is $(n+H(x-a))\exp(-|x-a|^2/(2s^2))$, averaged over the eight coordinate mirrors with the corresponding vector action. The fixed initial dictionary uses 84 Fourier columns and widths $.22,.125$, giving 148 real spatial degrees of freedom. At each positive fitting time eliminate its own weighted moving columns in the ridge least-squares system before adding that time's contribution to the single initial normal equation. Reconstruct this actual initial surface; its Cholesky Gram frame is fixed for all audits. The fitted coefficient bounds for value, derivative and Hessian are $(19.557392,120,1417.470216)10^{-9}$. SHA-256 of the saved coefficient/anchor NPZ is `09f274f615f45e402fa337ea5b23a46e3a9e182cfe3a7ab1ef7bcbe9b4de2391`.

**Positive surfaces.** The frozen initial displacement is faded by $\rho(t)=(1-256t)_+^2$. The moving field gets the complementary factor and uses the same Fourier dictionary and the successive normal widths $.22,.125,.07$. Three reweighted physical solves at each width retain the true quadratic Gram and cap the moving field by $(5000,210,100000)10^{-9}$. Apply the R2195 reach estimate with $r=.330796$, $d=210\cdot10^{-9}$, $h=10^{-4}$ and use the R2194 diameter. This gives reach $>.33078>D_*/10$ for the actual family. The normal fields improve the separate sample test at the first width. Further widths and a new initial metric by themselves do not produce convergence to $.01$ ppb.

[Immutable calculation](https://github.com/Rogerhu12/math-research-public/blob/91f5e002a9176c29b8dc2bc958e0507d80752311/.github/workflows/larger-6b811939-world-normal-schur-reference.yml) · [Run 48911111472](https://github.com/Rogerhu12/math-research-public/actions/runs/48911111472). Uncompressed audit JSON SHA-256 values, parts 0 through 9:

```
fc6de0dfb30d43d95b45eb7e5dc1e554700b6e46c2373b2df4b4cc60a3a7e534
2f0bdbfd809b4fe5229d4a553b28f7f8ac1a220edac1acbc5391e72991ec8cd5
8ea73440ec1846fe191fc6a9959d91c8f47ac99b9ec342e2c249868d1ccffcbc
2dfd9e7a8b49c09865c6d9df7b401e9c8910094a181dde09dd435b00fc0feff8
a96ef299b6129c0b9a1f0a8bfc2347b0a73cf117e721a878f5fdde3911d23e4d
5902ba08cf03edd9699ff66037796b0d5d10598ec0e78e6a22c95e3b6955c6aa
462b9b505609ac3432a8411eb8523f611614dc9b574d644b68a5744d6c3dfe2f
00b9dcce96003f6fb79158deb274a561e7314a76dfeacc3da768543838a9b7fc
803d93a91f7a78b6be5675bb9e6c6884b77c5f8eef2fe7002525afaf2014faac
bc3506f330a94273df7f361cfc2f095a268557b888b51ecb1428d5cfdf541e10
```
