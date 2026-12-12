# R2582. Using the true second derivative jumps of the Gram discrepancy

**Use the actual regularity of the material surface.** At each interior native knot let $J=[\partial_s^3Q]$ denote the jump of the third radial derivative of R2151. All added fields of the R2530 higher motion $F$ have continuous third derivatives in each chart. For the difference of the two induced metrics, the jump in the second radial derivative in the physical frame $(\partial_s,\lambda\partial_q)$ is therefore
$$
\begin{pmatrix}2a&b\\ b&0\end{pmatrix},\qquad
a=F_{t,s}\cdot J_t-F_{0,s}\cdot J_0,\quad
b=\lambda(F_{t,q}\cdot J_t-F_{0,q}\cdot J_0).
$$
Here $\lambda=1$ on the shoulder and $1/r$ on the disk. Indeed only the twice differentiated radial tangent has a jump. Whiten this matrix by the initial first fundamental form **at** the knot. This scores the unnormalized jump in a common orthonormal frame. Differentiating the whitening factors would be a different score.

On the R2530 higher B motion use the maximum of its jump score over the thirteen positive times and 187 equally spaced quadrant angles. The second score is the largest relative spectral error measured there. For the first ranking multiply by $h^2\min(1,\max(.26,3d/h))$ with $h$ the minimum of the native neighbor spans and the containing R2530 span, $d$ the distance to the nearer high-grid end. Keep $d>.016h$ and avoid the two outermost intervals on each end. Merge the two rankings as in the linked selector, trying the next jump and a residual rank advancing at half speed. Insert the selected 56 shoulder and 48 disk knots with multiplicity three. The quintic space remains $C^2$ and can now change the indicated jumps.

Time|R2530 on new grid|New peak|New RMS
---:|---:|---:|---:
0.015225383132953851|0.010422|0.010404|0.003661
0.31640625|0.043317|0.012364|0.002105
0.51953125|0.028776|0.012606|0.001664
0.622|0.079495|0.016421|0.002539
0.697|0.051037|0.016682|0.002859
0.703125|0.039729|0.017082|0.003590
0.735|0.032489|0.015052|0.002798
0.776|0.028343|0.017022|0.003720
0.856|0.031162|0.020716|0.002254
0.916|0.033237|0.023291|0.005391
0.951|0.034301|0.024816|0.002121
0.972|0.034890|0.030010|0.010992
1|0.036071|0.026814|0.008512

All errors are in ppb. Keep the initial surface and all previous positions as in R2554 and use its eight-step solver with $(602,428,85)$ including multiplicities. The independent grid uses seven offset probes per **distinct** span at shift $.612$ and 349 interior angles plus both axes. All thirteen sampled peaks fall. The largest comes at $.972$ and moves to the shoulder, $x=.719539805$, where its value exceeds the new disk maximum $.019171$ ppb. The error at $.31640625$ drops to $.012364$ ppb. These are new sampled positions. The separate work on every native knot must address the remaining late RMS and newly visible near-waist maxima.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/ddcd0abc7baf10094c2d09ba865fdc4f509649eb/.github/workflows/larger-6b811939-native-third-derivative-jumps-and-real-c2-compensation.yml) · [Public run 48950597726](https://github.com/Rogerhu12/math-research-public/actions/runs/48950597726). The seven partitions have the time lists of R2554. Part, position NPZ SHA-256, artifact ID and ZIP SHA-256 follow.

~~~
0 6fab76f8c3c036f54163b3be699481aa2bbdc3c622e3af49ca01e5aefdf186e7 16607871687 90a004794a7461ff65ce1583dc806870e528159a2e1dfbd90650d96fa18dc7ec
1 c448bae236d4feab090177297f11cb175fc386328a04c43c963a01fb2c4e5b72 16607204852 02bccbbe4ddbf4be45be4d5ddb3f83209e4c1e00afb799f954b8a2a1ebdd28ac
2 fe13a93523e71a2d523fb5ef31d8f1581d184f819774125e0f9efe742ab75844 16607049851 506ea9f671ab5950d0a310415c8304dd340825f6bdf40345bcb92b11b114628a
3 10d831a915b3fe4f56e032ded82c91a609e17ddc1712afe53a9f4119f82777d8 16608741614 6e396a79c66d9fcd24739daf9006ea410639bd4d0626f0687171334fe85a7150
4 cfda33ccc6a8bf22e92fd4ff39461d196e7e35998fe43d8a200c5a4f3e71a26a 16608950521 f243e81e74f0aef5237dbfddb047c12149dc19729c6b73c28429d843b26f2e7d
5 707735ad7370001cdd83e94ecca8b368d27e74f17f831f8b91d5862516386dec 16607929546 583772e8b194f142397d7a29d2e7d98e802620064baa6691972844df784c324f
6 167764f4b7677f2db7ee979eea0d07d05f043a007f93f7324150bdb9ffe6b5cc 16608759932 29ce5815616f5ecd82931ef613e1b539448b3510bc1a760c79c5ad4f9b5c36ce
~~~
