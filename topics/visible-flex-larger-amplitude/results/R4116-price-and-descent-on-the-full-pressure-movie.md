# R4116. Price and descent on the full pressure movie

Use R3732 with the fixed pressure initial metric, the same materials and the same full time including the two frozen connections. Let $X$ be its final map. Then its true maximum in ppb satisfies
$$
 .43526<M_X<.494 .
$$
The lower bound is R3956. For the upper bound partition the moving pieces as follows.

Pieces | Upper bound | Source
---|---:|---
19 | .39 | R3968
20,33,34,38 | .474, .494, .308, .482 | R4028
35 | .412 non-strict | R3984
36 | .493846 | R4195 with R3732
37 | .367014 | R4199
42 | .487792 | R3976
61 | .371001 | R4084
Other 52 | .424271 | R3984

In the R3984 row for 35, the newly priced strips are below $.39551$ and all other pressure strips have recorded values at most $.412$. On 36 take $.430108$ from R4195 before the patch. Its additional price is below $8.158/128$ in B units, with R3580's factor $1/(1-2.2\cdot10^{-9})$. At the endpoint it costs zero. For endpoint prices $A,B$ and chord fraction $p$, use the differential chord identity with the R3700 quarter-variance bound $Q$ to get
$$
 (1-p)A+pB+4Qp(1-p).
$$
With R3580, take $Q=.006377,.011677$ respectively. At the first chord use $.412,.430108$, giving below $.43066$ by completing the square. At the second use $.367014,.482$, giving below $.482$ since their difference exceeds $4Q$. This covers all clocks.

Consequently R3848's comparison $E(s)>E(t)$ extends to $0\le s<t\le1$ with $s\le.887$ for R3732's pressure parameter. Indeed $2.00793-1.549s-.176s^2>.494$ there. This sharper estimate holds on the already specified motion and adds no physical refinement level.
