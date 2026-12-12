# R2438. Full shared normal projection and the repeated late cap contact

Use the two R2354 references based on R2246 section 3. Lift at **every radial control** the products of the local normal and angular cosines up to index $L-3$ to the admissible three-component space. Project at the selected control, keep singular values above $10^{-4}$, then remove the scalar waist row. This produces 686 or 1260 shared columns. For each of the eighteen R2386 clocks form and factor the weighted moving normal equations at the actual position with the same waist constraint. Apply the reduced shared matrix by this sequence for any initial direction $v$:

1. Differentiate the initial Gram in direction $v$.
2. Project it by the eighteen constrained solves, with their diagonal penalties.
3. Apply the initial Gram adjoint to the sum of the weighted remainders. Add the shared regularization.

Use 14,22,36,36,28,24,20 conjugate gradient steps at most, respectively, over seven updates with exponents $2,2,2,2.35,2.75,3.3,4.1$. Include the quadratic difference of initial and moving gradients in a second moving solve before the nonlinear trial. Train with four probes per cell at shift .5, audit with seven at .173 and $4L+9$ interior angles and axes. The audit recomputes each row's **own new initial metric** from the returned physical position.

|R2354 section|Shared grid|Moving grid|Grading|Last training peak|Audit peak|Time|Max RMS|Max curvature|Initial shift from R2151 in microunits|
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
|0|32,22,14|126,88,48|.699|1.770336|1.771130|.8809|.374576|3.014811|74.09004|
|0|42,29,19|144,105,53|.764|.283578|.337747|1|.0687795|3.014399|74.05316|
|1|42,29,19|144,105,53|.764|.840291|.910955|.916|.146172|3.014661|80.27904|

Errors in ppb. Training uses the preceding normalization. On row two the audit at .622 peaks on the shoulder at .318668. From .735 on, **all ten peaks** occur at the disk radius .9948619272888929 and $\theta=\pi/2$. They rise from .238520 to .337747. This identifies a common physical location for a fixed-input refinement. There is no bound between samples here. The three rows cannot be used as a single convergence sequence.

Use the [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/fa768b56335440d497fd0d19ec98c27243c91b79/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48934820933](https://github.com/Rogerhu12/math-research-public/actions/runs/48934820933) with SECTION 0 through 2. The two prior coefficient layers regenerate from R2246 and R2354. For each section the coupled-state.npz SHA-256, ZIP ID and SHA-256 are

~~~text
2cc5ebd70d3c52c1cafb2f036952f66be43aec217fe78033953740d3d6d3bc0d 16600872440 59e96fd027137ea1c1197239e678cf41de4e891bf57d3e32c8414ecd4cddf784
a1f4ba17bae7a1dba40d9f461f3999398aee6b36b5b613018f5cd0bea8ec8038 16600168067 830c22422d2f9303526881c4b864d088a73f3b93430bb61678d8c0e69741e573
f453c2580a296450f5618dee021a16c7265e054476a834744bfa48b5579d744c 16601031806 4618a9b4bc63320544d9f0d5985de92f87e23bf7c5522374a7d4ef90bacfda0d
~~~
