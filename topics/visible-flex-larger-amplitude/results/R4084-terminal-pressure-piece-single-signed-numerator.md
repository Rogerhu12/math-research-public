# R4084. Pricing the terminal pressure piece with a single signed numerator

Use R3732 at $s=1$ on all of piece 61. Its price is below $.371001$ ppb. Use [49300298942](https://github.com/Rogerhu12/math-research-public/actions/runs/49300298942) on R3976's whole.json. Keep the disk by R3972 and the portion of the shoulder beyond the pressure support by R3976, below $.088$. Among the 892 pressure strips select exactly those with R3976 price above $.371$. Take decreasing order of the recorded tuples, assigning successive records cyclically to four groups. This gives $4\cdot133=532$ strips.

Apply R3800 on each selected strip, checking both radial endpoints anew, with degrees $16,24$ in the two spatial cosine variables. Only the compressed series for the mixed price need to satisfy the radial degree test. The omitted coefficient masses are charged uniformly, so it suffices that the retained tangent and Gram degrees in radius are at most ten and sixteen respectively. Time degrees use the R3800 rule on each eighth, with $n\le32$.

Replace $.003$ by $.001$ in that calculation. Indeed R3964's cardinal norm estimate gives below $2.77,3.04,3.23$ for degrees $16,24,32$, hence product below 28. The R3800 allowance is now covered by
$$
 .00012+28(.000012+.0000011)+.0002<.001,
$$
even adding $10^{-6}$ for the angular alias term. The frame and phase tests are unchanged. Add $10^{-7}$ and divide by $1-2.2\cdot10^{-9}$ as in R3580. For each strip either this result or the old R3976 price can be used. The four maxima of the smaller prices are below $.356447,.356929,.356441,.356442$.

SHA-256

    111853a966fb0dd5ca0a3e3554bf1bb7d68059ec899dc59a938827ceecc9161e
    17afb29f13ce983330bf1fada51f5c11e82b1a06de01751ee47da48eee301a29
    a81f714b3185eba7187ce18893049737cbbdc28b816c339625ae6b951ebc4236
    fc4e096bcf331c669cf213e54e69cc1d0e3a4682d0bde8a010a7c0f35a4ad3b7
