# Changing the Enneper cap by moving the centers that determine its physical surface

The prescribed disk has radius $q=43/40$. Its material boundary, angle clock and two derivatives stay fixed as free centers move. The aim is to pay time-dependent hard chords and the stronger three-position restrictions with a changed initial intrinsic metric. The initial free geometry is evaluated anew for each accepted iterate.

## Differentiating the physical zero

For a finite inside center set $a_i$ and working radius $R$, define

$$
H(x)=\min_{\mu\ge0,\,\sum\mu=1}\left(|x-\bar a|^2+\tfrac12\sum_i\mu_i|a_i-\bar a|^2-R^2\right),\qquad \bar a=\sum_i\mu_i a_i.
$$

In a cell with a unique feasible minimizing representation the exact active-center and space derivatives are
$$
\delta_a H=\sum_i\mu_i (a_i+\bar a-2x)\cdot\delta a_i,\qquad \nabla_x H=2(x-\bar a).
$$
Each registered point lies on the ray $x=x_0+bn_0$. With $H(x)=0$ and $n_0\cdot\nabla_xH\ne0$, its change is $\delta x=-n_0\delta_aH/(n_0\cdot\nabla_xH)$. The nearest-point oracle returns the minimizing four-site probabilities and evaluates the full zero after each move.

The cap path graph uses the weight $2r\arcsin(|x_i-x_j|/(2r))$ on sufficiently short edges. Its derivative with respect to the length is $(1-|x_i-x_j|^2/(4r^2))^{-1/2}$. A bottom-up accumulation on each actual shortest-path tree returns the summed endpoint load for all affected material pairs. Nonunique trees mark possible nonsmooth points. Actual geometry and routes are recomputed in the line search. The path lengths are conservative upper bounds on intrinsic distances only where the original closed surface has the required reach and the two stations are truly registered on it.

## Three-position cost

Write $C$ for one hard endpoint center and $A,B$ for the other two at terminal time. If the first two give world balls of radius $U,V$ for a free marker and its separation from $C$ must exceed $L$, any common world position requires, for every $0\le m\le1$,
$$
(L-|(1-m)A+mB-C|)_+^2\le (1-m)U^2+mV^2-m(1-m)|A-B|^2 .
$$
This follows by completing the square about $(1-m)A+mB$. The shape objective uses the positive squared excess on eight symmetry-related material triples, along with terminal hard-to-hard chords exceeding true routes. The registered lower bound used here comes from the initial Euclidean separation and the reach-implied short-chord estimate.

## Physical derivative check and six accepted moves

[First computation](https://github.com/Rogerhu12/math-research-public/actions/runs/47806636921) used 221 three-component spatial controls and 6748 work stations. At stepsize $3\times10^{-5}$ the two central differences were $-0.23155963$ and $-0.77234283$, compared with the derivatives $-0.23137921$ and $-0.77308160$. Six accepted physical changes decreased the objective from $0.04976660$ to $0.006174096$. The largest squared three-position excess fell from $0.23962101$ to $0.10125257$. This last value remains positive. The first computation ended with a missing Python import in the independent whole-cell geometry check after the six acceptances had been logged.

## Nine fully recomputed constrained steps

[Independent replay, constrained descent and complete physical fields](https://github.com/Rogerhu12/math-research-public/actions/runs/47811104614) restored the six accepted step sizes and reproduced their final objective within $2\times10^{-17}$. The recovered body had finite all-cell radius $0.47745820$ and diameter $4.33915729$. The independent 12474-station graph still had a largest squared three-position excess of $0.12047400$ with comparison radius $0.424$.

Nine new physical updates projected the candidate source displacement onto the active center-diameter and hard exterior-ball constraints. Every accepted move was repriced on the changed physical level. At comparison radius $0.435$, the work graph ended with largest squared excess $-0.00756837$. The independent graph retained one positive excess among the eight prescribed triples. Its largest value decreased from $0.29047334$ on the original body to $0.01508179$ on the new one. The other seven ended negative. The sampled hard-pair chord deficit on that graph was $-0.00539984$. The full finite body had one regular boundary component, $b_0=1$, $b_1=b_2=0$, numerical all-cell radius $0.45339394$ and diameter $4.34482597$, leaving a radius margin $0.01891134$. The run saved the accepted source arrays and registered positions in artifact 16056283481, SHA-256 `f4de75ea02c4ffb0f084e23de69ed68b8a868922cbeba20cf361805eacf266c9`. Only the specific numerical graph comparisons above were tested in this run.

## Changing the working radius and the required terminal phase

[Seven physically rebuilt working-radius bodies](https://github.com/Rogerhu12/math-research-public/actions/runs/47811169636) replace the full donor center set by $F-R'N$ for $R'=0.440$ to $0.465$, change the free population, recompute the complete finite skin and select a terminal phase from the two determinant branches of the hard-square Procrustes bound. Six bodies retained a positive numerical all-cell thickness margin. For $R'=0.465$ and unchanged free centers, the actual diameter was $4.19336620$ and the all-cell radius $0.43555259$. At the shorter qualifying phase $0.57606849$, the independent material graph still had squared three-position excess $0.35745939$. Lowering both $D$ and the terminal phase also shortened physical routes through the cap. The seven bodies are separate initial metrics. Their complete diagnostics are in artifact 16055522022, SHA-256 `5b00817d5e522ec1cd3e6fb9fc2c42af567f03763908490fa896cce60de6ccf6`.
