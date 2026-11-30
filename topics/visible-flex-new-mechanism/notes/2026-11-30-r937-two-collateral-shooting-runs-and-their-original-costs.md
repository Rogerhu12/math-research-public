# Two additional R937 shooting runs triggered by the shared source edit

The retimed shooting publication changed an existing R937 shooting module. Two earlier R937 workflows also watched that path and consequently executed again. These are real additional computations on the earlier eight-angle material. Their outputs and processing times belong to those executions. The retimed shooting experiment has its own nine accepted Cartesian steps.

| Published execution | Job | Original elapsed nanoseconds | Work recorded in the completed summary |
| --- | ---: | ---: | --- |
| Full-circle two-route shooting, `46413428346` | 141829943893 | 9,017,730,882 | Three levels. Route-pair right-hand-side evaluations were (8326, 3541), (9871, 3755) and (11648, 4301). |
| Two-ended frame equations, `46413428473` | 141829944424 | 77,534,674,338 | Three levels. Both residual and Jacobian evaluation counts were respectively 23, 24 and 24 per level. All six trial scales at each level were replayed. |

The single-ended run completed at 11:54:09 UTC on 2026-11-30. On the finest two routes the reported endpoint discrepancies were approximately 0.59708753 and 0.59643363. Its finite fit was accepted and whole-shell verification was false. The artifact `15374343423` has 900,310 bytes, SHA-256 `b6cf76b8a962d20696899e0a1b0f25137624e80bedc82e252834d6d569719ea7`. The stored scientific summary SHA-256 is `bba2a526429bc653db8bb6b61405264626957eb57c0095e3b3917a62b7f75604`.

The two-ended run completed at 11:55:12 UTC. The frame-equation fits reduced their finite objectives at all three levels. The physical curvature and normal-ball checks rejected every trial across the 18 tested scales. The artifact `15375442489` has 552,228 bytes, SHA-256 `d0059acd0a2d53903bf6e8a3c7affc557561901b979fad684a8f36d0321fef94`. Its scientific summary SHA-256 is `5ad765a7ddc5ba82d322ddb25112ce0d3f2602da26a21b5a3ff77f7295415841`.

The read-only step in run `46414869388` printed the elapsed times and original counters from the two completed archives. It did not execute either shooting solver. Both additional runs had the published head `49072475f627bf85f65c795e1fd42ca572b12a88`.
