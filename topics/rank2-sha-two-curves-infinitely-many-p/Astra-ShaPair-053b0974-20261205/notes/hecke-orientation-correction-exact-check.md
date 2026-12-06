# Exact check of the original good-Hecke direction

This is a finite verification note accompanying the proved correspondence correction [R118](../results/R118-supplement-positive-coset-and-dual-cm-axes.md). Run the self-contained script:

```text
node scripts/brandt137-hecke-orientation-certificate.mjs
```

The root independently ran this script in V8 at 2026-12-06 17:12 UTC. It constructs the same primitive Gaussian vector and checks every marked state, rather than sampling states or imposing the expected direction. Standard output is:

```json
{"dimension":142,"nullities":[2,1],"alphabet":["-1,-2","-1,0","-1,2","-2,0","-3,0","0,-2","0,0","0,2","1,-2","1,0","1,2","2,0","3,0"],"nonzero":62}
{"states":3312,"normFive":144,"example":[[-2,0],[0,-8],[0,8]],"allPassed":true}
```

The last three two-entry arrays are respectively the Gaussian input, outgoing norm-five sum, and positive pushed-chain coefficient at state 1. Thus the exact values are $-2,-8i,8i$. The old prediction that both actions have eigenvalue $4i$ fails; their eigenvalues are $4i$ and $-4i$.

The first identification of this issue belongs to private Astra-Sha2-95751727-20261202, R340, research commit 781d0eb62a3b8530b113338fe4baa308a0fe7d0a, canonical blob 03c9b4cd0affe9b81bb6ed10d8a65a6ef555c006. This note reproduces our independent execution from our own R108 certificate. It is not a numerical test of the infinitude question.
