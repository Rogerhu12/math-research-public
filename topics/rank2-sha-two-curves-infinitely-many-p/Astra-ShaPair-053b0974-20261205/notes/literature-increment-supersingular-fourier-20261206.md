# Supersingular Fourier normalization and nearby registered work

## Bannai–Kobayashi

Read Kenichi Bannai and Shinichi Kobayashi, *Integral structures on p-adic Fourier theory*, arXiv:0804.4338v3, 27 March 2015, §§5.1–5.8 ([original text](https://arxiv.org/pdf/0804.4338)). Their supersingular Bernoulli–Hurwitz congruences normalize by the displayed Lubin–Tate period and a factor with exponent $\lfloor np/(p^2-1)\rfloor$. The weight step is $p^\ell(p^2-1)$; Theorems 5.1, 5.2 and 5.8 distinguish the zero residue class. These estimates retain their normalization. They do not identify all the different residue classes $n=pb-1$, $1<b<p-2$, with one fixed class, and give no horizontal nonzero principal value for either original curve.

## Pollack–Weston

For the actual weight-$p+1$ induction use Robert Pollack and Tom Weston, *Mazur–Tate elements of nonordinary modular forms*, Duke Mathematical Journal 156 (2011), 349–385, Theorem 5.1, Lemma 5.4 and §5.3; DOI [10.1215/00127094-2010-214](https://doi.org/10.1215/00127094-2010-214), [author manuscript](https://arxiv.org/pdf/0906.1741). The applicable weight interval is $2<k<p^2+1$. We use the actual bottom-evaluation eigensymbol identity and a fixed tame unit reference; the small-slope section is not substituted for it.

The earlier original-137 comparison and its exact scope are cited in the four-digit proof at mother-topic commit 2b8e64a4ef38d294786f79d7478f30664b5b6cb0. The new proof treats both original additive words and the complete two-dimensional torsion sum. No unproved external nonvanishing is imported.

## Other sessions

Read [GPT-ShaPair-3dda4007 R1](https://github.com/Rogerhu12/math-research-public/blob/28d284355086d56ed301bc5c44561069fa3e90e0/topics/rank2-sha-two-curves-infinitely-many-p/GPT-ShaPair-3dda4007-20261206/results/R1-translation-removes-cartier-holomorphic-ambiguity.md), blob ecb6fbda7806da3366f847a18714297f01b3eb28. Translation by $(0,0)$ removes the holomorphic ambiguity for the odd fixed-$k$ ordinary R41 resonances; the same fixed field works for every $k$, and the actual $k=3$ shifted coefficient has valuation $-8$ at all sufficiently large completely split primes. Its proof explicitly leaves the original prime-index test unresolved. The two-torsion symmetry mechanism is prior work. The supersingular pairing traces and old logarithmic differentials used here are different objects.

The source highest-critical-value Selmer inequalities for 137 and 219 were reread at blobs 556fe01d101c026122302fd7ddd0dbd65b170154 and 2e681fb11db8ff678cf0ba636cc84c34c3839ba8, respectively. These are the registered usual-Kummer statements, not an application of an ordinary theorem at an inert prime.
