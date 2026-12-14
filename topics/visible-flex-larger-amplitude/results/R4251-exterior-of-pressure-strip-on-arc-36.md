# R4251. The exterior of the pressure strip on arc 36

Keep the unpatched physical arc and reference of R4195. In the region $x\ge 2.64$ the shoulder price is below $.062336$ ppb. Thus the complete arc, including the two endpoints attached in R4195, costs below $.422021$ using its sharpened arithmetic and the same disk.

Use [49300298929](https://github.com/Rogerhu12/math-research-public/actions/runs/49300298929) with the signed interpolation of R4195 for the background $B$ alone. Test every entire original strip meeting the open exterior, including all of strip 780. This includes some interior points in the first test strip, but its background result is used only on the closed exterior where both pressure fields vanish. The clock breaks in $u$ are the seven stored equally spaced points from $0$ to $1$ with step $1/6$ rounded as in the source. There are no pressure time knots to respect.

Take $N=96$, $M=1008$, $L=152$. The frame enlargement $1.36$ still exceeds $\sec(37\pi/192)\sec(398\pi/4032)$. In the R4195 formula remove $p_t,p_q$ and use
$$
 \delta=1.566\cdot1.25^2(d_0+.000023)+.00003.
$$
The background remainder is $.444445(1+K)(e(64,L)+1.25e(398,2M))$. The separate $.000051$ still covers
$(2.25+e(64,L))\cdot.0000201+1.25^2\cdot.000002$.
All node and filter arithmetic is as in R4195. The radial coefficients are the same background columns, and testing the first strip in its entirety uses a single native and correcting polynomial on that strip.

The six sample counts, including the reference and exterior samples in each, are $45,23,21,21,23,45$. The report covers 454 consecutive strips. Its maximum price before final scalar allowance is below $.062334740$ at strip 781 in clock piece 5. The reported frame defect bound is below $.007649$.

SHA-256 of the report

    e584113d7169690d01f24e8449aa5da3890984acec6181d4798e28f765f03cf0
