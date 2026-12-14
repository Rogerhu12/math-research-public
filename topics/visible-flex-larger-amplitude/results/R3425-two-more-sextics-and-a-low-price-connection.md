# R3425. Two more sextics and a low-price connection to the eleventh

In R3389 replace the path between $f=.6580798032162238$ and $h_9=.6590291991234782$ (binary64). The resulting path has R2698 price below $.66$ ppb on this replacement. From $h_{11}=.6580798255679656$ through R3345's $t_4$ it stays below $.146$ ppb and the marked half-distance decreases strictly by more than $.09588604$. The $.01$ ppb intervals of R3341 and R3337 with R3345, all prescribed positions and neighborhoods, initial metric, endpoint maps, spatial $C^2$ continuity, R3082 amplitudes and reach $>.3307$ persist. The upper and lower bounds R3381 and R3421 on the whole motion persist. No $.01$ claim is made yet on the added sextics.

[Position data](https://github.com/Rogerhu12/math-research-public/actions/runs/49199281868), artifact 16716293278. Use R3321 with rows 2 and 3 of the power array, respectively on the reverse intervals from $h_9$ to $h_{10}=.6587918364308012$ and then to $h_{11}$. Start each at the sum of the preceding unpatched increments from the common base. On row 2 add $(1-x)A$ in R3337's notation with $x$ the respective reverse fraction. Thus the corrected ninth endpoint is exact. No further changes are used here.

**Signed lower bounds.** In [run 49214163607](https://github.com/Rogerhu12/math-research-public/actions/runs/49214163607) apply R3321 on 1278 shoulder and 834 disk cells per sextic. On the shoulder 34 and 151 Gram tests have nonpositive margins. On the disk the counts are zero and two. The actual returned lower bounds are still useful. The signed node calculation subtracts the full interpolation and arithmetic charges even if an evaluated eigenvalue is negative. The sentinel $-10^{99}$ would be returned for any leaf violating the coefficient limit. All leaf margins exceed $-.68211$ on the shoulder and $-.39071$ on the disk. Hence by Bernstein averaging, for the two Grams in the testing frame,
$$
 g'\pm10^{11}(G-g')\succeq -m I,
 \qquad m=.68211,\ .39071
$$
respectively. On the shoulder $g'\succeq .22476^2 I$ as in R3305. On a positive disk cell with center $c$, the geometry test uses columns $((r/c)F_r,F_\phi/c)$ and the metric test uses $(F_r,F_\phi/c)$. Since $r/c\le2$, the geometry bound below gives $G\succeq(.70740/2)^2 I$. At the pole cell the two frames coincide. Thus $(1+10^{11})g'\succeq10^{11}G-m I$ implies $g'\succeq .12 I$ throughout the disk in the metric test frame. The relative prices in ppb are at most
$$
 .01(1+.68211/.22476^2)<.146,\qquad
 .01(1+.39071/.12)<.043 .
$$

Stretch and signed margin in the geometry test exceed $.21728,.00008388$ and $.70740,.37718$. Use the R3321 four-way comparison at local midpoints with $g$ affine through $.504119873046875,.5072860717773438,.51678466796875$ at the three successive ends. The position and regular differential changes are below $.000292,.001526$ on the shoulder and $.000116,.002662$ on the disk. R3157 and R2694 apply as in R3321. The reverse derivatives of marked half-distance lie in $(.00015862613,.00015862614)$ and $(.00047587839,.00047587840)$. At $h_{11}$ the value exceeds $.92763768236$, compared with the R3345 upper bound $.83175164$.

**Attachment.** Use R3389's quadratic formula from $L(f)$ to the eleventh endpoint with [field](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695483) 16721259960. The [endpoint test](https://github.com/Rogerhu12/math-research-public/actions/runs/49214164262) gives price below $.66$ ppb at $f$, position and differential changes across the bare chord below $.00001183,.00028672$, undilated decrease rate above $.27638$. In [run 49231159798](https://github.com/Rogerhu12/math-research-public/actions/runs/49231159798) the three R3369 controls on 1378 and 909 cells pass multiplier $2\cdot10^9$ with margins above $.009117$. Hence the actual price is at most
$$
 .66(1-v)+.146v+.5v(1-v)\le .66 .
$$
The field preserves the marked chord exactly. With $v(1-v)$ its position and differential charges are below $1.037\cdot10^{-9},5.964\cdot10^{-7}$. Stretch and signed margin exceed $.21759,.00018102$ and $.81765,.38079$. R3157's normal distance bound from the changes just given, combined with the comparison at $h_{11}$, is below $.010$ in either chart, preserving R2694 support slack.

SHA-256 of sextic ZIP, report, array, both-block reports in chart order, endpoint reports, field ZIP, report, array and the two final checks

    60b877d46f4deda5d3c5a4828ab0561b20bb751e7e474ad255722e92c5345db5
    7e626f0c4c87e39b1d3af535e8e1103e4c42d3dc6c6eafded02bb23ef0dd61d9
    30fd306368de3e955344f254e1dfd37c7b22cacfcc839dbfee957e99c9f4e3c5
    659e3c8864fd5f049546bebbef89f544fb4503dde976c26bae9100835e1e270c
    af0899d68af298a3b3ec08cde3648f7c49e3a211516d0c716a3776a9c15335a2
    d9f33baae85e9b6f0e7984b7b1a034dfb4178e64ff656bcd2bc9f76146f23e48
    339905d01387ed82f49e3b8ef79815da2f3d0775e518e550b7926c130b808018
    e19f68b4ded2fc7eea72594e9ec87c925cc6a3832cee6d980eab340c8cc97fc5
    f202a3124d45dc0bf9cab94a62ec976f59aa23f3f21acf718befd784b9e461d6
    2e489944ad07dfad3a16c60054972dca2ae2aac15279512f4005f4f031f43b73
    5c10475254eaa7b53bedf6ca2136bb88e76791ddf58a1fb7564700956d80a0b0
    cf44148e68d6f79c61def4b16ec910ebcb1100c901aa69106fc945bd78ae0f90
