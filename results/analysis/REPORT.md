# Results

Every analysis read so far, in the order of `runs.yaml`, with each hypothesis's verdict and the p it was decided on (after Holm for H1, H2, H4 and H5). Each analysis is read on its own and none is pooled; the study's test is the primary one. A development analysis is descriptive only. H8 is Run D's test and H9 Run C's, each read in its own analysis, where H1 to H7 are descriptive.

| Analysis | Role | Read by | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 | H9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [petclinic-just-solve-202608100006](petclinic-just-solve-202608100006/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | not supported (p 0.518) | supported (p 0.000999) | supported (p 0.008) | reversed (p 1.000) | unresolved (p 0.075) | unresolved (p 0.465) | – | – |
| [petclinic-impact_gated-202609010045](petclinic-impact_gated-202609010045/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | not supported (p 1.000) | reversed (p 1.000) | not supported (p 1.000) | reversed (p 1.000) | supported (p 0.000999) | not supported (p 1.000) | – | – |
| [petclinic-impact_gated-202609031757](petclinic-impact_gated-202609031757/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | supported (p 0.004) | supported (p 0.008) | supported (p 0.004) | not supported (p 0.328) | supported (p 0.002) | unresolved (p 0.145) | – | – |
| [petclinic-cohesion-prompt-202609160027](petclinic-cohesion-prompt-202609160027/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | supported (p 0.004) | supported (p 0.009) | not supported (p 1.000) | reversed (p 1.000) | supported (p 0.041) | not supported (p 1.000) | – | – |
| [petclinic-reviewed-202609290948](petclinic-reviewed-202609290948/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | not supported (p 0.282) | supported (p 0.000999) | not supported (p 0.060) | reversed (p 1.000) | not supported (p 1.000) | unresolved (p 0.455) | – | – |
| [petclinic-just-solve-202608011310](petclinic-just-solve-202608011310/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | supported (p 0.004) | supported (p 0.000999) | not supported (p 1.000) | reversed (p 1.000) | unresolved (p 0.212) | unresolved (p 0.377) | – | – |
| [petclinic-just-solve-full-202608102319](petclinic-just-solve-full-202608102319/REPORT.md) | secondary | steps 03 to 08 | not supported (p 1.000) | supported (p 0.004) | supported (p 0.000999) | supported (p 0.004) | reversed (p 1.000) | supported (p 0.000999) | unresolved (p 0.423) | – | – |
| [petclinic-just-solve-202608081920](petclinic-just-solve-202608081920/REPORT.md) | secondary | steps 03 to 08 | descriptive only (p 0.739) | descriptive only (p 0.739) | descriptive only (p 0.000999) | descriptive only (p 0.739) | descriptive only (p 1.000) | descriptive only (p 0.113) | descriptive only (p 0.744) | – | – |
| [pilot](pilot/REPORT.md) | development | steps 03 to 08 | descriptive only (p 1.000) | descriptive only (p 0.004) | descriptive only (p 0.001) | descriptive only | descriptive only (p 1.000) | descriptive only (p 3.06e-06) | descriptive only (p 0.349) | – | – |
| [open-source-development](open-source-development/REPORT.md) | development | steps 03 to 08 | descriptive only | descriptive only (p 0.010) | descriptive only (p 0.005) | descriptive only (p 1.000) | descriptive only | descriptive only (p 0.033) | descriptive only (p 0.002) | – | – |

## The main figure of each hypothesis

One figure a hypothesis, with its interval (95%; H6 and H7 90%, against the margin 1.25): the cluster bootstrap's where the test is decided on it, Wald where there is one chain an arm or on a history. A dash: the analysis cannot give it (a history has no arm contrast on the same problems), or it could not be fitted. A ratio is function arm / methods arm unless it says otherwise. The figure does not decide by itself: each hypothesis has more than one part and its conditions, which the analysis's own report gives.

| Analysis | H1 forced | H2 core | H2 arms | H3 rise | H4 come back to | H4 files | H5 links | H6 shape | H7 spread | H8 open | H9 bound |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [petclinic-just-solve-202608100006](petclinic-just-solve-202608100006/REPORT.md) | 0.394 [0.283, 0.548] | 10.886 [9.066, 14.080] | 0.663 [0.360, 1.050] | 0.015 [0.011, 0.019] | 0.069 [0.051, 0.086] | 0.562 [0.509, 0.628] | 1.198 [1.086, 1.354] | 1.004 [0.721, 1.290] (s1_long) | 1.230 [0.900, 1.679] | – | – |
| [petclinic-impact_gated-202609010045](petclinic-impact_gated-202609010045/REPORT.md) | 0.234 [0.137, 0.353] | 12.113 [4.641, 35.710] | 1.083 [0.735, 1.826] | -0.014 [-0.018, -0.011] | 0.623 [0.443, 0.903] | 0.976 [0.746, 1.387] | 1.222 [1.108, 1.347] | 0.669 [0.574, 0.761] (s4_cognitive) | 2.736 [2.104, 3.557] | – | – |
| [petclinic-impact_gated-202609031757](petclinic-impact_gated-202609031757/REPORT.md) | 0.322 [0.250, 0.415] | 10.397 [8.230, 13.519] | 0.281 [0.178, 0.405] | 0.010 [0.004, 0.015] | 0.090 [0.060, 0.131] | 0.620 [0.565, 0.681] | 0.802 [0.732, 0.876] | 0.690 [0.554, 0.858] (s1_long) | 1.071 [0.842, 1.362] | – | – |
| [petclinic-cohesion-prompt-202609160027](petclinic-cohesion-prompt-202609160027/REPORT.md) | 0.459 [0.341, 0.583] | 22.424 [16.687, 30.178] | 0.385 [0.225, 0.658] | 0.005 [0.001, 0.007] | 0.394 [0.277, 0.588] | 0.830 [0.764, 0.907] | 1.186 [1.109, 1.261] | 1.118 [1.038, 1.192] (c_gini) | 2.274 [1.889, 2.812] | – | – |
| [petclinic-reviewed-202609290948](petclinic-reviewed-202609290948/REPORT.md) | 0.527 [0.371, 0.714] | 20.439 [15.144, 31.931] | 0.241 [0.158, 0.347] | 0.011 [0.005, 0.017] | 0.190 [0.126, 0.273] | 0.673 [0.591, 0.766] | 1.116 [1.035, 1.209] | 2.265 [1.481, 3.235] (s1_long) | 1.231 [0.989, 1.568] | – | – |
| [petclinic-just-solve-202608011310](petclinic-just-solve-202608011310/REPORT.md) | 0.062 [0.009, 0.137] | 53.493 [42.532, 71.425] | 0.228 [0.074, 0.615] | 0.027 [0.018, 0.035] | 0.102 [0.051, 0.186] | 0.644 [0.596, 0.718] | 1.144 [1.059, 1.244] | 0.937 [0.731, 1.588] (m_cyclomatic) | 1.129 [0.663, 1.925] | – | – |
| [petclinic-just-solve-full-202608102319](petclinic-just-solve-full-202608102319/REPORT.md) | 0.309 [0.222, 0.406] | 14.006 [11.400, 17.422] | 0.355 [0.219, 0.538] | 0.023 [0.020, 0.025] | 0.096 [0.056, 0.149] | 0.605 [0.537, 0.684] | 1.288 [1.138, 1.454] | 0.659 [0.519, 0.836] (s1_long) | 1.207 [0.899, 1.620] | – | – |
| [petclinic-just-solve-202608081920](petclinic-just-solve-202608081920/REPORT.md) | 0.649 [0.360, 1.091] | 8.109 [7.105, 8.884] | 0.200 [0.065, 0.232] | 0.009 [0.006, 0.014] | 0.092 [0.047, 0.190] | 0.679 [0.635, 0.705] | 1.397 [1.335, 1.411] | 0.817 [0.328, 1.456] (s4_cognitive) | 1.259 [0.662, 2.394] | – | – |
| [pilot](pilot/REPORT.md) | 0.247 [0.093, 0.654] | 18.156 [12.455, 26.465] | 0.106 [0.026, 0.425] | 0.015 [0.007, 0.022] | 0.162 [0.098, 0.268] | 0.603 [0.489, 0.743] | 1.047 [0.909, 1.205] | 0.349 [0.219, 0.555] (m_cyclomatic) | 1.026 [0.445, 2.365] | – | – |
| [open-source-development](open-source-development/REPORT.md) | – | 2.933 [2.578, 3.193] | – | 0.511 [0.375, 0.734] | 0.075 [0.027, 0.210] | – | – | 1.096 [0.976, 1.232] (s4_cognitive) | 0.845 [0.673, 1.061] | – | – |

- **H1 forced:** placements forced at the class a checkpoint, function arm / methods arm, half-way through the stream (below 1)
- **H2 core:** later uses of a core value / of a periphery value, at the class, in the methods arm (above 1)
- **H2 arms:** later uses of a core value at the method, function arm / methods arm (below 1)
- **H3 rise:** the slope of an addition's bystanders on the checkpoint index, in the methods arm (above 0; a slope, not a ratio)
- **H4 come back to:** later intrusion at the class, function arm / methods arm (below 1)
- **H4 files:** how well-trodden the files gone back into are, function arm / methods arm (below 1)
- **H5 links:** weighed links per unit of logic, function arm / methods arm, half-way through the stream (below 1)
- **H6 shape:** of the shape measures tested, the one whose ratio of later intrusion is highest (each to be shown below 1.25)
- **H7 spread:** classes a change goes into beyond the first, forced change / unforced (to be shown below 1.25)
- **H8 open:** Run D only: later intrusion at the class, nothing private / encapsulated (below 1)
- **H9 bound:** Run C only: bindings a run, the other arm less the no-injection control, in log(1 + bindings) (below 0; a difference, not a ratio)

## Still to come

- **What exists today** (steps 03 to 08): not analysed yet: open-source-human, open-source-human-confirm, open-source-agent-within, open-source-agent-against-human
- **Run B** (step09_run_b.sh): not analysed yet: ui-primary, ui-angular, ui-tanstack
- **Run C** (step10_run_c.sh): not in `runs.yaml` yet; added by a dated amendment before any of its backend Java is read
- **Run D** (step11_run_d.sh): not in `runs.yaml` yet; added by a dated amendment before any of its backend Java is read
