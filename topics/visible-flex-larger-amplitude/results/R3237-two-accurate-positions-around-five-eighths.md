# R3237. Two positions on opposite sides of the B clock at $5/8$

Take the moving exterior of R3233 with the R3358 displacement on piece 13. The original twenty-four R3205 positive positions persist. Add the positions at $s_1,s_2$ given by the exact rational formula
$$
 s_j=q+(a-q)j/32,\qquad q=.622,\quad a=.697
$$
with binary64 $q,a$. At every time of both closed intervals
$$
 J_j=[s_j-2^{-n_j},s_j+2^{-n_j}],\qquad n_1=48,\quad n_2=51,
$$
the relative Gram error is below $.01$ ppb against the same R2698 initial metric $g'$ over every direction at every label. Both intervals have strictly decreasing half-distance of the two tracked waist marks. All accurate intervals of R3233 are unchanged. The same motion is continuous into spatial $C^2$ on $[0,1]$, has reach $>.3307>.1D'_0$, the same $\delta_{\rm mat}>.66289$ and $\delta_{\rm E}>.06459$ of R3082, and maximum error below $8.572$ ppb. The full-time target remains open.

## Interior anchors

Use the physical operator $A$ and displacements $D_q,D_a$ of R3181. At $s_j$ use
$$
 X_j=P(s_j)+(1-j/32)D_q+(j/32)D_a+A Z_j ,
$$
taking entries of the field array $Z$ from the archive below as exact dyadics. These clocks run in the opposite order to R3181. Use its $P$ with the true rational argument. In particular the archive field at $s_0$ vanishes.

[Source positions](https://github.com/Rogerhu12/math-research-public/actions/runs/49066822669), artifact 16671002464. ZIP, report and array SHA-256

    7cf61063cbc01a68ec23a2e756210a09ea0bf6a2c2eef4b52ab034607142ebdb
    d174fc704fd302de6e9ead2a808e97b1fde045372f76a53e597e49fde82ec26e
    12946ffc1294156e06ac66648b03882622a55a7e0e0a5d9a498b57d0deea35fd

On two independent sets of 2420294 labels the numerical prices in ppb are below $.008522,.009529$ for $j=1,2$ respectively. At $j=3$ both numerical prices exceed $.01268$. No later row is used here.

## Join to the actual moving exterior

For each $f=s_j\pm2^{-21}$ set $U=U(f)$ from R3358 and $X=X_j$. On the entire segment from $f$ to $s_j$ take
$$
 v=\frac{t-f}{s_j-f},\qquad z=v(1-v),\qquad
 F(t)=\frac{(1-v)U+v X}{\sqrt{1-16\cdot10^{-9}z}}.
$$
These four connections avoid all previously used supports, including the original knots on either side. They change no labels. Each has the precise prescribed endpoint at either end, so both new positions and the original twenty-four occur on one motion. The long interval of R3233 retains its actual marked decrease above $.04860$.

In $U$ evaluate the normalized rational displacement of $Y_R$ on piece 13 and the R3358 polynomial in the cosine cardinal basis at the exact exterior time. The $17$ by $23496$ array on this piece has SHA-256 matching both charts in the R3314 jet test

    5efc335c7ef67397134eb3a915412ef51dd4ee034d20057a1148f69bb8ac1bb5

## Signed tests over the entire material

The R3181 center test uses multiplier $10^{11}$ with both signs against $g'$. For $D=X-U$ subtract the full position coefficients first. The chart partition includes every displacement field of both endpoints. On each chart test
$$
 g'-31250000(dD)^T dD>0 .
$$
Keep the spatial conversion, tail and integer rounding of R2698 and the $2\cdot10^{-5}$ reserve. This single multiplier passed everywhere. No alternative test in the verifier was needed.

For the unscaled chord use R2778 with the two cosine coefficients of the position jets. The position and difference arrays have component masses below 300. Test both signs at $3.02378$ over the whole clock with the usual $6\cdot10^{-6}$ reserve. The table takes the worse of the two exterior times in every entry. It lists lower bounds on the center margin, stretch and signed curvature margin, followed by upper bounds on the position, regular differential and Hessian of $D$. Restore the disk scalings, combining differential columns in quadrature and counting the mixed Hessian entry twice.

$j$ | Chart | Cells | Center margin | Stretch | Curvature margin | Position | Differential | Hessian
---|---|---:|---:|---:|---:|---:|---:|---:
1 | Shoulder | 1378 | $.00009092$ | $.21787$ | $.00090981$ | $.000003618$ | $.00007774$ | $.003061$
1 | Disk | 909 | $.03668$ | $.81765$ | $.42818$ | $.000000302$ | $.000006764$ | $.002780$
2 | Shoulder | 1378 | $.000008299$ | $.21784$ | $.00033760$ | $.000007427$ | $.00016808$ | $.006304$
2 | Disk | 909 | $.0029878$ | $.81765$ | $.42491$ | $.000000523$ | $.000006969$ | $.002821$

Add these changes to the R3314 comparison of $U$ with $P(f)$. The unscaled position change is below $.000398$, and the two regular differential changes are below $.00800,.00835$. The R2694 comparison stretches $.22777,.86250$ therefore give normal distances below $.0352$, leaving support slack above
$$
 .11476-.000398-.0352(1.987947+2\cdot.3308)>.020 .
$$
The unscaled chord has the required reach. Dilation by a factor at least one preserves the lower bound.

## Signed variance and accuracy intervals

For the centered chord write $G(F)=(dF)^TdF$ and $b=1-16\cdot10^{-9}z$. Then
$$
 b(G(F)-g')=(1-v)(G(U)-g')+v(G(X)-g')
       +z(16\cdot10^{-9}g'-G(D)).
$$
The signed test gives $0\le G(D)<32\cdot10^{-9}g'$. The last bracket thus costs at most $16$ ppb. On piece 13 the R3358 upper bound is $7.013$ ppb, including the disk. It follows that the whole chord costs at most
$$
 \frac{(1-v)7.013+.01v+16z}{1-16\cdot10^{-9}z}
 \le \frac{.01+(16+7.003)^2/64}{1-4\cdot10^{-9}}<8.28
$$
in ppb. No loss is added to the global upper bound.

At the two centers the R3173 chart bounds $2.5,11$ give reserves greater than $3.63\cdot10^{-7}$ and $3.31\cdot10^{-8}$ ppb respectively below $.01$. Indeed one divides the center margins by the respective chart bounds and multiplies by $.01$. Retaining the true center cost in the preceding estimate shows that the additional price is at most $24(1-v)$ ppb. This is below the stated reserves for $1-v\le 2^{-27},2^{-30}$ respectively, proving both intervals.

## Marked movement

The two center half-distances lie in $(.95026878278,.95026878279)$ and $(.94869155560,.94869155561)$. The forward speeds of decrease on the unscaled segments lie in $(.65042517,.69577336)$ and $(.65022593,.69537528)$ respectively. These follow from the horizontal cosine sums of the full maps by ball evaluation. As the unscaled half-distances are below one, the dilation derivative contributes absolute speed at most $8\cdot10^{-9}2^{21}(1-4\cdot10^{-9})^{-3/2}<.01678$. Thus even after the variance correction the same material marks move strictly closer on both full supports.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/7101aaedbff3f26f10c646acaf1732f86cdaac45), [run 49115454810](https://github.com/Rogerhu12/math-research-public/actions/runs/49115454810). Report SHA-256 in table order

    f5609488214057bc104fbbcce3a4d481b6e13ac617a0779305f3c8e6f586dbd2
    673c4f4151c6d2d7fc8b1d04e840cee1d908c7b184b072f049501154fbca520d
    6ff836082b5af8262a8f4c8357c99c1e79e5a92691a40ba39b807ed5d6a53c88
    2e4ff847d51125524075a41ce59331cfca4386e005f099de90a9940ffdbc87cc

The lower witness above $4.03$ ppb on piece 21 remains unchanged. This retains the whole-time drop in R3358 relative to the preceding R3354 level. The two additional prescribed maps are imposed here on the moving exterior only.
