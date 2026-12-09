# Source56 actual pulls and precise theta literature interfaces

## Actual synchronization

Run [48214355116](https://github.com/Rogerhu12/math-research-public/actions/runs/48214355116), job147998259159, was triggered by fba3015a50ec44fee458db8a680df56be6981817. Root read its entire successful decoded log at 2026-12-09 02:40:23 UTC.

| Repository | Actual pulled/read commit | Pull and README check |
|---|---|---|
| math-research-public | fba3015a50ec44fee458db8a680df56be6981817 | 2026-12-09 02:36:48 UTC |
| math-research | e084a86b2b7bdc5ee5071378085b10ecc76c9645 | 2026-12-09 02:38:46 UTC |

Both clean checkouts used `git clone --filter=blob:none --sparse --single-branch --branch main --no-tags`, then literal `git pull --ff-only --no-stat --no-tags --quiet origin main`. Public root, topic and private root rule blobs remain b9484a599d60e395cafa7258690df32bca330fc2, 4efd0d91f756df1546b584bfcb5a0b57dd2a821b and f91824ac60d4bc6180e9920d249caacfde83f714. No rule diff needed reading. Next actual-pull deadlines: 03:36:48/03:38:46 UTC. API reads are not counted as pulls. Native pwd around02:33 UTC again did not execute because the environment was unavailable; small-text fallback retains fresh-parent reads, own-H lease and force:false.

## Exact published inputs

J. B. Tunnell, “A classical Diophantine problem and modular forms of weight 3/2,” Inventiones Mathematicae72(1983),323–334, [original scan](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf), main theorem(a),p.323 and the counting formula,p.325. Root retrieved both in the original indexed text. The theorem applies to every positive integer coefficient. The count for the form with32 minus half the count for the form with8 gives that coefficient; this direction is unconditional. R152 matches the present full old weight and boundary terms, beyond finite squareclass checks.

H. Darmon, M. Harris, V. Rotger and A. Venkatesh, “The Derived Hecke Algebra for Dihedral Weight One Forms,” Michigan Mathematical Journal72(2022),145–207, [published paper](https://www.math.mcgill.ca/darmon/pub/Articles/Research/79.DHRV/michigan.pdf), §1.5 and §2.1–2.2 were read directly. Theorem2.2 permits odd composite imaginary discriminant but requires −q square modulo that discriminant. For composite discriminant its equality is after pairing with the Shimura class. It uses the discriminant-q quaternion algebra and a traced theta product with one q-degeneracy.

For D=−219 the square condition says χ3(q)=−1, χ73(q)=+1, opposite to R151's current ray. R114 records the other original ray. Neither its availability nor the new Hamilton/discriminant2 norm convolution supplies the required identity with the exact trace and functional. The already registered R71 obstruction remains for any route first projecting to E1 and then mapping Hecke-equivariantly to the Eisenstein functional; it does not exclude a comparison of the unprojected joint object.

Robin Zhang, [arXiv:2301.00570v3](https://arxiv.org/html/2301.00570v3), states the general imaginary-dihedral result. The author's [publication list](https://www.ihes.fr/~rzhang/papers.html), read this round, still calls PartI a preprint. PartIII's separate publication does not change that status. No unpublished general theorem is used here as a black box; the full original test vectors and pairing still need an exact identification.

J. Coates, Z. Liang and R. Sujatha, [The Tate-Shafarevich group for elliptic curves with complex multiplication](https://arxiv.org/pdf/0901.3832), Proposition2.4(28), Theorem2.5,pp.6–7, were also read directly. Their interpolation has one displayed Euler correction; the main-conjecture argument is (1+p)(1+T)−1. R153 matches the complete original Mellin series and closed-cycle primitives to this precise convention. The characteristic-ideal identity does not select an extra absolute generator or prove the missing quadratic nonvanishing.
