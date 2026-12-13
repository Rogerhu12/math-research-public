# R3229. Crossing the first half of the gap from the short R3185 arc to the native break

Keep the R3225 motion outside the replacement below. The entire interval
$$
 [a,d+2^{-53}],\qquad a=.735,\quad d=(t_*+3/4)/2,\quad
 t_*=\operatorname{fl}_{64}(T),\quad T=a+(3/4-a)/32
$$
now passes $.01$ ppb on the R2698 metric $g'$ for every direction at every point. Here $d$ denotes the exact midpoint and $a$ is the stored binary64 input. Thus R3221 now gives one continuous accurate interval from $t_9-2^{-51}$ to $d+2^{-53}$. On it the decrease in marked half-distance is strict and exceeds $.04405$ by the R3217 lower bound $.91574727247$ at $t_9$. The opposite waist marks decrease in half-distance from above $.87674119866$ at $a$ to below $.87168917305$ at $d$. On $[0,1]$ the same motion is continuous in spatial $C^2$, has reach $>.3307>.1 D'_0$ and error below $8.572$ ppb on the moving exterior, or below $20.18$ ppb on the R3217 exterior. It retains both R3082 amplitude bounds, all twenty-four positive positions of R3205 in the sense specified there and all the accurate intervals of R3225. Accuracy throughout the remaining gaps is open.

## Position law

Let $P,A,c,b,h,h_2,D_i,z_1,z_2$ be as in R3153. For $t_*\le t\le d$ set
$$
 u=(t-t_*)/(d-t_*),\qquad r=T+(3/4-T)u/2,
 \qquad v=(r-a)/(b-a),\qquad p=v^3,
$$
$$
 w=h(v-p),\qquad w_2=h_2(v^2-p).
$$
For the new law use cardinal polynomials $L_j$ at $u=j/4$, $0\le j\le4$. Put
$$
 F(t)=P(t)-wD_c+(1+w-p)D_a+pD_b+
 A\left(wz_1+w_2 z_2+\sum_{j=0}^4 L_j(u)Z_{T+(3/4-T)j/8}\right).
$$
Use the exact keys of the archive and take binary64 values as dyadics. In particular $P(t)$ uses the true time, while the correction uses the unrounded affine parameter. The first archived field agrees exactly with the R3185 field at $T$. Use R3185 up to $t_*$ with no intervening relabeling or chord.

[Independent physical solves](https://github.com/Rogerhu12/math-research-public/commit/1083f74f7ee01c856cc1cb6bd2dbd403a656da2c), [run 49071973057](https://github.com/Rogerhu12/math-research-public/actions/runs/49071973057), artifact 16669927831. ZIP, report and NPZ SHA-256

    533a45e01eafbb7ac64635cb4ddba0cb1447af1d1224d1f6c1d14e94f26b115b
    40bb7817e057a10408d7a16e82aa8c5887d55c0ed66486db8f70f3d2dd6bb0ee
    2b82fec52a223388ab90b8e93c964f849e530a9575a9f3b2fd2acd17a45eb516

Use interval 1 with zero-based indices. On two held grids at phases $.317,.863$, each of 2420294 labels, the numerical Bernstein tests on eight equal subdivisions gave costs below $.009288$ ppb on this part. The other two candidate intervals in that run exceeded the budget in the same tests and are omitted. The two held reports have SHA-256

    9f13b2d5ef73d3c67300d47a1711c1b056f242096f8f6211931f934f55f3cd2b
    22fbdd4337d98315ec66cfc316a5534826128be4a6fe82f0340e76317e560e0b

## Bounds over the whole sphere

Use the R3201 signed test with the time correction converted exactly as a quartic. Interpolate the R2151 rational weights at $i/n$ with $n=16$ and enclose each true residual $f-DI_n(f/D)$ in Bernstein form over a positive lower bound on $D$. After the R3165 gains the resulting tangent error is below $\eta=5.54553\cdot10^{-16}$. For the metric controls take the complete Bernstein products and both signs at multiplier $M=100350000000$ with common midpoint subdivision, retaining the R2698 tail, rounding and interpolation costs and the $2\cdot10^{-5}$ reserve. Minimum signed margins exceeded $.0000013627,.00050697$ on 1278 shoulder and 834 disk cells respectively. Hence the true price satisfies
$$
 M^{-1}+2\sqrt{1+M^{-1}}\,\eta+\eta^2<9.966232\cdot10^{-12}.
$$

For the two-jet test use R3201 at degree $32$ on the true time interval. The summed rational remainder before native and spectral gains is below $10^{-45}$. Apply R3189's paired estimate to the ten displacement columns with their own time weights. The position and derivative masses are below $.778$ before radial scaling. With the same export and tail costs and the $6\cdot10^{-6}$ reserve, the two signs at $3.02378$ yield the following lower stretch and margin and upper position and differential changes from $P(t)$.

Chart | Cells | Stretch | Margin | Position | First differential column | Second differential column
---|---:|---:|---:|---:|---:|---:
Shoulder | 1234 | $.21581$ | $.0013873$ | $.00006956$ | $.00024544$ | $.00107754$
Disk | 812 | $.81765$ | $.25257$ | $.00010125$ | $.00097216$ | $.00261327$

The column bounds in quadrature are below $.00111,.00280$. By R2694 and R3157 the normal distances are below $.005$ using the stretches $.22777,.86250$ of the comparison surface. The remaining support slack exceeds $.11476-.000102-.005(1.987947+2\cdot .3308)>.101$. At the waist, Bernstein division of the derivative of the rational half-distance on eight equal subdivisions gives the forward speed of decrease in $(.64991896,.65633504)$.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/5defc0ccfeadfa5030f78cb248ab3e3113503b36), [run 49100658342](https://github.com/Rogerhu12/math-research-public/actions/runs/49100658342). Reports for Gram parts 0,1 on the shoulder and 2 on the disk, then geometry on each chart in part 3

    2f8f1f46e94ae0f7dc96b718b2503a92542770c355583fcbb02291a08c9a04fd
    687c42b1018401904ceb8a50fd16755bcd404953ec0d2ecc544379c59a9fdfb9
    ddbfa95fdca79d4bea997096a319c88fe2863e4b379fbea50683d451545b1a6b
    856c7b43da85c4f436c84b39611b8addf33bd0d4e06f17d4d9cd6cd9ea2fec16
    dd95b4251d7e5ac25b9b78fc115945535f82f053c3ccc01df195071efe4d237f

## Connection back to piece 17

Use the affine segment between $F(d)$ and the actual B map $Y_R(d+2^{-21})$ with the R3198 label change at $\rho=\min\{1,v/(1-2^{-32})\}$ for affine fraction $v$ towards $F(d)$. Resume R3225 at the end of this chord. Both interfaces are exact as labeled maps. The latter time remains to the left of the R3153 chords at $3/4$.

Use the R3173 subtraction with both rational bodies present. The direct test $g-H(dD)^TdD>0$ holds for $H=2\cdot10^9$, where $D$ is the endpoint difference and $g$ the original B metric. For the chord apply the R2778 cosine test to the actual six jets of $F(d)$ minus $(1-\cos\theta)/2$ times their signed difference from the other endpoint. The two arrays individually have scalar coefficient masses below 300. With the same charges the first three data entries are upper bounds and the last two are lower bounds, covering the whole chord.

Chart | Cells | Position | Differential | Hessian | Stretch | Signed margin
---|---:|---:|---:|---:|---:|---:
Shoulder | 1278 | $.000000616$ | $.000005741$ | $.0004720$ | $.21735$ | $.00079035$
Disk | 844 | $.000000138$ | $.000007710$ | $.004653$ | $.81765$ | $.25987$

Add these changes to R2798 within R3157 for the support proof. Use R3193 with a variance term at most $.501v(1-v)$ ppb. This gives a pretransport bound of $12.191$ ppb by R3166 and the full $20.18$ ppb bound by R3198. Use the R3205 bound on the difference of fractions. On $[d,d+2^{-53}]$ the labels have returned to the identity. Here the chord costs at most $200\cdot2^{-32}$ ppb on top of the true price at $d$ by R3181. Hence this additional interval also passes $.01$ ppb. The label change fixes both waist marks and the chord has forward speed of decrease in $(.65232071,.65232072)$ by ball evaluation.

[Attachment](https://github.com/Rogerhu12/math-research-public/commit/0dab2033eef680a6c8a5610f448cbdd272f30ead), [run 49100789978](https://github.com/Rogerhu12/math-research-public/actions/runs/49100789978). Reports in shoulder and disk order

    c49a75bccd61c2b3bfafb23a9eed0cef5fcc1433592cbb70d53cd3e8475b833c
    5bd8567ade3fc7f8f94c3a37f8421f850b2316e41664a63cacbe3196fcf07797

## On the moving exterior

Apply the R3221 construction. At time $d+2^{-53}$ the retained unscaled chord has reached
$$
 H=F(d)+2^{-32}(Y_R(f)-F(d)),\qquad f=d+2^{-21}.
$$
Keep precisely this part of the right chord and use the R3221 scaled connection from $H$ to $U(f)$ for its remaining part. The last table gives bounds $.000000616,.000007710,.004653$ on the changes from $Y_R(f)$, valid for $H$ by contraction. The R3314 allowance then gives bounds $.00001211,.004954$ on the first and second differential differences from $U(f)$. The new end map $H$ satisfies both signs at $3.02378$ on the entire sphere by the chord test. Thus the hypotheses for the R3221 version of R3314 hold. This keeps the entire extended interval with its actual marked speed on the same motion as the R3358 global price, the full tube and the lower witness on piece 21. All intervening joins at $t_*$ are omitted.

## Joint refinements

For the R3217 exterior all replacements lie on piece 17, where the B laws agree on the three R3178 levels. Use their respective labels on the new exterior chord. This leaves the two joint windows, the R3218 witness just beyond $2/3$ and both R3177 core witnesses unchanged. Thus both R3178 strict decreases and the additional R3218 global drop still apply, and the R3177 comparison applies to the union with $[a,d+2^{-53}]$ because every added point costs below $.01$ ppb on all levels. The independent R3197 chain also persists with all three drops since the witness near $5/8$ is unchanged.
