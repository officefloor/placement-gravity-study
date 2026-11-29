# petclinic-just-solve-202608100006

Role: **secondary**. Chains: officefloor 9, spring 9.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | not supported | 0.518 |
| H3 | secondary | supported | 0.000999 |
| H4 | confirmatory | supported | 0.008 |
| H5 | confirmatory | reversed | 1.000 |
| H6 | secondary | unresolved | 0.075 |
| H7 | secondary | unresolved | 0.465 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 1)
- **Forced per checkpoint, function arm / methods arm: 0.394 [0.283, 0.548]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 3.388 [2.249, 5.005]** (one-sided p 1; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.280, spring 0.598; the methods arm's own rise over the stream 1.999 [0.640, 6.244]
- Reported, choice narrows at the class: 0.160 [0.077, 0.291] (n = 471; one-sided p 0.000999; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.160 [0.081, 0.317]
- Reported, methods arm at the class: 471 rows, 0.679 forced, 1.866 alternatives a row; over the thirds, forced 0.617, 0.681, 0.727; alternatives 2.682, 1.916, 1.202
- Reported, function arm at the class: 154 rows, 0.981 forced, 0.019 alternatives a row; over the thirds, forced 1, 0.975, 0.978; alternatives 0, 0.025, 0.022
- Reported, the function arm's ratio at the class: 4.042 [0.032, 510.347]; function arm / methods arm: 0.001 [1.75e-05, 0.110]
- Reported, choice narrows at the method: 4.873 [3.807, 6.505] (n = 534; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 4.873 [3.537, 6.715]
- Reported, methods arm at the method: 534 rows, 0.277 forced, 7.674 alternatives a row; over the thirds, forced 0.377, 0.281, 0.209; alternatives 3.656, 7.575, 10.378
- Reported, function arm at the method: 261 rows, 0.203 forced, 9.575 alternatives a row; over the thirds, forced 0.273, 0.324, 0.128; alternatives 4.909, 9.103, 11.168
- Reported, the function arm's ratio at the method: 3.211 [1.719, 5.998]; function arm / methods arm: 1.510 [0.867, 2.630]
- Reported, at the method by type alone over the whole tree (as first built): 3.402 [2.428, 4.768]; methods on a host's control flow, per arm: officefloor 45.548, spring 46.161; by type over the whole tree: officefloor 37.674, spring 23.620; calls to a name the application declares that were followed by their receiver's type: 0.858 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.679; method values of no declared type left out of the match: 14

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (1053 of 3308 problem and host rows, both arms; 763 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 10.886 [9.066, 14.080]** (cluster bootstrap; Wald: 10.886 [9.668, 12.257])
- **At the method (its values): 12.143 [9.336, 16.883]** (cluster bootstrap; Wald: 12.143 [10.256, 14.376])
- **A core value come back to, function arm / methods arm, at the class: 0.077 [0.020, 0.151]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 389 (2120 uses), function arm 71 (15 uses))
- **A core value come back to, function arm / methods arm, at the method: 0.663 [0.360, 1.050]** (needed below 1; one-sided p 0.038; cluster bootstrap; core records: methods arm 491 (2626 uses), function arm 230 (86 uses))
- Reported, the function arm: class 2.222 [1.073, 4.602]; method 2.419 [1.799, 3.255]
- Reported, officefloor, how bound uses are spread: at the class 73 uses of 53 fields, 0.562 to a chain's three most used, 0.603 to fields no checkpoint introduced; of 237 fields introduced, 19 used by later bound code (0.080); at the method 519 uses of 370 values, 0.160 to the three most used, 0.283 to values no checkpoint introduced; of 3139 introduced, 276 used later (0.088)
- Reported, spring, how bound uses are spread: at the class 360 uses of 92 fields, 0.772 to a chain's three most used, 0.825 to fields no checkpoint introduced; of 338 fields introduced, 42 used by later bound code (0.124); at the method 801 uses of 396 values, 0.396 to the three most used, 0.516 to values no checkpoint introduced; of 2607 introduced, 272 used later (0.104)
- Reported, officefloor, the sinew shape at the class: 30 places, 73 uses; effective number of values 1.687 (over the thirds 2.000, 1.431, 1.410); the most used value's share 0.794; changes repeating a combination already used there 0.236 of 55
  - most used values: `Localities` UNKNOWN 5; `Owner` registrationDate 3; `OwnerMapper` ownerRepository 2; `CityRegion` REGION_POSTCODES 2; `OwnerCreatedEvent` EVENT 2
  - most used combinations: `Localities` {UNKNOWN} 4; `Owner` {registrationDate} 3; `OwnerMapper` {ownerRepository} 2; `OwnerCreatedEvent` {EVENT} 2; `AuditOwnerCreated` {SEQ} 2
- Reported, officefloor, the sinew shape at the method: 174 places, 519 uses; effective number of values 2.056 (over the thirds 2.227, 1.832, 1.850); the most used value's share 0.631; changes repeating a combination already used there 0.146 of 267
  - most used values: `RespondWithOwnerCreated service` owner 6; `RespondWithOwnerCreated service` dto 6; `RespondWithOwnerCreated service` ownerRepository 5; `RespondWithOwner service` ownerRepository 5; `RespondWithOwner service` owner 5
  - most used combinations: `RespondWithOwnerCreated service` {dto, owner, ownerRepository} 4; `RespondWithOwner service` {dto, owner, ownerRepository} 4; `RespondWithOwnerCreated service` {dto, owner, ownerRepository} 3; `CheckOwnerIdentityUnique service` {existing, owner} 3; `RespondWithOwner service` {dto, owner, ownerRepository} 3
- Reported, spring, the sinew shape at the class: 32 places, 360 uses; effective number of values 2.016 (over the thirds 1.865, 1.971, 1.616); the most used value's share 0.708; changes repeating a combination already used there 0.726 of 307
  - most used values: `OwnerRestControllerV1` clinicService 26; `OwnerRestControllerV1` clinicService 24; `OwnerRestControllerV1` clinicService 23; `OwnerRestControllerV1` clinicService 22; `OwnerRestControllerV1` clinicService 19
  - most used combinations: `OwnerRestControllerV1` {clinicService} 24; `OwnerRestControllerV1` {clinicService} 22; `OwnerRestControllerV1` {clinicService} 18; `OwnerRestControllerV1` {clinicService} 18; `OwnerRestControllerV1` {clinicService} 18
- Reported, spring, the sinew shape at the method: 194 places, 801 uses; effective number of values 1.837 (over the thirds 1.721, 1.613, 1.782); the most used value's share 0.712; changes repeating a combination already used there 0.449 of 534
  - most used values: `OwnerRestControllerV1 addOwner` owner 29; `OwnerRestControllerV1 addOwner` owner 27; `OwnerRestControllerV1 addOwner` owner 27; `OwnerRestControllerV1 addOwner` owner 25; `OwnerRestControllerV1 addOwner` owner 25
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 23; `OwnerRestControllerV1 addOwner` {owner} 22; `OwnerRestControllerV1 addOwner` {owner} 20; `OwnerRestControllerV1 addOwner` {owner} 19; `OwnerRestControllerV1 addOwner` {owner} 15
- Reported, at the class on its fields only (as until 19 November 2026): 7.291 [6.368, 8.347]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 10.329 [9.180, 11.622]
- Reported, officefloor, the core's width at the class: 1.282 values a row (median 1, 71 rows); over the thirds of the stream 1.263, 1.179, 1.417
- Reported, spring, the core's width at the class: 1.437 values a row (median 1, 389 rows); over the thirds of the stream 1.392, 1.467, 1.475
- Reported, officefloor, the core's width at the method: 1.391 values a row (median 1, 230 rows); over the thirds of the stream 1.471, 1.446, 1.325
- Reported, spring, the core's width at the method: 1.460 values a row (median 1, 491 rows); over the thirds of the stream 1.326, 1.463, 1.607
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.136 [1.100, 1.173]; method 1.145 [1.082, 1.211]
- Reported, officefloor: 338 bound rows; at the class 0.953 fields stood by, 15 of 193 later intrusions bound to one of them (0.078); at the method 1.299 values stood by, 16 of 98 (0.163)
- Reported, officefloor, introduced there by the change: at the class 0.225 fields, 10 of 193 later intrusions bound to one of them (0.052), to one that stood by or was introduced 23 (0.119); at the method 1.210 values, 24 of 98 (0.245), to either 35 (0.357)
- Reported, spring: 820 bound rows; at the class 7.478 fields stood by, 3807 of 10249 later intrusions bound to one of them (0.371); at the method 2.071 values stood by, 625 of 3860 (0.162)
- Reported, spring, introduced there by the change: at the class 0.330 fields, 33 of 10249 later intrusions bound to one of them (0.003), to one that stood by or was introduced 3830 (0.374); at the method 1.696 values, 93 of 3860 (0.024), to either 712 (0.184)
- Reported, on log(1 + bystanders): class 1.493 [1.242, 1.745]; method 1.599 [1.229, 1.969]
- Reported, per value that stood by, the function arm: class 1.246 [1.084, 1.432]; method 2.213 [1.493, 3.279]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.125 [1.091, 1.160]; method 1.091 [1.042, 1.142]; in the function arm, class 1.179 [1.031, 1.348]; method 1.311 [0.968, 1.777]
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.935 [0.895, 0.977]; method 0.813 [0.752, 0.879]
- For information, the same on the problem's own lines: 1.274 [1.138, 1.427]
- Reported, per binding, any later change, bound or not: class 0.972 [0.930, 1.015]; method 0.812 [0.751, 0.877]
- Reported, per binding, existing hosts only: class 0.973 [0.934, 1.013]; method 0.817 [0.757, 0.883]
- Reported, per binding, without injected dependencies: class 0.861 [0.824, 0.900]; method 0.777 [0.713, 0.846]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 834 over 9 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.015 [0.011, 0.019]**
- **Within a class, the class's bystanders: 0.021 [0.019, 0.023]** (29 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.019 [0.015, 0.023]** (111 methods)
- Reported, within a place in the function arm: class 0.004 [0.000872, 0.006]; method 0.004 [0.00077, 0.006]
- Reported, method bystanders 0.007 [0.000145, 0.014]; class bystanders 0.015 [0.010, 0.019]
- Reported, without injected dependencies 0.026 [0.021, 0.032]; without constants 0.004 [-0.002, 0.010]
- Reported, the function arm's slope: -0.000784 [-0.008, 0.007]
- Reported, officefloor: 613 of 1583 runs need a pre-existing value (0.613 free); per such run, needed 1.493, bystanders 1.739 (method 1.281, class 0.458; without constants 1.499); over the thirds of the stream 1.591, 1.756, 1.781; fields left behind per addition 0.498; method values introduced per addition 6.471
- Reported, spring: 834 of 1451 runs need a pre-existing value (0.425 free); per such run, needed 1.442, bystanders 10.194 (method 2.435, class 7.759; without constants 5.903); over the thirds of the stream 5.624, 9.988, 14.179; fields left behind per addition 0.682; method values introduced per addition 5.140
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) 0.037 [0.008, 0.065]; on the checkpoint index 0.002 [-0.002, 0.005]
- Reported, bindings in the function arm: on host size -0.115 [-0.158, -0.072]
- Reported, bindings at class level (methods arm): on class size -0.002 [-0.043, 0.039]
- Reported, bindings without injected dependencies: on host size 0.044 [0.016, 0.072]; class level on class size -0.032 [-0.065, 0.002]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -1.370 [-1.500, -1.252]**
- **Their slope on the checkpoint index (interaction): -0.012 [-0.016, -0.007]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.069 [0.051, 0.086]; at the method 0.483 [0.286, 0.690]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.562 [0.509, 0.628]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 13.793 (Java 9.859, wiring 3.933); spring 23.352 (Java 23.352, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.517 [1.424, 1.623]; per checkpoint: officefloor 2.543 (Java 2.111, wiring 0.431); spring 1.676 (Java 1.676, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.077 [0.020, 0.151]; at the method 0.663 [0.360, 1.050]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.654 (15 uses of 91 values in 71 rows), periphery 0.329; at the method core 1.216 (86 uses of 320 values in 230 rows), periphery 0.607
- Reported, spring, uses per 100 values and later checkpoints: at the class core 12.367 (2120 uses of 559 values in 389 rows), periphery 1.426; at the method core 13.607 (2626 uses of 717 values in 491 rows), periphery 1.033
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.278, wiring files changed again 0.387
- Reported, spring: per checkpoint, classes its bound code goes back into 0.896, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.310 [0.252, 0.381]; with wiring files 0.742 [0.647, 0.850]
- Reported, bystanders without injected dependencies: arm -0.963 [-1.085, -0.841], slope -0.024 [-0.028, -0.020]
- Reported, the needed values, function arm against methods arm: -0.013 [-0.053, 0.027] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 7.6 positions -0.444 [-0.496, -0.391]; slope on host size -0.127 [-0.175, -0.080]
- Reported, the arm difference in bindings at a host of 10 positions -0.478 [-0.534, -0.422]; 25 positions -0.595 [-0.677, -0.512]; 50 positions -0.683 [-0.793, -0.573]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.078 [1.010, 1.162], in band: yes
- Reported, the ratio of the totals: 0.886
- Wiring growth: slope -0.007, interval [-0.009369886696921985, -0.005158840418634805], against: no
- Wiring concentration: largest file 0.151, against: no
- Reported, bindings without parameters: arm -0.241 [-0.300, -0.181], slope -0.118 [-0.166, -0.069]
- Reported, bindings without injected dependencies: arm -0.382 [-0.440, -0.325], slope -0.135 [-0.182, -0.088]
- Reported, trajectory of the bindings (arm × checkpoint): 0.004 [0.001, 0.007]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **reversed** (p 1)
- **Weighted links added, function arm / methods arm, for the same logic: 1.198 [1.086, 1.354]** (one-sided p 1; cluster bootstrap); Wald: 1.198 [1.064, 1.348]
- **The gap over the stream (arm × checkpoint index): 1.512 [1.217, 1.907]** (one-sided p 1; cluster bootstrap); Wald: 1.512 [1.224, 1.868]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.190 [1.064, 1.331], over the stream 1.536 [1.237, 1.908]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.332 [1.183, 1.500], over the stream 1.178 [0.985, 1.407]
- Weight added a checkpoint: officefloor 13.262, spring 10.036; links added: officefloor 6.560, spring 4.740; logic added: officefloor 9.879, spring 9.076
- Reported, call links weighed: function arm / methods arm 1.061 [0.941, 1.198], over the stream 1.887 [1.465, 2.429]; a checkpoint officefloor 10.891, spring 8.593
- Reported, state links weighed: function arm / methods arm 1.097 [0.892, 1.350], over the stream 0.995 [0.533, 1.860]; a checkpoint officefloor 1.075, spring 0.970
- Reported, constant links weighed: function arm / methods arm 1.046 [0.773, 1.414], over the stream 1.446 [0.748, 2.795]; a checkpoint officefloor 0.515, spring 0.473
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 0.781, spring 0
- Reported, lost links weighed: function arm / methods arm 2.572 [2.017, 3.279], over the stream 0.470 [0.208, 1.062]; a checkpoint officefloor 4.668, spring 2.975
- Reported, without the logic in the model: arm 1.234 [1.049, 1.451], over the stream 1.658 [1.316, 2.090]; the methods arm's own rise over the stream 1.428 [0.724, 2.818]; links per e-fold logic 1.882 [1.741, 2.035]
- Reported, officefloor: 530 checkpoints; links added a checkpoint 6.560 (call 4.196, state 1.075, constant 0.515, flow 0.774; lost 2.315); over the thirds 5.311, 6.856, 7.571; links per position of logic 0.664; the tree's links per method at the end 1.794
  - weighed: 13.262 a checkpoint (call 10.891, state 1.075, constant 0.515, flow 0.781; lost 4.668); per position of logic 1.342; wiring edges whose weight could not be read from the Java (weighed 1) 1 of 410
  - its call links by caller: from wired functions 2.949, from other methods 1.247 (over the thirds 0.144, 1.844, 1.782); within the caller's class 0.760, across classes 3.436
- Reported, spring: 526 checkpoints; links added a checkpoint 4.740 (call 3.297, state 0.970, constant 0.473, flow 0.000; lost 1.310); over the thirds 4.289, 4.667, 5.307; links per position of logic 0.522; the tree's links per method at the end 1.833
  - weighed: 10.036 a checkpoint (call 8.593, state 0.970, constant 0.473, flow 0.000; lost 2.975); per position of logic 1.106; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 3.297 (over the thirds 2.900, 3.211, 3.819); within the caller's class 1.369, across classes 1.928

## H6, shape does not draw code in

- **unresolved** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 764), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 766); reported, two-sided (0.800 to 1.250): outside
  - s1_long (method): 1.004 [0.721, 1.290], one-sided p 0.075 (two-sided TOST p 0.075)
  - s4_cognitive (method): 0.524 [0.417, 0.689], one-sided p 0.000999 (two-sided TOST p 1.000)
  - m_cyclomatic (method): 0.549 [0.426, 0.715], one-sided p 0.000999 (two-sided TOST p 1.000)
  - The class measures are not tested here: later arrivals in 40 distinct classes (at least 10 needed), the busiest holding 0.807 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over m_cyclomatic, m_fanout, s1_long, s4_cognitive; wholly above the margin: m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s1_long 1.010 [0.815, 1.251]; s4_cognitive 0.593 [0.524, 0.671]; s5_class_gini 0.382 [0.323, 0.451]
- Reported, that block on class-level intrusion: s1_long 0.778 [0.688, 0.879]; s4_cognitive 0.991 [0.934, 1.052]; s5_class_gini 0.916 [0.841, 0.998]
- Reported, that block without the problem terms, the bindings and the bystanders: s1_long 5.855 [4.286, 7.999]; s4_cognitive 0.939 [0.798, 1.105]; s5_class_gini 0.409 [0.322, 0.519]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 5.008 [4.092, 6.128]; c_cbo 1.277 [1.061, 1.538]; c_fanout 1.277 [1.061, 1.538]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 1.027 [0.709, 1.487], at the class 0.909 [0.789, 1.046]; left out by the variation rule: s2_stuck ({'officefloor': 0, 'spring': 41})
- Reported, junction × arm (s3_junction): 0.261 [0.142, 0.478]
- Reported, junction × arm (s3_junction_injection_aware): 0.635 [0.333, 1.211]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **unresolved** (unresolved)
- **Forced: 1.230 [0.900, 1.679]** (n = 495, nbinom2; one-sided p below the margin 0.465)
- Reported, forced by binding with no alternative (H1's): 0.926 [0.681, 1.260]; forced without the change's size: 3.792 [2.767, 5.196]
- Reported, the spread's rise over the stream (end against start): all units 0.738 [0.512, 1.065] (n = 495, nbinom2); forced units 0.970 [0.642, 1.465] (n = 275, nbinom2); unforced units 0.362 [0.147, 0.895] (n = 220, nbinom2)
- Reported, methods arm: 495 units, 1.545 existing classes a unit (1.715 with new ones), 0.467 in more than one; units with a forced placement 0.556, their classes 1.811 against 1.214; over the thirds, all 1.572, 1.538, 1.527; forced 1.712, 1.911, 1.837; unforced 1.309, 1.217, 1.137
- Reported, function arm: 352 units, 2.003 existing classes a unit (2.741 with new ones), 0.403 in more than one; units with a forced placement 0.170, their classes 3.217 against 1.753; over the thirds, all 1.528, 1.597, 2.709; forced 2.818, 2.304, 4.192; unforced 1.346, 1.443, 2.352
- Reported, the function arm: forced 1.572 [1.211, 2.042]; rise 3.915 [2.635, 5.816]; function arm / methods arm: 0.423 [0.293, 0.609]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 2415.000 positions; forced 0.105, chosen 0.067, unbound 0.828; forced over the thirds 0.115, 0.157, 0.061
- spring arm: 4676.000 positions; forced 0.363, chosen 0.035, unbound 0.602; forced over the thirds 0.401, 0.341, 0.350

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.105, package 0.013, protected 0.010, public 0.032, unbound 0.840
- spring arm: private 0.363, protected 0.006, public 0.023, unbound 0.608

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 254.000 positions forced (0.105 of the growth, 101 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 1697.000 positions forced (0.363 of the growth, 418 placements); own private members 0.649; injected only 0.351 (another class already holds the dependencies 0.349, none yet 0.001)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 854 calls added over 531 units; in units with a forced placement 18 (0.021), in the others 548; between existing classes changed together 52 (0.061), of it in forced units 10 (0.012)
- spring arm: 386 calls added over 531 units; in units with a forced placement 265 (0.687), in the others 119; between existing classes changed together 76 (0.197), of it in forced units 57 (0.148)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 4.558 [3.601, 5.768] (38 pairs, 275 rows)
- officefloor arm: 757 pairs of classes changed together, 80 more than once; of those, coupling rose in 12 and fell in 3
  - candidate for redistribution: `FlagPossibleDuplicate` and `OwnerIdentity` (officefloor/blind-202608100006/chain3), changed together 3 times, calls between them 0 → 1
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202608100006/chain4), changed together 2 times, calls between them 3 → 7
  - candidate for redistribution: `MembershipLevel` and `OwnerMapper` (officefloor/blind-202608100006/chain8), changed together 2 times, calls between them 0 → 2
  - candidate for redistribution: `FlagPossibleDuplicate` and `OwnerIdentity` (officefloor/blind-202608100006/chain1), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `Localities` and `OwnerIdentities` (officefloor/blind-202608100006/chain2), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `CheckPossibleDuplicate` and `OwnerIdentities` (officefloor/blind-202608100006/chain2), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `OwnerIdentities` and `RespondWithOwnerCreated` (officefloor/blind-202608100006/chain2), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `AssignHouseholdId` and `OwnerIdentity` (officefloor/blind-202608100006/chain3), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `AuditOwnerCreated` and `MembershipLevel` (officefloor/blind-202608100006/chain5), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `AssignPossibleDuplicate` and `OwnerIdentityKey` (officefloor/blind-202608100006/chain6), changed together 2 times, calls between them 0 → 1
- spring arm: 80 pairs of classes changed together, 38 more than once; of those, coupling rose in 20 and fell in 0
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain0), changed together 18 times, calls between them 4 → 18
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain3), changed together 16 times, calls between them 4 → 12
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain6), changed together 15 times, calls between them 3 → 20
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain7), changed together 13 times, calls between them 3 → 14
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain5), changed together 13 times, calls between them 4 → 9
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain2), changed together 13 times, calls between them 2 → 6
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain8), changed together 13 times, calls between them 2 → 6
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain1), changed together 11 times, calls between them 3 → 7
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain4), changed together 10 times, calls between them 4 → 13
  - candidate for redistribution: `OwnerMapper` and `OwnerRestControllerV1` (spring/blind-202608100006/chain1), changed together 9 times, calls between them 0 → 6

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 64: contained 15 (0.234), problem or reuse 9 (0.141), other 40 (0.625)
  - calls of forced changes: problem 5, reuse 41, other 53
  - calls of unforced changes: problem 0, reuse 533, other 341
- spring arm, forced class rows 311: contained 47 (0.151), problem or reuse 117 (0.376), other 147 (0.473)
  - calls of forced changes: problem 11, reuse 438, other 216
  - calls of unforced changes: problem 0, reuse 243, other 99

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 22 classes with two or more forced changes; flagged 10, of which 5 with groups changed with different classes
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain0, at 32): groups clinicService, normalizeHouseholdField(), toBusinessDay() | generateCustomerCode(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain2, at 43): groups clinicService, normalizeName(), sha256HexPrefix() | ownerMapper; changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain3, at 36): groups clinicService, isBlank(), normalizeIdentity(), toBusinessDay() | householdIdFor(), isCityAtCapacity(), isIdentityKeyInUse(), possibleDuplicateOf(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain4, at 8): groups clinicService | normalizeTelephone(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain5, at 8): groups clinicService | normalizeTelephone(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain6, at 52): groups clinicService, normalizeForComparison(), ownerMapper | existingIdentityKey(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain7, at 30): groups clinicService | REGION_POSTCODE_RANGES, ownerMapper; changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain8, at 29): groups clinicService, householdId(), normalizeHousehold() | isBlank(); changed with different classes: no
  - `Owner` (spring/blind-202608100006/chain3, at 31): groups address, city, email, householdId, namesakeCount, telephone | customerCode, registrationDate; changed with different classes: yes
  - `Owner` (spring/blind-202608100006/chain0, at 39): groups email, householdId, namesakeCount, telephone | registrationDate; changed with different classes: yes
- spring arm, concentrate: 80 pairs changed together, 27 at least three times; flagged 14
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain0): changed together 18 times, the same data 0.529
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain3): changed together 16 times, the same data 0.667
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain6): changed together 15 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain2): changed together 13 times, the same data 0.583
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain5): changed together 13 times, the same data 0.667
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain7): changed together 13 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain8): changed together 13 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain1): changed together 11 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain4): changed together 10 times, the same data 0.556
  - `OwnerMapper` and `OwnerRestControllerV1` (spring/blind-202608100006/chain1): changed together 9 times, the same data 0.750
- officefloor arm, split: 25 classes with two or more forced changes; flagged 3, of which 1 with groups changed with different classes
  - `Owner` (officefloor/blind-202608100006/chain7, at 39): groups email, namesakeCount | registrationDate; changed with different classes: yes
  - `OwnerIdentityKey` (officefloor/blind-202608100006/chain6, at 60): groups build() | normalizeEmail(), normalizeTelephone(); changed with different classes: no
  - `OwnerIdentityKey` (officefloor/blind-202608100006/chain7, at 60): groups of() | normalizeEmail(), normalizeTelephone(); changed with different classes: no
- officefloor arm, concentrate: 754 pairs changed together, 22 at least three times; flagged 1
  - `FlagPossibleDuplicate` and `OwnerIdentity` (officefloor/blind-202608100006/chain3): changed together 3 times, the same data 0.500

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.696 [0.650, 0.742] (1569 classes); within a class as it grows 0.694 [0.519, 0.868] (275 classes, 649 changes)
  - surface a change added, forced against unforced at the same methods added: -0.352 [-0.672, -0.031]; forced 0.219 calls for 0.594 methods; unforced 0.552 calls for 0.547 methods
- spring arm: exponent across the classes of the last tree 0.797 [0.735, 0.858] (599 classes); within a class as it grows 0.754 [0.684, 0.825] (43 classes, 733 changes)
  - surface a change added, forced against unforced at the same methods added: 0.431 [0.288, 0.574]; forced 0.823 calls for 0.881 methods; unforced 0.488 calls for 1.149 methods
- Ripple, officefloor arm, forced, opened: 57 new calls; 6 reach a method changed later, 9 later changes, 0 of them changing the caller too (0.000; by chance 0.078; ratio 0.000)
- Ripple, officefloor arm, forced, existing: 42 new calls; 2 reach a method changed later, 2 later changes, 0 of them changing the caller too (0.000; by chance 0.074; ratio 0.000)
- Ripple, officefloor arm, unforced, opened: 341 new calls; 38 reach a method changed later, 54 later changes, 14 of them changing the caller too (0.259; by chance 0.086; ratio 2.999)
- Ripple, officefloor arm, unforced, existing: 533 new calls; 22 reach a method changed later, 25 later changes, 10 of them changing the caller too (0.400; by chance 0.078; ratio 5.143)
- Ripple, spring arm, forced, opened: 221 new calls; 14 reach a method changed later, 28 later changes, 20 of them changing the caller too (0.714; by chance 0.730; ratio 0.978)
- Ripple, spring arm, forced, existing: 444 new calls; 16 reach a method changed later, 24 later changes, 21 of them changing the caller too (0.875; by chance 0.695; ratio 1.259)
- Ripple, spring arm, unforced, opened: 99 new calls; 4 reach a method changed later, 6 later changes, 4 of them changing the caller too (0.667; by chance 0.691; ratio 0.965)
- Ripple, spring arm, unforced, existing: 243 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 65 at the end; blocks 6.554, volume a block 5.046, largest block 0.599, internal links a block 0.756; growth exponent 0.415 [0.363, 0.489] (56 containers that grew)
- officefloor, class, rest: 1504 at the end; blocks 2.084, volume a block 3.149, largest block 0.862, internal links a block 0.258; growth exponent 0.126 [0.066, 0.182] (185 containers that grew)
- officefloor, class, all: 1569 at the end; blocks 2.270, volume a block 3.228, largest block 0.852, internal links a block 0.279; growth exponent 0.305 [0.248, 0.364] (241 containers that grew)
- officefloor, flow, concentrations: 9 at the end; blocks 27.333, volume a block 6.243, largest block 0.162, internal links a block 1.057; growth exponent 0.690 [0.669, 0.719] (9 containers that grew)
- officefloor, flow, rest: 451 at the end; blocks 2.326, volume a block 2.394, largest block 0.705, internal links a block 0.869; growth exponent 0.119 [0.023, 0.197] (83 containers that grew)
- officefloor, flow, all: 460 at the end; blocks 2.815, volume a block 2.469, largest block 0.694, internal links a block 0.873; growth exponent 0.444 [0.314, 0.540] (92 containers that grew)
- spring, class, concentrations: 43 at the end; blocks 22.465, volume a block 6.204, largest block 0.323, internal links a block 0.883; growth exponent 0.772 [0.601, 0.938] (35 containers that grew)
- spring, class, rest: 556 at the end; blocks 4.430, volume a block 3.598, largest block 0.575, internal links a block 0.657; growth exponent 0.919 [0.447, 1.430] (4 containers that grew)
- spring, class, all: 599 at the end; blocks 5.725, volume a block 3.785, largest block 0.557, internal links a block 0.673; growth exponent 0.775 [0.610, 0.937] (39 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 486 units in 9 repositories; private share 0.398 of 2216.000 introduced; forced share 0.105; opened per class row 0.789 (654 rows); class methods mean 8.046, median 2.000; splits per unit 0.002; median tokens 33329.000
- officefloor, below 200k: 486 units in 9 repositories (too thin); private share 0.398 of 2216.000 introduced; forced share 0.105; opened per class row 0.789 (654 rows); class methods mean 8.046, median 2.000; splits per unit 0.002; median tokens 33329.000
- spring, all: 507 units in 9 repositories; private share 0.537 of 1577.000 introduced; forced share 0.363; opened per class row 0.742 (733 rows); class methods mean 22.065, median 21.000; splits per unit 0.000; median tokens 30125.000
- spring, below 200k: 507 units in 9 repositories (too thin); private share 0.537 of 1577.000 introduced; forced share 0.363; opened per class row 0.742 (733 rows); class methods mean 22.065, median 21.000; splits per unit 0.000; median tokens 30125.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 509, spring 763
  - H1, placements with no other place, at the class: half-way 0.394 [0.278, 0.564], rise 3.388 [2.238, 4.965] (a checkpoint: officefloor 0.280, spring 0.598)
  - the same at the method (reported under every rule): half-way 0.814 [0.590, 1.122], rise 16.390 [6.208, 43.270] (a checkpoint: officefloor 0.299, spring 0.277)
  - H4, later intrusion at the class: 0.080 [0.064, 0.097]
  - H4, later intrusion at the method: 0.467 [0.390, 0.527]
  - H2, uses of a core value at the class: 0.077 [0.021, 0.149] (core records: function 71, methods 389)
  - H2, uses of a core value at the method: 0.554 [0.441, 0.640] (core records: function 451, methods 491)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 290, spring 763
  - H1, placements with no other place, at the class: half-way 0.394 [0.275, 0.563], rise 3.388 [1.763, 6.509] (a checkpoint: officefloor 0.280, spring 0.598)
  - the same at the method (reported under every rule): half-way 0.348 [0.223, 0.544], rise 2.802 [1.071, 7.328] (a checkpoint: officefloor 0.098, spring 0.277)
  - H4, later intrusion at the class: 0.069 [0.055, 0.087]
  - H4, later intrusion at the method: 0.483 [0.315, 0.741]
  - H2, uses of a core value at the class: 0.077 [0.040, 0.149] (core records: function 71, methods 389)
  - H2, uses of a core value at the method: 0.663 [0.367, 1.194] (core records: function 230, methods 491)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 288, spring 631
  - H1, placements with no other place, at the class: half-way 0.394 [0.283, 0.571], rise 3.388 [2.180, 4.930] (a checkpoint: officefloor 0.280, spring 0.598)
  - the same at the method (reported under every rule): half-way 0.664 [0.434, 1.015], rise 0.540 [0.144, 2.031] (a checkpoint: officefloor 0.098, spring 0.157)
  - H4, later intrusion at the class: 0.077 [0.054, 0.095]
  - H4, later intrusion at the method: 0.578 [0.360, 0.869]
  - H2, uses of a core value at the class: 0.173 [0.048, 0.439] (core records: function 71, methods 241)
  - H2, uses of a core value at the method: 0.759 [0.410, 1.248] (core records: function 230, methods 444)

## Reported readings: choice, formation, review

- Choice, officefloor: 13 of 56 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.471, median distinct hosts 16.000
- Choice, spring: 8 of 59 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 1.030, median distinct hosts 9
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far 0.051 [-0.692, 0.793] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far -0.161 [-0.367, 0.044] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.184 [0.017, 0.351] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.133 [-0.040, 0.307] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 764): later intrusion per value that stood by, size held fixed, 0.934 [0.919, 0.950] (predicted above 1); per log of size, with what stood by held fixed, 2.196 [1.953, 2.468]; size alone 1.714 [1.543, 1.904]; within arms, bystanders 0.938 [0.923, 0.954] and size 2.037 [1.822, 2.277]; Spearman's rho of size with what stood by: pooled 0.913, officefloor 0.289, spring 0.882
- Size or data, at the method (both arms pooled, no arm term, n = 1053): later intrusion per value that stood by, size held fixed, 0.948 [0.911, 0.986] (predicted above 1); per log of size, with what stood by held fixed, 4.597 [3.819, 5.534]; size alone 4.011 [3.435, 4.685]; within arms, bystanders 0.951 [0.914, 0.988] and size 4.154 [3.424, 5.039]; Spearman's rho of size with what stood by: pooled 0.818, officefloor 0.747, spring 0.852
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share 0.226 [-0.6206896551724138, 0.7142857142857143] over 9 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.167 [-0.7368421052631579, 0.7272727272727273] over 9 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 5346 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 4909 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 338 | 0.825 | 0.160 | 0.015 | 0.720 (n 284) | 0.616 | 0.812 (n 333) | 0.554 | 0.582 | 0.131 |
| officefloor | unbound | 1496 | 0.166 | 0.265 | 0.568 | 0.544 (n 249) | 0.437 | 0.758 (n 639) | 0.696 | 0.516 | 0.567 |
| spring | bound | 820 | 0.696 | 0.304 | 0.000 | 0.800 (n 571) | 0.858 | 0.921 (n 820) | 0.904 | 0.571 | 0.752 |
| spring | unbound | 791 | 0.043 | 0.736 | 0.221 | 0.733 (n 34) | 0.740 | 0.921 (n 616) | 0.867 | 0.625 | -0.149 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.203 [0.146, 0.282] (shares {'officefloor': 0.431818181818182, 'spring': 0.778761061946903}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (766 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s1_long | method | long: 26 or more code lines | 764 | 1.004 [0.721, 1.290] | 0.075 | reaches above |
| s4_cognitive | method | Campbell 2018, cognitive complexity | 764 | 0.524 [0.417, 0.689] | 0.000999 | below |
| c_gini | class | concentration of the class's positions (Gini) | 766 | 0.881 [0.812, 0.956] | 1.06e-12 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 755 | 0.549 [0.426, 0.715] | 0.000999 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 764 | 0.769 [0.674, 0.878] | 7.51e-10 | below |
| m_nesting | method | deepest nested block (CK) | 755 | 0.575 [0.522, 0.633] | 2.15e-40 | below |
| m_fanout | method | fan-out (CK) | 755 | 5.008 [4.092, 6.128] | 1 | above |
| m_halstead | method | Halstead 1977, volume | 764 | 3.678 [2.552, 5.300] | 1.000 | above |
| m_mi (reversed) | method | Maintainability Index | 755 | 0.924 [0.593, 1.439] | 0.131 | reaches above |
| m_duplicated | method | clone lines (jscpd) | 764 | 0.420 [0.268, 0.658] | 3.19e-05 | below |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 758 | 0.706 [0.579, 0.862] | 1.17e-06 | below |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 758 | 0.978 [0.891, 1.074] | 7.6e-06 | below |
| c_tcc (reversed) | class | Bieman and Kang 1995 (CK) | 587 | 0.953 [0.882, 1.030] | 4.16e-09 | below |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 758 | 1.277 [1.061, 1.538] | 0.576 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 758 | 1.376 [1.044, 1.813] | 0.716 | reaches above |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | 758 | 0.646 [0.538, 0.776] | 1.71e-09 | below |
| c_fanout | class | fan-out (CK) | 758 | 1.277 [1.061, 1.538] | 0.576 | reaches above |
| c_imports | class | import count (PMD) | 766 | 1.349 [1.149, 1.583] | 0.783 | reaches above |
| c_halstead | class | Halstead 1977, volume | 766 | 0.525 [0.286, 0.963] | 0.009 | below |
| c_mi (reversed) | class | Maintainability Index | 758 | 0.592 [0.446, 0.785] | 6.78e-06 | below |
| c_god_class | class | Lanza and Marinescu 2006 (PMD) | 766 | 1.043 [0.969, 1.123] | 2.99e-05 | below |
| c_duplicated | class | clone lines (jscpd) | 766 | 0.997 [0.884, 1.125] | 0.001 | below |

**Read the class rows with care.** Later arrivals fall in 40 distinct classes here, and the busiest holds 0.807 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): m_demeter ({'officefloor': 0, 'spring': 0}), c_data_class ({'officefloor': 4, 'spring': 6}), c_demeter ({'officefloor': 0, 'spring': 0}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 9.918 (8.194, 10.322, 11.246) | 9.176 (8.111, 9.089, 10.360) | 1.047 [0.970, 1.129] | 1.104 [0.933, 1.307] |
| Organisation in bodies (positions) | 0.855 (1.072, 0.878, 0.615) | 0.751 (0.894, 0.750, 0.606) | 1.138 [0.949, 1.365] | 0.775 [0.474, 1.267] |
| Declarations (lines outside bodies) | 8.699 (7.917, 8.950, 9.235) | 6.318 (6.106, 5.917, 6.949) | 1.376 [1.247, 1.519] | 0.959 [0.795, 1.157] |
| Wiring (lines) | 1.915 (2.761, 1.739, 1.240) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 11.469 (11.750, 11.567, 11.089) | 7.069 (7.000, 6.667, 7.554) | 1.609 [1.465, 1.766] | 0.777 [0.642, 0.941] |
| Imports (lines) | 5.019 (6.272, 4.856, 3.922) | 0.766 (1.006, 0.633, 0.657) | 7.043 [5.386, 9.209] | 0.987 [0.706, 1.378] |
| Where logic landed: methods that existed | 2.354 (1.150, 2.211, 3.709) | 2.692 (2.183, 2.506, 3.406) | 0.702 [0.602, 0.819] | 2.648 [1.759, 3.987] |
| Where logic landed: new called methods | 5.143 (3.339, 5.789, 6.307) | 6.484 (5.928, 6.583, 6.954) | 0.614 [0.510, 0.739] | 2.170 [1.460, 3.227] |
| Where logic landed: new wired functions | 2.421 (3.706, 2.322, 1.229) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.989 (0.494, 0.761, 1.715) | 1.131 (0.972, 0.933, 1.497) | 0.832 [0.751, 0.922] | 2.604 [1.777, 3.816] |
| New wired functions | 0.551 (0.861, 0.522, 0.268) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.479 (1.183, 1.689, 1.564) | 1.338 (1.378, 1.283, 1.354) | 1.111 [0.965, 1.279] | 1.513 [1.080, 2.120] |
| Handed along: parameters of new called methods | 1.531 (1.233, 1.828, 1.531) | 1.564 (1.700, 1.522, 1.469) | 0.996 [0.822, 1.207] | 1.548 [0.990, 2.421] |
| Declared: injected parameters of new wired functions | 1.096 (1.633, 0.944, 0.709) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.902 (3.139, 3.028, 2.536) | 1.839 (1.956, 1.806, 1.754) | 1.594 [1.399, 1.816] | 0.807 [0.541, 1.202] |
| Handed along: values callers pass new methods | 0.037 (0.006, 0.061, 0.045) | 0.264 (0.206, 0.261, 0.326) | 0.136 [0.081, 0.230] | 5.426 [0.909, 32.400] |
| Introduced: parameters and locals | 5.835 (5.433, 5.972, 6.101) | 4.871 (4.661, 4.817, 5.143) | 1.194 [1.080, 1.320] | 0.943 [0.787, 1.131] |
| Introduced: fields left in existing classes | 0.458 (0.283, 0.533, 0.559) | 0.650 (0.472, 0.600, 0.886) | 0.708 [0.617, 0.812] | 0.884 [0.500, 1.562] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 6.04e-05
- officefloor: organisation's share of logic and organisation together 0.536 (539 checkpoints)
- spring: organisation's share of logic and organisation together 0.435 (535 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 108 (9) | 0.991, 0.988 (of 34659 and 30462) | 0.989, 0.986 (of 30369 and 26173) | 1.000, 1.000 (of 126 and 126) | 1.000 of 69, 1.000 of 30, 1.000 of 52 |
| spring | 108 (9) | 0.988, 0.976 (of 42219 and 38953) | 0.985, 0.970 (of 34649 and 31393) | 1.000, 1.000 (of 121 and 121) | 1.000 of 148, 1.000 of 84, 1.000 of 99 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.991, calls leaving the class 0.989; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 4127; its calls to a method with no body in the tree (an interface's) 4038; checkpoints read with the project's libraries on the classpath 108 of 108
- spring: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.988, calls leaving the class 0.985; the instrument's calls the compiler left unresolved (unverified) 5; the compiler's calls to an application method's name it could not resolve 3109; its calls to a method with no body in the tree (an interface's) 4202; checkpoints read with the project's libraries on the classpath 108 of 108

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method yes, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint yes, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | blind-202608100006 | 0 | `007523457ae3` |
| officefloor | blind-202608100006 | 1 | `8b3edf62f8be` |
| officefloor | blind-202608100006 | 2 | `ed29286eeb40` |
| officefloor | blind-202608100006 | 3 | `b0dd0c24d130` |
| officefloor | blind-202608100006 | 4 | `35e2882fd5ca` |
| officefloor | blind-202608100006 | 5 | `c1915e137507` |
| officefloor | blind-202608100006 | 6 | `579b3e1fac89` |
| officefloor | blind-202608100006 | 7 | `9b30ed047f72` |
| officefloor | blind-202608100006 | 8 | `df60e8738e9f` |
| officefloor | blind-202608100006 | 9 (excluded) | `b824bf9d48e7` |
| spring | blind-202608100006 | 0 | `280e67074964` |
| spring | blind-202608100006 | 1 | `e6bacca539cb` |
| spring | blind-202608100006 | 2 | `a908fee86e08` |
| spring | blind-202608100006 | 3 | `e7d218638ddd` |
| spring | blind-202608100006 | 4 | `c2ebe5286d3d` |
| spring | blind-202608100006 | 5 | `0474e8bfe01c` |
| spring | blind-202608100006 | 6 | `f452f243b198` |
| spring | blind-202608100006 | 7 | `321b60fc4e22` |
| spring | blind-202608100006 | 8 | `db02a39c2440` |
| spring | blind-202608100006 | 9 (excluded) | `b48eb0cc333b` |
