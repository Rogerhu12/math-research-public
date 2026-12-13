# R3199. The physical decrease on the late B interval exceeds .00718 ppb

Keep the motions $X_3,X_4$ of R2959 and R3019 on $[5/8,2/3]$. For the same $g_B$, let $E_j$ be the maximum absolute relative squared-speed error in ppb over all times, materials and directions. Then

Background | $E_3$ | $E_4$ | $E_3-E_4$
---|---:|---:|---:
Octic | $(.55265636,.59673660)$ | $(.52694455,.54104544)$ | $>.01161092$
R2151 rational | $(.55265660,.60116688)$ | $(.52694479,.54547573)$ | $>.00718087$

Consequently in the rational case every continuous mixture with weight $s(t)\in[0,1]$ on $X_4$ has price at most $E_3-.00639987\min s$ by R3019's $.000781$ bound on the squared difference. Its reach exceeds $.3307$ and all three endpoint positions remain fixed.

**Lower bounds.** At the R3019 witness on the left, with local time $.667767$, the rational price for $X_3$ lies in $(.55265660230,.55265660231)$. For $X_4$ take local time $.662853$, shoulder radius $1.4032653837426687-2^{-40}$ and longitude $1.04251587182182$, with the three decimal inputs treated as binary64 dyadics. The octic and rational prices lie respectively in $(.52694455348,.52694455349)$ and $(.52694479442,.52694479443)$. For each use the R3019 directed generalized eigenvalue check. In the rational evaluation restore the native and two spectral terms at the given physical time, retaining the identical seven position weights.

**Upper bounds.** Use R2959's archived signed margins and its R2995b reference bounds also with R3019. For every radial cell and each of the $N+1$ tested times ($N=64,128$ in stage order), take the price $10^9(1-\mu/\Lambda)/M$ as there. The time polynomial on the octic background has degree 16. If the maximum for this material direction occurs in one given time cell, the greater of the two neighboring bounds times $\sec(8\pi/N)$ suffices by the strong Bernstein estimate. Where this exceeds $.55265,.52694$ respectively, also split that cell into four equal parts in the affine variable $2u-1$. On each part express every degree-16 Bernstein coefficient by the R2959 linear combinations, using only nodes on this same left piece. The linear program merely proposes weights. Apply a 640-bit inverse on the columns indexed by multiples of $N/16$ to the entire residual of all 17 Chebyshev moment equations. Round the resulting absolute weights upward and sum against the nodal prices. The program inflates the final positive sums by $1+10^{-12}$ and adds $10^{-11}$ ppb, covering at most 129 products and their sum. The two maxima of the resulting bounds are below $.59673660,.54104544$. Restore the rational terms at cost below $.00443028$ ppb by R2835. In both cases the right piece retains R2959's smaller bounds.

[Run 49073627995](https://github.com/Rogerhu12/math-research-public/actions/runs/49073627995) and [source](https://github.com/Rogerhu12/math-research-public/commit/9061cc693391e7b50a0cbc366ed0cdabb436084a). Report SHA-256

dfea50b17cc0ff8b21533345568e638af87174e2be871adc70eac718bdd8a572
