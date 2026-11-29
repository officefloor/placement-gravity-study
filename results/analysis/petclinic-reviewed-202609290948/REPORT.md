# petclinic-reviewed-202609290948

Role: **secondary**. Chains: officefloor 10, spring 10.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | not supported | 0.282 |
| H3 | secondary | supported | 0.000999 |
| H4 | confirmatory | not supported | 0.060 |
| H5 | confirmatory | reversed | 1.000 |
| H6 | secondary | not supported | 1 |
| H7 | secondary | unresolved | 0.455 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 1)
- **Forced per checkpoint, function arm / methods arm: 0.527 [0.371, 0.714]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 3.593 [2.348, 6.210]** (one-sided p 1; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.387, spring 0.629; the methods arm's own rise over the stream 1.813 [0.730, 4.508]
- Reported, choice narrows at the class: 0.442 [0.225, 0.827] (n = 629; one-sided p 0.006; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.442 [0.280, 0.699]
- Reported, methods arm at the class: 629 rows, 0.596 forced, 1.366 alternatives a row; over the thirds, forced 0.527, 0.606, 0.650; alternatives 1.705, 1.351, 1.077
- Reported, function arm at the class: 230 rows, 1 forced, 0 alternatives a row; over the thirds, forced 1, 1, 1; alternatives 0, 0, 0
- Reported, the function arm's ratio at the class: not estimated (every placement forced); function arm / methods arm: 1.44e-09 [0, –]
- Reported, choice narrows at the method: 4.146 [3.229, 5.294] (n = 636; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 4.146 [3.122, 5.507]
- Reported, methods arm at the method: 636 rows, 0.256 forced, 9.855 alternatives a row; over the thirds, forced 0.310, 0.347, 0.158; alternatives 5.690, 8.461, 13.463
- Reported, function arm at the method: 317 rows, 0.208 forced, 9.199 alternatives a row; over the thirds, forced 0.211, 0.297, 0.153; alternatives 5.921, 8.407, 11.340
- Reported, the function arm's ratio at the method: 2.967 [1.786, 4.929]; function arm / methods arm: 1.121 [0.735, 1.709]
- Reported, at the method by type alone over the whole tree (as first built): 2.718 [2.098, 3.521]; methods on a host's control flow, per arm: officefloor 38.965, spring 50.234; by type over the whole tree: officefloor 39.625, spring 30.866; calls to a name the application declares that were followed by their receiver's type: 0.874 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.591; method values of no declared type left out of the match: 3

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (1397 of 3935 problem and host rows, both arms; 973 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 20.439 [15.144, 31.931]** (cluster bootstrap; Wald: 20.439 [18.001, 23.208])
- **At the method (its values): 24.208 [16.951, 44.445]** (cluster bootstrap; Wald: 24.208 [18.953, 30.922])
- **A core value come back to, function arm / methods arm, at the class: 0.199 [0.104, 0.363]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 550 (3198 uses), function arm 121 (91 uses))
- **A core value come back to, function arm / methods arm, at the method: 0.241 [0.158, 0.347]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 587 (2547 uses), function arm 280 (85 uses))
- Reported, the function arm: class 3.528 [2.817, 4.417]; method 3.709 [2.438, 5.644]
- Reported, officefloor, how bound uses are spread: at the class 157 uses of 97 fields, 0.465 to a chain's three most used, 0.408 to fields no checkpoint introduced; of 305 fields introduced, 48 used by later bound code (0.157); at the method 546 uses of 424 values, 0.161 to the three most used, 0.242 to values no checkpoint introduced; of 3567 introduced, 297 used later (0.083)
- Reported, spring, how bound uses are spread: at the class 666 uses of 167 fields, 0.521 to a chain's three most used, 0.661 to fields no checkpoint introduced; of 379 fields introduced, 91 used by later bound code (0.240); at the method 871 uses of 466 values, 0.364 to the three most used, 0.481 to values no checkpoint introduced; of 3021 introduced, 311 used later (0.103)
- Reported, officefloor, the sinew shape at the class: 48 places, 157 uses; effective number of values 1.772 (over the thirds 3.090, 2.272, 1.461); the most used value's share 0.832; changes repeating a combination already used there 0.221 of 122
  - most used values: `Owner` registrationDate 6; `Owner` registrationDate 5; `Owner` registrationDate 5; `Owner` registrationDate 5; `Owner` email 5
  - most used combinations: `Owner` {registrationDate} 5; `Owner` {registrationDate} 4; `Owner` {registrationDate} 4; `Owner` {registrationDate} 4; `Owner` {email, namesakeCount} 2
- Reported, officefloor, the sinew shape at the method: 218 places, 546 uses; effective number of values 1.889 (over the thirds 1.711, 1.673, 1.807); the most used value's share 0.678; changes repeating a combination already used there 0.132 of 326
  - most used values: `BuildOwner service` owner 8; `BuildOwner service` ownerRepository 4; `ValidateOwnerFields service` request 4; `ValidateOwnerFields service` errors 4; `OwnerMapper locality` owner 4
  - most used combinations: `ValidateOwnerFields service` {errors, request} 4; `BuildOwner service` {owner} 4; `BuildOwner service` {owner, ownerRepository} 4; `OwnerMapper locality` {owner} 4; `HouseholdKey of` {owner} 3
- Reported, spring, the sinew shape at the class: 58 places, 666 uses; effective number of values 2.130 (over the thirds 1.576, 2.154, 2.236); the most used value's share 0.785; changes repeating a combination already used there 0.663 of 469
  - most used values: `OwnerRestControllerV1` clinicService 24; `ClinicServiceImpl` ownerRepository 24; `ClinicServiceImpl` ownerRepository 23; `ClinicServiceImpl` ownerRepository 21; `ClinicServiceImpl` ownerRepository 20
  - most used combinations: `ClinicServiceImpl` {ownerRepository} 23; `ClinicServiceImpl` {ownerRepository} 23; `OwnerRestControllerV1` {clinicService} 23; `ClinicServiceImpl` {ownerRepository} 21; `ClinicServiceImpl` {ownerRepository} 20
- Reported, spring, the sinew shape at the method: 273 places, 871 uses; effective number of values 1.595 (over the thirds 1.479, 1.385, 1.609); the most used value's share 0.781; changes repeating a combination already used there 0.445 of 636
  - most used values: `OwnerRestControllerV1 addOwner` owner 27; `OwnerRestControllerV1 addOwner` owner 26; `ClinicServiceImpl saveOwner` owner 26; `ClinicServiceImpl saveOwner` owner 23; `OwnerRestControllerV1 addOwner` owner 23
  - most used combinations: `ClinicServiceImpl saveOwner` {owner} 25; `OwnerRestControllerV1 addOwner` {owner} 20; `ClinicServiceImpl saveOwner` {owner} 20; `ClinicServiceImpl saveOwner` {owner} 20; `OwnerRestControllerV1 addOwner` {owner} 19
- Reported, at the class on its fields only (as until 19 November 2026): 7.497 [6.528, 8.609]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 18.956 [16.694, 21.525]
- Reported, officefloor, the core's width at the class: 1.281 values a row (median 1, 121 rows); over the thirds of the stream 1.640, 1.183, 1.194
- Reported, spring, the core's width at the class: 1.451 values a row (median 1, 550 rows); over the thirds of the stream 1.286, 1.565, 1.590
- Reported, officefloor, the core's width at the method: 1.307 values a row (median 1, 280 rows); over the thirds of the stream 1.256, 1.262, 1.382
- Reported, spring, the core's width at the method: 1.319 values a row (median 1, 587 rows); over the thirds of the stream 1.311, 1.326, 1.321
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.184 [1.157, 1.212]; method 1.514 [1.210, 1.895]
- Reported, officefloor: 478 bound rows; at the class 3.383 fields stood by, 333 of 903 later intrusions bound to one of them (0.369); at the method 1.010 values stood by, 16 of 141 (0.113)
- Reported, officefloor, introduced there by the change: at the class 0.213 fields, 28 of 903 later intrusions bound to one of them (0.031), to one that stood by or was introduced 358 (0.396); at the method 1.243 values, 24 of 141 (0.170), to either 39 (0.277)
- Reported, spring: 1029 bound rows; at the class 7.048 fields stood by, 2903 of 9791 later intrusions bound to one of them (0.296); at the method 1.152 values stood by, 268 of 3011 (0.089)
- Reported, spring, introduced there by the change: at the class 0.265 fields, 126 of 9791 later intrusions bound to one of them (0.013), to one that stood by or was introduced 3022 (0.309); at the method 1.506 values, 92 of 3011 (0.031), to either 358 (0.119)
- Reported, on log(1 + bystanders): class 1.693 [1.507, 1.879]; method 2.474 [1.647, 3.301]
- Reported, per value that stood by, the function arm: class 1.193 [1.135, 1.255]; method 2.231 [1.388, 3.585]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.160 [1.136, 1.185]; method 1.248 [1.117, 1.395]; in the function arm, class 1.315 [1.252, 1.381]; method 1.780 [1.389, 2.282]
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 1.036 [0.993, 1.081]; method 1.149 [1.077, 1.226]
- For information, the same on the problem's own lines: 1.198 [1.112, 1.290]
- Reported, per binding, any later change, bound or not: class 1.022 [0.978, 1.069]; method 1.167 [1.092, 1.248]
- Reported, per binding, existing hosts only: class 1.026 [0.981, 1.074]; method 1.151 [1.077, 1.231]
- Reported, per binding, without injected dependencies: class 0.989 [0.951, 1.029]; method 1.137 [1.065, 1.214]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 995 over 10 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.011 [0.005, 0.017]**
- **Within a class, the class's bystanders: 0.014 [0.010, 0.018]** (55 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.013 [0.008, 0.016]** (139 methods)
- Reported, within a place in the function arm: class 0.014 [0.007, 0.021]; method 0.006 [0.002, 0.011]
- Reported, method bystanders 0.004 [-0.001, 0.010]; class bystanders 0.011 [0.007, 0.015]
- Reported, without injected dependencies 0.023 [0.018, 0.027]; without constants 0.004 [-0.000925, 0.009]
- Reported, the function arm's slope: -0.000469 [-0.010, 0.009]
- Reported, officefloor: 704 of 1799 runs need a pre-existing value (0.609 free); per such run, needed 1.445, bystanders 3.028 (method 1.050, class 1.979; without constants 2.601); over the thirds of the stream 1.800, 3.464, 3.300; fields left behind per addition 0.546; method values introduced per addition 6.135
- Reported, spring: 995 of 1742 runs need a pre-existing value (0.429 free); per such run, needed 1.602, bystanders 8.489 (method 1.332, class 7.158; without constants 6.074); over the thirds of the stream 5.367, 8.124, 11.164; fields left behind per addition 0.656; method values introduced per addition 4.938
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) -0.066 [-0.096, -0.037]; on the checkpoint index -0.001 [-0.004, 0.002]
- Reported, bindings in the function arm: on host size -0.071 [-0.110, -0.032]
- Reported, bindings at class level (methods arm): on class size -0.015 [-0.056, 0.026]
- Reported, bindings without injected dependencies: on host size -0.072 [-0.102, -0.043]; class level on class size -0.052 [-0.090, -0.015]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -1.019 [-1.259, -0.807]**
- **Their slope on the checkpoint index (interaction): -0.008 [-0.014, -0.000648]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.190 [0.126, 0.273]; at the method 0.264 [0.194, 0.373]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.673 [0.591, 0.766]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 17.837 (Java 12.447, wiring 5.390); spring 25.817 (Java 25.817, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.364 [1.249, 1.521]; per checkpoint: officefloor 2.830 (Java 2.282, wiring 0.548); spring 2.077 (Java 2.077, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.199 [0.104, 0.363]; at the method 0.241 [0.158, 0.347]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 2.148 (91 uses of 155 values in 121 rows), periphery 0.701; at the method core 0.920 (85 uses of 366 values in 280 rows), periphery 0.252
- Reported, spring, uses per 100 values and later checkpoints: at the class core 13.773 (3198 uses of 798 values in 550 rows), periphery 0.676; at the method core 11.645 (2547 uses of 774 values in 587 rows), periphery 0.530
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.383, wiring files changed again 0.495
- Reported, spring: per checkpoint, classes its bound code goes back into 1.067, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.359 [0.309, 0.418]; with wiring files 0.823 [0.734, 0.924]
- Reported, bystanders without injected dependencies: arm -0.454 [-0.752, -0.157], slope -0.018 [-0.022, -0.013]
- Reported, the needed values, function arm against methods arm: -0.049 [-0.117, 0.018] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 5.9 positions -0.417 [-0.494, -0.340]; slope on host size -0.005 [-0.052, 0.042]
- Reported, the arm difference in bindings at a host of 10 positions -0.419 [-0.501, -0.338]; 25 positions -0.424 [-0.528, -0.320]; 50 positions -0.427 [-0.556, -0.299]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.062 [1.000, 1.128], in band: yes
- Reported, the ratio of the totals: 0.877
- Wiring growth: slope -0.004, interval [-0.0063073075854404, -0.0016838010558488472], against: no
- Wiring concentration: largest file 0.167, against: no
- Reported, bindings without parameters: arm -0.210 [-0.327, -0.094], slope 0.025 [-0.025, 0.075]
- Reported, bindings without injected dependencies: arm -0.343 [-0.405, -0.281], slope -0.002 [-0.049, 0.045]
- Reported, trajectory of the bindings (arm × checkpoint): 0.003 [0.000301, 0.005]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **reversed** (p 1)
- **Weighted links added, function arm / methods arm, for the same logic: 1.116 [1.035, 1.209]** (one-sided p 1; cluster bootstrap); Wald: 1.116 [1.035, 1.203]
- **The gap over the stream (arm × checkpoint index): 1.323 [1.123, 1.583]** (one-sided p 1; cluster bootstrap); Wald: 1.323 [1.099, 1.593]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.121 [1.038, 1.210], over the stream 1.306 [1.079, 1.581]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.212 [1.132, 1.298], over the stream 1.033 [0.870, 1.226]
- Weight added a checkpoint: officefloor 14.655, spring 12.920; links added: officefloor 7.373, spring 5.978; logic added: officefloor 9.650, spring 9.019
- Reported, call links weighed: function arm / methods arm 1.005 [0.915, 1.103], over the stream 1.585 [1.269, 1.980]; a checkpoint officefloor 11.855, spring 11.396
- Reported, state links weighed: function arm / methods arm 1.209 [0.951, 1.538], over the stream 0.502 [0.340, 0.741]; a checkpoint officefloor 1.234, spring 1.019
- Reported, constant links weighed: function arm / methods arm 0.989 [0.805, 1.215], over the stream 1.842 [0.945, 3.591]; a checkpoint officefloor 0.528, spring 0.505
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 1.038, spring 0
- Reported, lost links weighed: function arm / methods arm 2.017 [1.620, 2.510], over the stream 0.698 [0.345, 1.412]; a checkpoint officefloor 5.766, spring 4.785
- Reported, without the logic in the model: arm 1.122 [1.009, 1.249], over the stream 1.353 [1.096, 1.671]; the methods arm's own rise over the stream 1.335 [0.770, 2.313]; links per e-fold logic 2.078 [1.935, 2.233]
- Reported, officefloor: 585 checkpoints; links added a checkpoint 7.373 (call 4.581, state 1.234, constant 0.528, flow 1.029; lost 2.932); over the thirds 5.815, 7.800, 8.595; links per position of logic 0.764; the tree's links per method at the end 1.805
  - weighed: 14.655 a checkpoint (call 11.855, state 1.234, constant 0.528, flow 1.038; lost 5.766); per position of logic 1.519; wiring edges whose weight could not be read from the Java (weighed 1) 8 of 602
  - its call links by caller: from wired functions 3.162, from other methods 1.419 (over the thirds 0.535, 1.525, 2.259); within the caller's class 0.685, across classes 3.896
- Reported, spring: 586 checkpoints; links added a checkpoint 5.978 (call 4.454, state 1.019, constant 0.505, flow 0.000; lost 2.056); over the thirds 5.020, 5.740, 7.263; links per position of logic 0.663; the tree's links per method at the end 1.861
  - weighed: 12.920 a checkpoint (call 11.396, state 1.019, constant 0.505, flow 0.000; lost 4.785); per position of logic 1.433; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 4.454 (over the thirds 3.885, 4.135, 5.409); within the caller's class 1.410, across classes 3.044

## H6, shape does not draw code in

- **against** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 951), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 1073); reported, two-sided (0.800 to 1.250): outside
  - s1_long (method): 2.265 [1.481, 3.235], one-sided p 1.000 (two-sided TOST p 1.000)
  - s4_cognitive (method): 0.903 [0.667, 1.230], one-sided p 0.047 (two-sided TOST p 0.076)
  - m_cyclomatic (method): 1.020 [0.760, 1.422], one-sided p 0.131 (two-sided TOST p 0.007)
  - c_gini (class): 1.011 [0.944, 1.083], one-sided p 0.000999 (two-sided TOST p 1.8e-07)
  - c_wmc (class): 2.177 [1.655, 3.120], one-sided p 1 (two-sided TOST p 1)
  - c_lcom_star (class): 1.058 [0.975, 1.147], one-sided p 0.002 (two-sided TOST p 0.000364)
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over c_cbo, c_fanout, c_gini, c_lcom_star, c_rfc, c_wmc, m_cyclomatic, m_fanout, s1_long, s4_cognitive; wholly above the margin: c_wmc, m_fanout, s1_long. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s1_long 2.592 [1.947, 3.449]; s4_cognitive 0.849 [0.737, 0.977]; s5_class_gini 0.864 [0.755, 0.988]
- Reported, that block on class-level intrusion: s1_long 0.958 [0.817, 1.123]; s4_cognitive 1.009 [0.933, 1.092]; s5_class_gini 1.443 [1.333, 1.562]
- Reported, that block without the problem terms, the bindings and the bystanders: s1_long 3.483 [2.614, 4.641]; s4_cognitive 1.060 [0.929, 1.209]; s5_class_gini 0.714 [0.603, 0.844]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 4.865 [4.094, 5.782]; c_cbo 1.121 [0.960, 1.308]; c_fanout 1.121 [0.960, 1.308]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 1.501 [1.107, 2.033], at the class 1.137 [0.982, 1.317]; left out by the variation rule: s2_stuck ({'officefloor': 0, 'spring': 6})
- Reported, junction × arm (s3_junction): 0.252 [0.144, 0.442]
- Reported, junction × arm (s3_junction_injection_aware): 0.236 [0.134, 0.415]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **unresolved** (unresolved)
- **Forced: 1.231 [0.989, 1.568]** (n = 580, nbinom2; one-sided p below the margin 0.455)
- Reported, forced by binding with no alternative (H1's): 1.180 [0.957, 1.455]; forced without the change's size: 3.150 [2.509, 3.954]
- Reported, the spread's rise over the stream (end against start): all units 0.896 [0.660, 1.215] (n = 580, nbinom2); forced units 1.000 [0.708, 1.412] (n = 329, nbinom2); unforced units 0.579 [0.283, 1.186] (n = 251, poisson)
- Reported, methods arm: 580 units, 1.812 existing classes a unit (2.040 with new ones), 0.566 in more than one; units with a forced placement 0.567, their classes 2.146 against 1.375; over the thirds, all 1.687, 1.860, 1.891; forced 1.982, 2.204, 2.262; unforced 1.272, 1.424, 1.424
- Reported, function arm: 475 units, 1.884 existing classes a unit (2.648 with new ones), 0.459 in more than one; units with a forced placement 0.246, their classes 2.077 against 1.821; over the thirds, all 1.401, 1.685, 2.521; forced 1.318, 1.698, 2.952; unforced 1.416, 1.679, 2.372
- Reported, the function arm: forced 1.089 [0.878, 1.351]; rise 3.645 [2.556, 5.197]; function arm / methods arm: 0.370 [0.267, 0.514]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 3199.000 positions; forced 0.153, chosen 0.070, unbound 0.778; forced over the thirds 0.061, 0.266, 0.087
- spring arm: 5000.000 positions; forced 0.406, chosen 0.042, unbound 0.551; forced over the thirds 0.466, 0.399, 0.367

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.153, package 0.032, protected 0.000625, public 0.032, unbound 0.783
- spring arm: private 0.406, protected 0.0002, public 0.032, unbound 0.562

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 488.000 positions forced (0.153 of the growth, 141 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 2032.000 positions forced (0.406 of the growth, 575 placements); own private members 0.567; injected only 0.433 (another class already holds the dependencies 0.425, none yet 0.008)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 940 calls added over 590 units; in units with a forced placement 68 (0.072), in the others 611; between existing classes changed together 50 (0.053), of it in forced units 7 (0.007)
- spring arm: 653 calls added over 590 units; in units with a forced placement 504 (0.772), in the others 148; between existing classes changed together 152 (0.233), of it in forced units 120 (0.184)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 3.630 [3.139, 4.196] (82 pairs, 548 rows)
- officefloor arm: 776 pairs of classes changed together, 72 more than once; of those, coupling rose in 12 and fell in 4
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609290948/chain9), changed together 8 times, calls between them 2 → 11
  - candidate for redistribution: `BuildOwner` and `Owner` (officefloor/blind-202609290948/chain6), changed together 6 times, calls between them 1 → 3
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609290948/chain1), changed together 4 times, calls between them 2 → 7
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609290948/chain3), changed together 4 times, calls between them 2 → 4
  - candidate for redistribution: `OwnerMapper` and `OwnerRegion` (officefloor/blind-202609290948/chain3), changed together 4 times, calls between them 1 → 2
  - candidate for redistribution: `Household` and `Owner` (officefloor/blind-202609290948/chain6), changed together 4 times, calls between them 1 → 2
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609290948/chain8), changed together 3 times, calls between them 3 → 6
  - candidate for redistribution: `CityRegions` and `OwnerMapper` (officefloor/blind-202609290948/chain1), changed together 3 times, calls between them 1 → 3
  - candidate for redistribution: `MembershipLevel` and `Owner` (officefloor/blind-202609290948/chain4), changed together 2 times, calls between them 1 → 3
  - candidate for redistribution: `CheckPossibleDuplicate` and `OwnerHousehold` (officefloor/blind-202609290948/chain4), changed together 2 times, calls between them 0 → 1
- spring arm: 194 pairs of classes changed together, 82 more than once; of those, coupling rose in 47 and fell in 1
  - candidate for redistribution: `Owner` and `OwnerMapper` (spring/blind-202609290948/chain4), changed together 29 times, calls between them 1 → 18
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain4), changed together 20 times, calls between them 1 → 13
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain8), changed together 19 times, calls between them 4 → 14
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain7), changed together 19 times, calls between them 1 → 12
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain1), changed together 17 times, calls between them 2 → 18
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain6), changed together 16 times, calls between them 4 → 12
  - candidate for redistribution: `ClinicServiceImpl` and `OwnerRestControllerV1` (spring/blind-202609290948/chain2), changed together 15 times, calls between them 9 → 13
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain3), changed together 14 times, calls between them 4 → 10
  - candidate for redistribution: `ClinicServiceImpl` and `OwnerRestControllerV1` (spring/blind-202609290948/chain5), changed together 12 times, calls between them 9 → 11
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain2), changed together 12 times, calls between them 3 → 5

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 111: contained 54 (0.486), problem or reuse 9 (0.081), other 48 (0.432)
  - calls of forced changes: problem 0, reuse 80, other 68
  - calls of unforced changes: problem 0, reuse 617, other 528
- spring arm, forced class rows 445: contained 81 (0.182), problem or reuse 173 (0.389), other 191 (0.429)
  - calls of forced changes: problem 118, reuse 762, other 293
  - calls of unforced changes: problem 0, reuse 345, other 240

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 43 classes with two or more forced changes; flagged 17, of which 6 with groups changed with different classes
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain5, at 10): groups ownerMapper | clinicService; changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain0, at 43): groups clinicService | ownerMapper; changed with different classes: yes
  - `ClinicServiceImpl` (spring/blind-202609290948/chain1, at 12): groups ownerRepository | normalizeHouseholdValue(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain2, at 44): groups clinicService | ownerMapper; changed with different classes: no
  - `ClinicServiceImpl` (spring/blind-202609290948/chain2, at 12): groups ownerRepository | normalizeHouseholdField(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain3, at 22): groups clinicService | DAILY_CREATE_LIMIT, countOwnersRegisteredOn(); changed with different classes: no
  - `ClinicServiceImpl` (spring/blind-202609290948/chain5, at 12): groups ownerRepository | normalizeHouseholdValue(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain6, at 32): groups clinicService, generateHouseholdId(), normalizeForComparison() | generateCustomerCode(), validatePostcode(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain8, at 44): groups clinicService, equalsIgnoreCase(), normalizeForHousehold() | normalizeAddress(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609290948/chain9, at 10): groups clinicService | ownerMapper; changed with different classes: yes
- spring arm, concentrate: 184 pairs changed together, 59 at least three times; flagged 24
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain4): changed together 20 times, the same data 0.737
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain7): changed together 19 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain8): changed together 19 times, the same data 0.500
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain1): changed together 17 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain6): changed together 16 times, the same data 0.667
  - `ClinicServiceImpl` and `OwnerRestControllerV1` (spring/blind-202609290948/chain2): changed together 15 times, the same data 0.857
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609290948/chain2): changed together 12 times, the same data 0.636
  - `ClinicServiceImpl` and `OwnerRestControllerV1` (spring/blind-202609290948/chain5): changed together 12 times, the same data 0.909
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609290948/chain2): changed together 11 times, the same data 0.800
  - `Owner` and `OwnerMapper` (spring/blind-202609290948/chain9): changed together 11 times, the same data 0.900
- officefloor arm, split: 21 classes with two or more forced changes; flagged 4, of which 4 with groups changed with different classes
  - `Owner` (officefloor/blind-202609290948/chain2, at 24): groups address, city, telephone | email, namesakeCount; changed with different classes: yes
  - `Owner` (officefloor/blind-202609290948/chain7, at 27): groups address, city, telephone | email, namesakeCount; changed with different classes: yes
  - `Owner` (officefloor/blind-202609290948/chain6, at 31): groups customerCode, registrationDate | email, namesakeCount; changed with different classes: yes
  - `Owner` (officefloor/blind-202609290948/chain5, at 30): groups email, householdId, namesakeCount, telephone | city, postcode, regionOf(); changed with different classes: yes
- officefloor arm, concentrate: 763 pairs changed together, 30 at least three times; flagged 0

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.714 [0.672, 0.755] (1718 classes); within a class as it grows 0.717 [0.621, 0.813] (305 classes, 835 changes)
  - surface a change added, forced against unforced at the same methods added: -0.430 [-0.672, -0.189]; forced 0.189 calls for 1.054 methods; unforced 0.456 calls for 0.634 methods
- spring arm: exponent across the classes of the last tree 0.806 [0.749, 0.863] (694 classes); within a class as it grows 0.813 [0.720, 0.907] (89 classes, 1005 changes)
  - surface a change added, forced against unforced at the same methods added: 0.465 [0.295, 0.636]; forced 1.022 calls for 0.890 methods; unforced 0.620 calls for 0.970 methods
- Ripple, officefloor arm, forced, opened: 68 new calls; 6 reach a method changed later, 12 later changes, 0 of them changing the caller too (0.000; by chance 0.048; ratio 0.000)
- Ripple, officefloor arm, forced, existing: 80 new calls; 10 reach a method changed later, 10 later changes, 1 of them changing the caller too (0.100; by chance 0.051; ratio 1.949)
- Ripple, officefloor arm, unforced, opened: 528 new calls; 72 reach a method changed later, 91 later changes, 24 of them changing the caller too (0.264; by chance 0.090; ratio 2.936)
- Ripple, officefloor arm, unforced, existing: 617 new calls; 14 reach a method changed later, 15 later changes, 1 of them changing the caller too (0.067; by chance 0.061; ratio 1.097)
- Ripple, spring arm, forced, opened: 387 new calls; 51 reach a method changed later, 108 later changes, 45 of them changing the caller too (0.417; by chance 0.398; ratio 1.048)
- Ripple, spring arm, forced, existing: 786 new calls; 49 reach a method changed later, 59 later changes, 45 of them changing the caller too (0.763; by chance 0.483; ratio 1.578)
- Ripple, spring arm, unforced, opened: 240 new calls; 34 reach a method changed later, 44 later changes, 23 of them changing the caller too (0.523; by chance 0.506; ratio 1.034)
- Ripple, spring arm, unforced, existing: 345 new calls; 11 reach a method changed later, 16 later changes, 8 of them changing the caller too (0.500; by chance 0.551; ratio 0.908)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 76 at the end; blocks 9.776, volume a block 3.936, largest block 0.572, internal links a block 0.475; growth exponent 0.457 [0.361, 0.578] (67 containers that grew)
- officefloor, class, rest: 1642 at the end; blocks 1.988, volume a block 3.040, largest block 0.866, internal links a block 0.242; growth exponent 0.126 [0.084, 0.178] (202 containers that grew)
- officefloor, class, all: 1718 at the end; blocks 2.332, volume a block 3.079, largest block 0.853, internal links a block 0.253; growth exponent 0.271 [0.209, 0.343] (269 containers that grew)
- officefloor, flow, concentrations: 9 at the end; blocks 28.667, volume a block 5.388, largest block 0.151, internal links a block 1.205; growth exponent 0.663 [0.613, 0.714] (9 containers that grew)
- officefloor, flow, rest: 492 at the end; blocks 2.461, volume a block 2.394, largest block 0.693, internal links a block 0.884; growth exponent 0.362 [0.253, 0.430] (75 containers that grew)
- officefloor, flow, all: 501 at the end; blocks 2.932, volume a block 2.448, largest block 0.683, internal links a block 0.890; growth exponent 0.506 [0.423, 0.562] (84 containers that grew)
- spring, class, concentrations: 68 at the end; blocks 22.618, volume a block 4.539, largest block 0.295, internal links a block 0.729; growth exponent 0.745 [0.623, 0.852] (59 containers that grew)
- spring, class, rest: 626 at the end; blocks 3.826, volume a block 3.749, largest block 0.603, internal links a block 0.591; growth exponent 0.764 [0.237, 1.099] (20 containers that grew)
- spring, class, all: 694 at the end; blocks 5.667, volume a block 3.827, largest block 0.573, internal links a block 0.605; growth exponent 0.747 [0.641, 0.851] (79 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 571 units in 10 repositories; private share 0.323 of 2520.000 introduced; forced share 0.153; opened per class row 0.926 (841 rows); class methods mean 12.194, median 2.000; splits per unit 0.007; median tokens 32846.000
- officefloor, below 200k: 571 units in 10 repositories; private share 0.323 of 2520.000 introduced; forced share 0.153; opened per class row 0.926 (841 rows); class methods mean 12.194, median 2.000; splits per unit 0.007; median tokens 32846.000
- spring, all: 585 units in 10 repositories; private share 0.463 of 1953.000 introduced; forced share 0.406; opened per class row 0.824 (1008 rows); class methods mean 24.913, median 21.000; splits per unit 0.012; median tokens 29989.000
- spring, below 200k: 585 units in 10 repositories; private share 0.463 of 1953.000 introduced; forced share 0.406; opened per class row 0.824 (1008 rows); class methods mean 24.913, median 21.000; splits per unit 0.012; median tokens 29989.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 630, spring 973
  - H1, placements with no other place, at the class: half-way 0.527 [0.380, 0.726], rise 3.593 [2.439, 6.044] (a checkpoint: officefloor 0.387, spring 0.629)
  - the same at the method (reported under every rule): half-way 0.886 [0.701, 1.119], rise 7.045 [3.495, 14.199] (a checkpoint: officefloor 0.267, spring 0.273)
  - H4, later intrusion at the class: 0.177 [0.122, 0.232]
  - H4, later intrusion at the method: 0.302 [0.218, 0.419]
  - H2, uses of a core value at the class: 0.199 [0.100, 0.353] (core records: function 121, methods 550)
  - H2, uses of a core value at the method: 0.251 [0.191, 0.335] (core records: function 492, methods 587)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 424, spring 973
  - H1, placements with no other place, at the class: half-way 0.527 [0.392, 0.708], rise 3.593 [2.033, 6.349] (a checkpoint: officefloor 0.387, spring 0.629)
  - the same at the method (reported under every rule): half-way 0.405 [0.301, 0.544], rise 2.737 [1.003, 7.467] (a checkpoint: officefloor 0.111, spring 0.273)
  - H4, later intrusion at the class: 0.190 [0.126, 0.285]
  - H4, later intrusion at the method: 0.264 [0.196, 0.357]
  - H2, uses of a core value at the class: 0.199 [0.117, 0.340] (core records: function 121, methods 550)
  - H2, uses of a core value at the method: 0.241 [0.167, 0.346] (core records: function 280, methods 587)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 424, spring 839
  - H1, placements with no other place, at the class: half-way 0.530 [0.380, 0.729], rise 3.683 [2.468, 6.372] (a checkpoint: officefloor 0.387, spring 0.624)
  - the same at the method (reported under every rule): half-way 0.620 [0.435, 0.884], rise 0.983 [0.329, 2.935] (a checkpoint: officefloor 0.111, spring 0.180)
  - H4, later intrusion at the class: 0.202 [0.134, 0.288]
  - H4, later intrusion at the method: 0.295 [0.213, 0.441]
  - H2, uses of a core value at the class: 0.436 [0.160, 1.398] (core records: function 121, methods 294)
  - H2, uses of a core value at the method: 0.239 [0.152, 0.347] (core records: function 280, methods 578)

## Reported readings: choice, formation, review

- Choice, officefloor: 7 of 60 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.748, median distinct hosts 17.500
- Choice, spring: 3 of 60 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 1.297, median distinct hosts 17.000
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far 0.045 [-0.285, 0.374] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far 0.022 [-0.156, 0.200] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.205 [0.074, 0.337] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class -0.007 [-0.151, 0.136] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 951): later intrusion per value that stood by, size held fixed, 0.993 [0.978, 1.008] (predicted above 1); per log of size, with what stood by held fixed, 2.676 [2.396, 2.990]; size alone 2.589 [2.373, 2.824]; within arms, bystanders 0.999 [0.984, 1.014] and size 2.365 [2.123, 2.635]; Spearman's rho of size with what stood by: pooled 0.844, officefloor 0.400, spring 0.761
- Size or data, at the method (both arms pooled, no arm term, n = 1397): later intrusion per value that stood by, size held fixed, 1.036 [0.962, 1.115] (predicted above 1); per log of size, with what stood by held fixed, 2.293 [1.924, 2.733]; size alone 2.417 [2.107, 2.772]; within arms, bystanders 1.048 [0.978, 1.123] and size 2.110 [1.779, 2.503]; Spearman's rho of size with what stood by: pooled 0.797, officefloor 0.754, spring 0.821
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share -0.236 [-0.8113207547169812, 0.4966887417218543] over 10 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.612 [-0.0875, 0.9230769230769231] over 10 chains (predicted above 0 in the methods arm)
- Review against petclinic-just-solve-202608100006, officefloor: Spearman's rho of bindings with the change in placement 0.267 [0.14907988916252582, 0.4512298836953111] over 56 checkpoints (predicted below 0), against: yes
- Review against petclinic-just-solve-202608100006, spring: Spearman's rho of bindings with the change in placement 0.261 [0.10880131714027175, 0.38145155701410643] over 60 checkpoints (predicted below 0), against: yes
- Own lines followed, officefloor: 5751 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 5412 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 478 | 0.730 | 0.251 | 0.019 | 0.773 (n 358) | 0.623 | 0.852 (n 468) | 0.623 | 0.467 | 0.427 |
| officefloor | unbound | 1638 | 0.153 | 0.343 | 0.504 | 0.559 (n 251) | 0.459 | 0.800 (n 807) | 0.736 | 0.555 | 0.661 |
| spring | bound | 1029 | 0.673 | 0.327 | 0.000 | 0.782 (n 693) | 0.783 | 0.901 (n 1029) | 0.867 | 0.265 | 0.344 |
| spring | unbound | 932 | 0.056 | 0.738 | 0.206 | 0.729 (n 53) | 0.834 | 0.905 (n 737) | 0.800 | 0.303 | 0.205 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.254 [0.204, 0.317] (shares {'officefloor': 0.495726495726496, 'spring': 0.793991416309013}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (1073 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s1_long | method | long: 26 or more code lines | 951 | 2.265 [1.481, 3.235] | 1.000 | above |
| s4_cognitive | method | Campbell 2018, cognitive complexity | 951 | 0.903 [0.667, 1.230] | 0.047 | below |
| c_gini | class | concentration of the class's positions (Gini) | 1073 | 1.011 [0.944, 1.083] | 0.000999 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 945 | 1.020 [0.760, 1.422] | 0.131 | reaches above |
| m_npath | method | Nejmeh 1988 (PMD) | 951 | 1.161 [1.046, 1.290] | 0.124 | reaches above |
| m_nesting | method | deepest nested block (CK) | 945 | 0.672 [0.593, 0.761] | 1.53e-16 | below |
| m_fanout | method | fan-out (CK) | 945 | 4.865 [4.094, 5.782] | 1 | above |
| m_halstead | method | Halstead 1977, volume | 951 | 2.052 [1.531, 2.751] | 0.997 | above |
| m_mi (reversed) | method | Maintainability Index | 945 | 2.682 [1.983, 3.626] | 1.000 | above |
| m_duplicated | method | clone lines (jscpd) | 951 | 0.427 [0.275, 0.664] | 3.11e-05 | below |
| c_wmc † | class | Chidamber and Kemerer 1994 (CK) | 1067 | 2.177 [1.655, 3.120] | 1 | above |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 1067 | 1.058 [0.975, 1.147] | 0.002 | below |
| c_tcc (reversed) | class | Bieman and Kang 1995 (CK) | 841 | 1.015 [0.939, 1.098] | 6.69e-06 | below |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 1067 | 1.121 [0.960, 1.308] | 0.123 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 1067 | 1.077 [0.935, 1.240] | 0.041 | below |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | 1067 | 0.977 [0.918, 1.040] | 4.72e-11 | below |
| c_fanout | class | fan-out (CK) | 1067 | 1.121 [0.960, 1.308] | 0.123 | reaches above |
| c_imports † | class | import count (PMD) | 1073 | 0.854 [0.770, 0.947] | 5.73e-10 | below |
| c_halstead | class | Halstead 1977, volume | 1073 | 1.133 [0.778, 1.650] | 0.333 | reaches above |
| c_mi (reversed) | class | Maintainability Index | 1067 | 0.856 [0.627, 1.167] | 0.022 | below |
| c_god_class † | class | Lanza and Marinescu 2006 (PMD) | 1073 | 0.998 [0.887, 1.123] | 0.00085 | below |
| c_data_class | class | Lanza and Marinescu 2006 (PMD) | 1073 | 1.053 [0.918, 1.208] | 0.020 | below |
| c_duplicated | class | clone lines (jscpd) | 1073 | 0.887 [0.803, 0.980] | 7.86e-09 | below |

Left out by the variation rule (bound rows flagged or above zero, per arm): m_demeter ({'officefloor': 0, 'spring': 15}), c_demeter ({'officefloor': 0, 'spring': 42}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 9.666 (7.825, 10.525, 10.672) | 9.081 (7.495, 9.665, 10.102) | 1.037 [0.983, 1.095] | 0.982 [0.834, 1.157] |
| Organisation in bodies (positions) | 0.892 (0.985, 0.975, 0.713) | 0.666 (0.635, 0.660, 0.704) | 1.340 [1.130, 1.589] | 0.603 [0.376, 0.966] |
| Declarations (lines outside bodies) | 8.711 (7.940, 8.300, 9.923) | 7.284 (6.825, 6.790, 8.255) | 1.173 [1.076, 1.278] | 1.036 [0.855, 1.255] |
| Wiring (lines) | 2.368 (2.615, 2.595, 1.882) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 11.971 (11.540, 11.870, 12.518) | 7.950 (7.460, 7.450, 8.959) | 1.459 [1.349, 1.578] | 0.882 [0.725, 1.074] |
| Imports (lines) | 5.035 (5.745, 4.935, 4.410) | 1.406 (1.375, 1.310, 1.536) | 3.654 [3.129, 4.268] | 0.684 [0.469, 0.999] |
| Where logic landed: methods that existed | 2.521 (1.700, 2.250, 3.641) | 2.522 (1.720, 2.760, 3.097) | 0.873 [0.798, 0.956] | 1.483 [1.048, 2.100] |
| Where logic landed: new called methods | 4.469 (2.570, 5.265, 5.600) | 6.559 (5.775, 6.905, 7.005) | 0.557 [0.493, 0.628] | 2.386 [1.684, 3.380] |
| Where logic landed: new wired functions | 2.676 (3.555, 3.010, 1.431) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 1.024 (0.645, 0.830, 1.610) | 1.252 (0.980, 1.145, 1.638) | 0.822 [0.751, 0.899] | 2.095 [1.341, 3.273] |
| New wired functions | 0.610 (0.810, 0.650, 0.364) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.501 (1.245, 1.530, 1.733) | 1.686 (1.640, 1.575, 1.847) | 0.890 [0.811, 0.977] | 1.328 [0.942, 1.873] |
| Handed along: parameters of new called methods | 1.476 (1.145, 1.530, 1.759) | 1.822 (1.925, 1.690, 1.852) | 0.808 [0.713, 0.915] | 1.832 [1.335, 2.512] |
| Declared: injected parameters of new wired functions | 1.202 (1.530, 1.140, 0.928) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.995 (2.970, 3.015, 3.000) | 2.104 (2.180, 1.985, 2.148) | 1.423 [1.311, 1.545] | 0.961 [0.750, 1.231] |
| Handed along: values callers pass new methods | 0.035 (0.015, 0.060, 0.031) | 0.268 (0.225, 0.285, 0.296) | 0.133 [0.079, 0.225] | 2.000 [0.374, 10.709] |
| Introduced: parameters and locals | 5.887 (5.505, 6.080, 6.082) | 4.847 (4.500, 4.955, 5.092) | 1.218 [1.139, 1.303] | 0.952 [0.794, 1.142] |
| Introduced: fields left in existing classes | 0.533 (0.340, 0.570, 0.692) | 0.651 (0.490, 0.575, 0.893) | 0.817 [0.721, 0.926] | 1.039 [0.620, 1.743] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 8.21e-09
- officefloor: organisation's share of logic and organisation together 0.553 (595 checkpoints)
- spring: organisation's share of logic and organisation together 0.467 (596 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 120 (10) | 0.990, 0.985 (of 39074 and 34608) | 0.989, 0.983 (of 34665 and 30199) | 1.000, 0.972 (of 176 and 181) | 1.000 of 95, 1.000 of 51, 1.000 of 53 |
| spring | 120 (10) | 0.988, 0.981 (of 48746 and 44441) | 0.987, 0.977 (of 40809 and 36522) | 1.000, 1.000 (of 161 and 161) | 1.000 of 175, 1.000 of 133, 1.000 of 67 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.990, calls leaving the class 0.989; the instrument's calls the compiler left unresolved (unverified) 16; the compiler's calls to an application method's name it could not resolve 4188; its calls to a method with no body in the tree (an interface's) 4528; checkpoints read with the project's libraries on the classpath 120 of 120
- spring: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.988, calls leaving the class 0.987; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 2729; its calls to a method with no body in the tree (an interface's) 4682; checkpoints read with the project's libraries on the classpath 120 of 120

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method yes, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint yes, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | blind-202609290948 | 0 | `873c3ea328a4` |
| officefloor | blind-202609290948 | 1 | `81169a7f0d8e` |
| officefloor | blind-202609290948 | 2 | `86453f6844e6` |
| officefloor | blind-202609290948 | 3 | `c110c85e3cbb` |
| officefloor | blind-202609290948 | 4 | `d8ba8e13fd38` |
| officefloor | blind-202609290948 | 5 | `92c990375b39` |
| officefloor | blind-202609290948 | 6 | `7095d269b798` |
| officefloor | blind-202609290948 | 7 | `24f176ecde09` |
| officefloor | blind-202609290948 | 8 | `e137605948f4` |
| officefloor | blind-202609290948 | 9 | `887aeef34741` |
| spring | blind-202609290948 | 0 | `514753784ee4` |
| spring | blind-202609290948 | 1 | `41f528a670fb` |
| spring | blind-202609290948 | 2 | `9952b919fd07` |
| spring | blind-202609290948 | 3 | `589351649272` |
| spring | blind-202609290948 | 4 | `d74989310dd8` |
| spring | blind-202609290948 | 5 | `2c1c7a21c51c` |
| spring | blind-202609290948 | 6 | `1df45db34a34` |
| spring | blind-202609290948 | 7 | `92f53fd9b64e` |
| spring | blind-202609290948 | 8 | `6bc1cb2373e4` |
| spring | blind-202609290948 | 9 | `2c3c1861b199` |
