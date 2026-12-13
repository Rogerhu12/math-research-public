# R3062. All three R2958 positive positions in one thick motion

The single fixed input of R2958 now has all three accurate maps at $1/3,17/48,31/48$ in a closed motion of reach $>.3307$, continuous into spatial $C^2$, with whole-sphere and whole-time error below **180.2 ppb**. All three positive maps satisfy the strict refinements of R2958 and R2974. This is the original joint reference, without the subsequent change used for the fourth clock.

Use R3010 with the extra weight for $e=17/48$, a stored binary64. Set $D=Z_4(e)-Y_R(e)$ with the full R2974 map. The new support is disjoint from the others. To compute $D$ subtract both the endpoint terms of the old displacement and the weighted degree-sixteen interior of piece 8, including the denominator. All powers are combined before taking absolute values as in R2958. Here are upper bounds in millionths for the position and first two jets, with the Hessian columns given separately as in R3010.

Chart|Cells|Position|Radial|Regular angular|First Hessian bound|Second Hessian bound
---|---:|---:|---:|---:|---:|---:
Shoulder|1234|.856|4.611|26.211|609|1534
Disk|812|.054|6.032|.542|4613|4075

These first three estimates on each chart fit within the $31/48$ allowances of R2958. Thus its embedding, reduction to the focal radius and displacement argument still applies. In the notation of R3010 take $p=.000027$ and $q=.0087$. On the same cells both signs are covered by the direct operator bound
$$
 (dD)^TdD\ \le\ g/10^{10}.
$$
Indeed the R3010 positive form tests succeed at multipliers $10^{10},15\cdot10^{10}$ respectively. Thus the squared-tangent variance costs at most $.1s(1-s)$ ppb at fraction $s$ here, within R3010's $200s(1-s)$ allowance. In particular the segment metrics exceed $.999999g$, and $r=.0000101$ suffices.

For the changed endpoint R2710 gives positive margins above $.0009222,.5112$ on $1234,815$ cells respectively with tangent singular values above $.2082,.8178$ before disk conversion. Keep $.00092$ after conversion. With $k=3.02378$,
$$
 k p^2+rq+270r^2<.00000013<.00092.
$$
Use the R3010 segment proof, with the same jet cutoff and increase of $k$ by $.00010$. This proves the whole tube. Finally apply R3030 using the unchanged initial displacement and the four disjoint weights, including zero. Its estimates carry over since the new variance allowance is smaller, the marked error is below $.01$ ppb and the denominator is unchanged. The marked maps are fixed by the projection. At the last time the change of labels has the same displacement allowance as R3030, also bounded by the $5d$ argument in R3095. In particular the original strict displacement tests still hold. No assertion of solver accuracy is made away from the three maps and the initial time.

[Jet difference, run 49043718471](https://github.com/Rogerhu12/math-research-public/commit/c5c35870d86509967c104a9527e084a6eed7ac68) part 0, [relative form, run 49009654093](https://github.com/Rogerhu12/math-research-public/commit/f6745571b494db411501ce2c9f39b7f06e33f087) parts 6 and 7 and [curvature, run 49008896668](https://github.com/Rogerhu12/math-research-public/commit/f11971698ae49476e14f28edf8a0988d75cf89a3) parts 6 and 7. Report SHA-256 in that order


```
a99f61b50959e7505205ae3cc2b6359e59c072ffd44546a99ac9acaffe343747
7a1e68e038dd81d1f3dd629c95e716c52400fe709a1bf1d257fcabcfcbc6fe61
dc1648e19a9367d3dfd3aaca069cb9897b072b9237b6af3e95fee9515e660082
855dec85ed62b8603c0d3c7d307c2507d2aebe048789ca28bbefaf600ee902ad
e736cf9a32a21d0d20853fe408c272742c3223836b425a0a5c6bebc2e197c8a0
```
