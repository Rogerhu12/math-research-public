# R2786. The terminal sphere passes the full metric test on the same modified initial input

At the terminal clock $1$, the actual R2698 common input and its recomputed physical position have full-material relative spectral Gram error **below .01 ppb**. The same holds at the stored $.776$. Together with R2754 this gives nine complete positive-time material spheres on a single reference. In particular both $.972$ and $1$ pass on this input. For the original B input, R2718's fourth-level positions instead have errors above $.02295347$ and $.01895715$ ppb there. The two comparisons keep their respective initial surfaces. They cannot be concatenated into a fixed-reference refinement.

Use $X'_0$ of R2698 unchanged. At each time the actual sum of three background layers and the $(434,284,83)$ field is augmented by the new $(1229,768,92)$ solution. As in R2754, verify the stored initial vector against the original row 1 of W. Apply the R2698 exact convolution and both signed tests with $d=100$ on every cell. The smaller remaining margin is above $.000212$ at $1$ and $.0000475$ at $.776$. No cells remain open on either chart. These two results prove immersion and the fixed metric bound at these times. They do not bound curvature or the Gram between clocks.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/964fd9ccd45e3c6e1f8832ae1383b2c0f1e70c58/.github/workflows/larger-6b811939-one-new-reference-for-thirteen-full-fine-spheres.yml) · [Public run 48963611880](https://github.com/Rogerhu12/math-research-public/actions/runs/48963611880) parts 4 and 5 in R2698 column order. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f87e2a19109a2efe80c1b9954dc7dc82324e36e5/.github/workflows/larger-6b811939-whole-material-sphere-on-the-common-initial-perturbation-othertwo.yml) · [Public run 48970261729](https://github.com/Rogerhu12/math-research-public/actions/runs/48970261729) parts 4 and 5 for $.776$, then [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/7b161953fec5fb58dd4b5b93e2ee16e3aeb0fb8f/.github/workflows/larger-6b811939-whole-material-sphere-on-the-common-initial-perturbation-otherthree.yml) · [Public run 48973788400](https://github.com/Rogerhu12/math-research-public/actions/runs/48973788400) parts 0 and 1 for $1$. Each proof row uses R2754 column order and ends in the SHA-256 of coupled-report.json.

```
4 60bb0046c5daff409a38c26a0e701dd10b22bae87cd2c81c5dc720eba8564d5a 16615146713 a49b82540817cffa74e8dc7b0438712c72b02b75513b7e05dd44f9920d04fb07
5 e5bb04a188cbf87122e9449d013b2f4de6dfb261a412a36d49d7e8175fb25f8e 16616192273 679c0d026ee0e1d921aaef241b16d3097a84d3fbeaf5ac183edb55c7dd32573f
4 0 1278 4.7526069815403504e-05 0 [] 65047ceb2189c6085a294871069b8cc639acbb19ddd81733f8f628ff460e75a3
5 1 834 0.004025702099409257 0 [] 8b3311a371c982896de6fa71034abddcbfb2a4a0550d272c420c3daad13f80af
0 0 1278 0.00021223035179182217 0 [] c384fc8fc0e8494345b911982fbdb253aa827a59753b0a67a4afc70bac79aea0
1 1 834 0.009418216776280817 0 [] f9d02079b61311fd2a6093d9060910ad1752d2117e99a7b1df6672dc788b6cc5
```
