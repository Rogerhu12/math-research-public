# R3728. Directional pricing of the actual central high field

On R3524 arc 36 the price is below $.9711$ ppb. In [49225179174](https://github.com/Rogerhu12/math-research-public/actions/runs/49225179174) repeat R3724 for even and odd strips with its local angular high bounds $a,b$ **before** combining by quadrature. Use the pressure column bounds $d,e$ also separately with $.00001$ added to each, taking both pressure times. Keep R3724's low estimate.

For each space rectangle take the 221 Lobatto matrices
$$
 L=G_{\rm node}-(h_G+10^{-6})I
$$
using R3600 notation. They exceed $.019 I$ by the checked $s-h_G>.02$. The true $G$ dominates $.998$ times a convex average of these $L$. Indeed tensor linear interpolation in both cosine phases costs at most $h_G$ by R3600. Allow a further $.000035 I$ for all errors by R3664 and R3724, which is below $.002L$. This includes $10^{-5}$ alias, $.00001$ Hessian arithmetic and $30\cdot2\cdot10^{-7}$ for sample errors.

Take entrywise maxima $P,Q,R$ of the diagonal entries and the absolute off diagonal of $L^{-1}$, and set
$$
 N(x,y)^2=Px^2+Qy^2+2Rxy.
$$
A matrix with columns of norms at most $x,y$ has squared action on $v$ at most $N(x,y)^2 v^tLv$ for every $L$, by duality on scalar projections. Thus add at most
$$
 (2N(a,b)N(d,e)+10^{-8})/.998
$$
to the low price in B units. The additive allowance covers final arithmetic, since each determinant exceeds $10^{-5}$ on entries below three with fewer than 100 roundings per path, and the recorded unscaled addition is below $.18813$. The combined estimates **before** division of the added part by $.998$ are below $.52556,.51913$. Divide the entire sums by $.998$, add $.444445$, and apply R3580.

SHA-256

    8a55d315c5a95c63fb34c2e345fabc411fbe132b9951f51086e44aa6ae60e784
    a38f0ba45064fbd765838ba7c505ddebe0307d89c75959f2517b026d8e492021
