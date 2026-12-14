# R3465. A signed material test at the residual central peak

On the surviving central shoulder of R3453 the actual R2698 price is below $.886751$ ppb. This includes the version of R3437. Keep every R3453 cell below $.88785$ ppb and recompute the others in [run 49267778462](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778462).

**Center the test on the reference.** For R3317's symmetric preconditioner $W$ and true Gram matrices $G,g$ write
$$
 H=10^9W^T(G-g)W,\qquad K=W^TgW-I,\qquad
 E_\pm=\pm H+.020I-.8879K.
$$
For $\|K\|\le k<1$ and $\|E_\pm\|\le h$ in both signs one has
$$
 \pm H\preceq .8879(I+K)+(h-.9079)I.
$$
Consequently use $.8879+(h-.9079)/(1-k)$ if the numerator of this correction is nonnegative, with $1+k$ in the opposite case. In particular $h\le .9079$ suffices to obtain $.8879$. The shift $.020$ exceeds $.8879k$ here and keeps the opposite extreme eigenvalue from increasing the needed operator bound.

**Arithmetic.** Sharpen R3429 for these same 45 or fewer columns. The native and spectral contractions are ordinary vector and matrix products (no fast matrix multiplication). Each term in a dot product of length $l$ experiences at most $l$ roundings on its path to the sum, one product and at most $l-1$ additions. Fused multiply-adds and summing blocks first also satisfy this bound. Thus in R3111 use $\gamma_l=lu/(1-lu)<1.001lu$ for these contractions, $u=2^{-53}$, retaining the export costs. The native constant is at most $1.001(27+6+58)+2(27+8)<162$. For the spectral constant use $1.001(114+120+58)21+2(114+8\cdot21)<6704$. The individual and combined spectral masses are below $.007624$ and the native mass is below $1.79$. Keeping even the original R3429 allowance for the corrections gives per tangent entry
$$
 [162(1.79)+6704(.008)+11(3(45+6+132)(.00070)+7(.251)10)]u+3\cdot10^{-15}<6.4\cdot10^{-14}.
$$
With raw Frobenius bound $4.43$, the transformed tangent error is at most
$$
 4.67\sqrt{6}(6.4\cdot10^{-14})+4.43(2\cdot10^{-14})+6u(4.43)(4.67)<8.4\cdot10^{-13}.
$$
Thus $4(1.01)(8.4\cdot10^{-13})+10^{-13}+1.5\cdot10^{-13}<.0038\cdot10^{-9}$ includes the two Gram errors, short arithmetic and spatial truncation as in R3429.

**Calculation.** Keep the R3453 definitions but use 5120 phase intervals, 256 radial cosine intervals and 1188 angular intervals per quadrant. For the unchanged spatial degrees $34,294$, R3227 gives $e_1+e_2+e_1e_2<.0013$. The measured reference defect is below $.014$, so the R3377 estimate for $k$ remains below $.02$. Apply R3227's two filters separately and jointly to each full matrix $E_\pm$ including the shift. All R3429 mass and defect limits hold. Use a grid allowance of $.003801$ ppb. The extra $.000001$ covers $.8879(2\cdot10^{-7})$ and the final short operations. Use $.000151$ for the return from spatial truncation since the reference tail occurs with the same additional factor below $10^{-9}$ relative to the price difference. Thus use
$$
 m=(A'+1.563(.003801))/.9987+.000151
$$
with $A'$ as in R3227, taking the worst of both signs at each stage.

For a Euclidean unit direction in this frame the time substitution costs at most $1.02(.000201)<.000206$ each way. The uncut surrogate is bounded by $2.78(1.02)+.020+.8879(.02)<2.88$ from R3453. Apply R3381 with kernel of degree 20, radius $.1$ and cap $1/\cosh(2)<.266$. The retained angle interval is $[.745,2.44]$ as in R3397, i.e. zero-based phase indices 1230 through 3969 inclusive, after allowing for the separate reference. The reflected and omitted nodes stay at distance at least $.1$. Including factorization, the time allowance follows from $1.00001\sec((\pi/64+10^{-6})(1+20/128))<1.0017$. Hence take
$$
 h=1.0017\max\{.266(2.88),m+.000206\}+.000206+10^{-7}.
$$
The three residue classes exhaust the common partition. Only cells 484 and 485 require a new check. The run with the larger grid reserve $.006001$ gives $h<.902285,.910147$ respectively. For these cells the spatial term governs the maximum in the formula for $h$, even after the reduction, since the reported spatial quotients before adding $.000151$ exceed $.900$ and $.908$ respectively. Hence each $h$ decreases by more than $1.563(.0022)$. Both revised values are below $.906709$, giving prices below $.88675$ after accounting for $k<.02$. On every other cell keep R3453's shortcut below $.805$, if used. Otherwise the R3453 report maxima on all three residues satisfy the same arithmetic hypotheses. Reduce the R3453 grid allowance from $.006$ to $.0038$. Its two direct spatial bounds decrease by at least $.0022$, since their respective multipliers are $1.131$ and $1.563/.988$. The reference division and time factor only increase this gain, apart from the window floor below $.011$. Thus on those cells the original threshold $.88785$ becomes at most $.88785-.0022=.88565$. Include $10^{-7}$ ppb for final arithmetic throughout.

This improves the proof on the same physical motion. Combine with R3429 on piece 9, R3461 on the other exterior pieces, and R3389 on the connections. The actual full peak lies between $.87928050386469$ and $.910908$ ppb. R3453's interpolation from R3389 consequently has true peak below its starting value by more than $.05104103s$ ppb at every fraction $0<s\le1$, using $.96194903298462$ from R3421 and a variance charge below $2.78\cdot10^{-10}s$ ppb. No ordering relative to R3397 follows yet.

SHA-256 in residue order

    d536cb895284f27c19054699f1b483e3b0923cb6e9fe95698be6211abe522b2b
    5a210169ef02dc8b24d664aaf349d05d4c253b44418419d49b5289ae2f74d330
    c0c4db518c21c5c4c6d71db351897dc67e74c6b9ea7396f5be99c961b1711d08
