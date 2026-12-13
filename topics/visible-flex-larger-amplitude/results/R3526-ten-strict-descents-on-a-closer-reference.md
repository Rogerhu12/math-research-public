# R3526. Less change of the initial B sphere for the two late maps

Repeat R3506, now with the smaller reference price $\beta=1/39.2$ ppb. The fixed initial sphere in this result differs from both B and R3506's sphere. Use rows 0,1,2 of Z from 16698317823 in [49162990620](https://github.com/Rogerhu12/math-research-public/actions/runs/49162990620), part zero, reference weight $.422$. Use the two high fields z of [49168983817](https://github.com/Rogerhu12/math-research-public/actions/runs/49168983817), artifacts 16699462339 and 16699124138. Keep R3506's bases, scaling, grading, exact stored numbers and clocks. Both high archives contain the identical Z in sol.

Use the integer tests in R3506. On the same cells [49171373807](https://github.com/Rogerhu12/math-research-public/actions/runs/49171373807) gives margins $>.00002677,.36367$ at multiplier $39200000000$ between the initial metrics. The four late comparisons against the new metric at multiplier $100100000000$ in [49171373555](https://github.com/Rogerhu12/math-research-public/actions/runs/49171373555) give margins above $.00000636,.000961,.00000359,.000703$. Thus both late poses again pass on the entire sphere.

For [49171879862](https://github.com/Rogerhu12/math-research-public/actions/runs/49171879862) the R3506 reach table applies with the same cell counts and stretch bounds. Replace the two-sign margin column by
$$
 .00000705,\quad .006817,\quad .0000411,\quad .000811,\quad .00000772,\quad .001686.
$$
These are all lower roundings. The position and regular derivative changes obey R3506's same bounds, so the support test, joining construction, $D'_0$, reach and both displacement guarantees persist.

Take the first six levels through $Y_R$ in R3506, then $Y_*,Y_{**},W,W_4$ from R3398. The five early comparisons work as in R3506. Each subsequent original gap exceeds $.05577$ using R3398, in particular $.625-.54547573$ at the last step. They each retain more than $.00474$ ppb after transfer. The new joins are below $.085$ and the old ranges are preserved.

Finally take R3514 with the same replacements and joins. The unsigned transfer alone at R3199's rational $X_4$ witness only gives $.508776$ as a lower bound for the preceding level by 49172444172. Use the **signed** change instead. Run [49172849453](https://github.com/Rogerhu12/math-research-public/actions/runs/49172849453) adds the exact initial row before forming the reference Gram. With R3514's directed point calculation and multiplier zero, the $X_4$ witness now costs between $.51592733359$ and $.51592733360$. At the R3514 witness use its original multiplier and evaluate the new initial jet at $T(r,q)$ before pulling it back. This gives the lower bound below. Thus the final whole-sphere, whole-time peak satisfies
$$
 .49694156465<M'<\frac{.486563+\beta}{1-10^{-9}\beta}<.512074
$$
in ppb. The tenth strict decrease exceeds $.003853$ ppb. No transfer of the other eighteen prescribed accuracies is presumed.

SHA-256 of the input arrays, initial and late Gram tests, six geometric reports and signed point check

    065bdc01d77b1b1a543283b04a0f1b583adea5709a68f2de173db04d2564ef4a
    b7a6e522fc769bb8e65d3cf23596a1a482e564f3af13a0940b72996a273b916e
    fb2f034c050db9951f20d535f75598491cbbcae7710df16cee836d15ae5fe88b
    6e8e9e4b8a7f1cba53100c176b6ab1831a5e51e66816d54362f9ad744e8c4975
    c092b066a49945c89a7c853396fc4a1f27f4258628f897e12c550d5b796662a9
    0495dfe983524c97f9c1d2bd8c1f8b26a4c716f19b4c5a4c0fc562f7c806e585
    ce90da2eaaa15853da9a7a7828e32e102929af4eddbf9368f97365a2aa9a88fe
    4b70d8e74555b1dfc626d83aa310c5a280bd44b7aada2f7b7c957f3fae6b80ba
    0759cc0b73acb5f5d303039331bce9896fedcc246b17a7109fb7db3dc1256dcb
    5a8f13de3981dd4a2f18935496528755693392d68350c8d642e5aab0df4bfe18
    3b720d4b314307de99b88f8e32207418731cb0202c59aba8e4e933a89e255557
    bbc5fb926d9e7f9c073506bbe8010c54b99cf1ccd4d039f2bd8c5516918f9ed3
    0cbc79f05d6e22eaf56750b6f532170ff33e73bc2d491204f774a66a0ba0ccf5
    60864782357d2ed797fdd3d02648843a1e6a1d729e07d537c2e0de6bb2db3146
    e2aa18026573d0e547976396dda42acdc3145df2904fc67e72eeafe7e484d905
    fc686966dbc3e98c3ecede164854db54c85c0115e9609dd04d67bad485db40f5
