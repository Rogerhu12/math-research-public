# R3341. The first extension before the old .622 anchor

Write $q=.622,a=.697$ and $h=f+3\cdot2^{-26}$ with $f=.6202420914115258$, using exact binary64 inputs. On R3301 with the later exterior and chord improvements change only $[f,q]$. Now $[h,.6296171888430071]$ has R2698 price below $.01$ ppb on all labels. The marked half-distance decreases on this interval by more than $.00630959$. Keep every prescribed position and accurate neighborhood, the right accurate interval, the R3082 amplitude inequalities, the endpoint maps, reach $>.3307$ and continuous dependence into spatial $C^2$.

Use the R3261 positions $X_0,X_1,X_2$ at $q+(a-q)j/32$ for $j=0,1,2$, with $X_0$ the prescribed map at $q$. At $x=(q-t)/(q-h)$ use
$$
 X_0+\sum_{k=1}^6 x^k\left(\sum_{i=0}^2 W_{0,k-1,i} X_i+A Z_{0,k-1}\right)
$$
with $A$ as in R3261. Take only the first block of [run 49202649253](https://github.com/Rogerhu12/math-research-public/actions/runs/49202649253), artifact 16714888178. It clips residual eigenvalues for an extrapolated tangent and follows this with five increasing-order solves. On two held grids of 3385607 labels the first segment costs below $.009466$ and $.009356$ ppb. The next five do not all pass. ZIP, report and array SHA-256

    b293662e69ed83db9c7a5ada52111e807deaec9efda6bee4bbbe3c55ab7108c7
    66a5c89c53cdc4f7345e075b190c3f17b9d7219cde6d46fd5ebeac53fe64a318
    f95da6acab90a6518895e31e55ef76c71e2958003e5a6239ff675e8c3dc861d3

[Whole segment](https://github.com/Rogerhu12/math-research-public/actions/runs/49210688488). Use R3293's tests on 1278 shoulder and 834 disk cells. For Gram margin, regular stretch, signed margin the lower bounds are $.00000396,.21711,.00089215$ and $.06628,.70740,.42512$. Split into eight equal subsegments and compare to $P$ at $q-(a-q)3x/128$ rounded to binary64 at the respective midpoints. Position and regular differential errors are below $.000148,.000913$ and $.000104,.002679$, giving normal distance below $.0043$ by R3157. R2694 applies as in R3293. The six Bernstein coefficients of the marked derivative in $x$ lie in $(.00118370298,.00118409429)$. Combine marked half-distance above $.95303060423$ at $h$ with R3301's upper bound $.94672101208$.

[Left connection](https://github.com/Rogerhu12/math-research-public/actions/runs/49210688402). Use the unscaled chord between $L(f)$ on piece 12 and the new accurate map at $h$. Here $L$ includes $W$ and the full degree-eight R3362 paired differences. On 1378 shoulder and 909 disk cells R3257 gives variances below $.040,.010$ and prices at $f$ below $.240,.070$ respectively in ppb. Thus the price is below $.240$ even on this connection, since at fraction $v$ from $f$ it is at most
$$
 .240(1-v)+.010v+.040v(1-v).
$$
The regular stretches and signed margins of the chord exceed $.21791,.00036833$ and $.81765,.43390$. Position and regular differential differences across it are below $.000000593,.00001889$. R3257's support comparison applies. The marked decrease rate exceeds $1.08800$.

SHA-256 for the arc and the chord, shoulder before disk

    67f8fff021d0188b5905c3f0d504ccabca7e5d688bc7570de7613cbd91a97d27
    28f01231fb3757206633d0915aadd5393640f6034d30ebfe7c64fe2095eaddba
    6eef511e4b2682223bbd39d865ae0e18afd08d3ab140690e25eac4b4bfe7c597
    72e5115190f8108a150dc445efd9d18a304946331228561bc5e8332a5c18a98d
