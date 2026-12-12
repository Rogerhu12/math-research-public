# R2283. Three widths of ambient tangent strains on a frozen Schur-designed initial sphere

**Independent numerical experiment.** Use the R2279 physical initial sphere with NPZ SHA-256 `09f274f615f45e402fa337ea5b23a46e3a9e182cfe3a7ab1ef7bcbe9b4de2391`. At its 88 audit times and the separate $(241+171)\times173$ material grid, the relative peaks before the extra strains and after widths $.17,.09,.048$ are respectively 1.618405267, 1.618405267, 1.618405267, 1.618405267 ppb. The associated times are 0.01953125, 0.01953125, 0.01953125, 0.01953125. These extra tangent strains do not decrease the worst independent peak.

At each of the 32 moving centers choose a physical orthonormal tangent pair $e_1,e_2$. The three affine jets have zero central value and derivatives $e_1e_1^T$, $e_2e_2^T$, $(e_1e_2^T+e_2e_1^T)/\sqrt2$. Multiply by the radial Gaussian and average over the eight mirrors. Fit the complete existing 180 Fourier/near-normal coefficients jointly with successive groups of 96 such new strains on two fitting grids. Cap the moving value, derivative and Hessian as in R2279, then apply the same initial fade. This retains the R2279 all-time reach and R2263's strengthened full-space one-ppm bound. All 468 real moving coefficients of the last stage are saved at each audit time. The data hence permit independent temporal reconstructions even though the spatial enlargement plateaus on these inputs.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/5b58eceae20c4f931748030348cc946ecc8cdfab/.github/workflows/larger-6b811939-local-tangent-jets-on-schur-sphere.yml) · [Run 48912483406](https://github.com/Rogerhu12/math-research-public/actions/runs/48912483406). SHA-256 of the uncompressed JSON and the saved physical coefficient NPZ, in shard order:

```
a00686d2328e0ba8883cc237d9de60c8547e07329b6efc6e2b2b648c183e59a1 e1047fa37067ee006f96e7ce0c4d792be7da3cd7ee94baa091a48e9f4f181ccd
c1ce0d8454d16d5d5e6987befd923e2279afd4dc53f52518e3d72a91114c0292 e998790f4af0b57fe72ce7c186b9c0b68a7791aced92bedfc00952f9bb7bc0aa
528af3162ad2b2b5b38f4f7d56cac7c0e9c9cbf0d30b0503c11638da28c70803 e6f206dcd1d2821dff8a1afeb7a5b638ccd6324d2303a15eec6b9b8ab0366a4a
9e0f045bc67acc00415abf35f5f699c1b6aed007d6460274000c9f057eea91c2 a03ecc755f230ff120b9e18f1a53c360e232297f5c8c79fef3053adf732b74c1
eebd51bf10f3f63b7e0d9c2614980554c12d75880f3a186179c93bd1dfc89cd9 e46ed55a1e3636dcab3cce9df842daca1543573d20570499e81895497c9a8192
854136ee718d5f2901c6390305ff88157d5136c9e492b6e0fce6da9c700420b6 85f28fc1c1074949a07ddb3337dd8d894a995ee3f37ad543f4e3c66e54434333
81149e6918b4ba463a35105b60e2b5d0a1e4f3d39cb544998cd19f7dd9be592d 469718d63895c21a4a1ebf28de793b817df8b7de42c9288de659499d3b581303
d4fb98724720262a588ab11fb76d3fba5f2c8e57eb83e8d9d0ee6f605251f3d1 43f235003386360bb9dc25c175bd3e7e6118ad0de4d40ddde12544700553ebcf
2b570b5eea7b83195b365bed517d56fc8f815e653c274f813f040f384c8cd57e 834ca994c91fd7b39738210d47c82236fb910c5df23e5666c0a86913dbf8a58a
ce6ac4c40e2043ab2f56b60bcf56f2841582fd106a699d6e177b8ee477790b61 9252cb33a84871a812c665826f35f2ea9b8068c03bda341d9f8b48b4659a8743
```
