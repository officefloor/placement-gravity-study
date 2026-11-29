# petclinic-impact_gated-202609031757

Role: **secondary**. Chains: officefloor 10, spring 10.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | supported | 0.004 |
| H3 | secondary | supported | 0.008 |
| H4 | confirmatory | supported | 0.004 |
| H5 | confirmatory | not supported | 0.328 |
| H6 | secondary | supported | 0.002 |
| H7 | secondary | unresolved | 0.145 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 1)
- **Forced per checkpoint, function arm / methods arm: 0.322 [0.250, 0.415]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 4.130 [2.226, 9.032]** (one-sided p 1; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.261, spring 0.651; the methods arm's own rise over the stream 2.807 [1.007, 7.826]
- Reported, choice narrows at the class: 0.189 [0.085, 0.369] (n = 544; one-sided p 0.000999; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.189 [0.090, 0.400]
- Reported, methods arm at the class: 544 rows, 0.713 forced, 1.816 alternatives a row; over the thirds, forced 0.579, 0.784, 0.761; alternatives 2.799, 1.353, 1.423
- Reported, function arm at the class: 160 rows, 0.975 forced, 0.025 alternatives a row; over the thirds, forced 1, 0.949, 0.980; alternatives 0, 0.051, 0.020
- Reported, the function arm's ratio at the class: 1.820 [0.054, 61.647]; function arm / methods arm: 0.007 [0.000343, 0.136]
- Reported, choice narrows at the method: 4.602 [3.498, 6.217] (n = 578; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 4.602 [3.525, 6.007]
- Reported, methods arm at the method: 578 rows, 0.180 forced, 9.595 alternatives a row; over the thirds, forced 0.217, 0.181, 0.154; alternatives 4.928, 9.515, 12.867
- Reported, function arm at the method: 315 rows, 0.210 forced, 8.365 alternatives a row; over the thirds, forced 0.154, 0.302, 0.181; alternatives 5.442, 8.709, 9.056
- Reported, the function arm's ratio at the method: 1.672 [0.932, 3.000]; function arm / methods arm: 1.583 [1.018, 2.461]
- Reported, at the method by type alone over the whole tree (as first built): 2.539 [1.881, 3.427]; methods on a host's control flow, per arm: officefloor 39.168, spring 56.822; by type over the whole tree: officefloor 38.559, spring 24.488; calls to a name the application declares that were followed by their receiver's type: 0.861 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.673; method values of no declared type left out of the match: 2

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (1202 of 3474 problem and host rows, both arms; 859 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 10.397 [8.230, 13.519]** (cluster bootstrap; Wald: 10.397 [9.218, 11.728])
- **At the method (its values): 9.431 [7.620, 12.413]** (cluster bootstrap; Wald: 9.431 [7.917, 11.235])
- **A core value come back to, function arm / methods arm, at the class: 0.057 [0.009, 0.110]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 457 (1577 uses), function arm 75 (7 uses))
- **A core value come back to, function arm / methods arm, at the method: 0.281 [0.178, 0.405]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 531 (1718 uses), function arm 272 (76 uses))
- Reported, the function arm: class 1.292 [0.542, 3.079]; method 2.365 [1.569, 3.567]
- Reported, officefloor, how bound uses are spread: at the class 60 uses of 44 fields, 0.683 to a chain's three most used, 0.550 to fields no checkpoint introduced; of 292 fields introduced, 17 used by later bound code (0.058); at the method 580 uses of 437 values, 0.157 to the three most used, 0.291 to values no checkpoint introduced; of 3405 introduced, 316 used later (0.093)
- Reported, spring, how bound uses are spread: at the class 395 uses of 139 fields, 0.618 to a chain's three most used, 0.754 to fields no checkpoint introduced; of 395 fields introduced, 59 used by later bound code (0.149); at the method 789 uses of 435 values, 0.354 to the three most used, 0.725 to values no checkpoint introduced; of 2390 introduced, 179 used later (0.075)
- Reported, officefloor, the sinew shape at the class: 34 places, 60 uses; effective number of values 1.259 (over the thirds 1.500, 1.225, 1.156); the most used value's share 0.887; changes repeating a combination already used there 0.278 of 54
  - most used values: `JdbcOwnerRepositoryImpl` namedParameterJdbcTemplate 7; `OwnerMapper` ownerRepository 4; `Locality` UNKNOWN 2; `AuditOwnerCreated` SEQUENCE 2; `AuditOwnerCreated` SEQ 2
  - most used combinations: `JdbcOwnerRepositoryImpl` {namedParameterJdbcTemplate} 7; `OwnerMapper` {ownerRepository} 4; `JdbcOwnerRepositoryImpl` {namedParameterJdbcTemplate} 2; `JpaOwnerRepositoryImpl` {em} 2; `Locality` {UNKNOWN} 2
- Reported, officefloor, the sinew shape at the method: 228 places, 580 uses; effective number of values 1.851 (over the thirds 2.127, 1.696, 1.740); the most used value's share 0.700; changes repeating a combination already used there 0.125 of 329
  - most used values: `ValidateOwnerFields service` request 5; `ValidateOwnerFields service` errors 5; `CheckOwnerIdentityUnique service` existing 4; `RequireUniqueIdentity service` existing 4; `RequireUniqueIdentity service` existing 4
  - most used combinations: `ValidateOwnerFields service` {errors, request} 5; `CheckOwnerIdentityUnique service` {existing, owner} 3; `RequireUniqueIdentity service` {existing, request} 3; `CheckOwnerIdentityUnique service` {existing, owner} 3; `DetectPossibleDuplicate service` {existing, owner} 3
- Reported, spring, the sinew shape at the class: 53 places, 395 uses; effective number of values 1.879 (over the thirds 1.482, 2.288, 1.878); the most used value's share 0.824; changes repeating a combination already used there 0.594 of 347
  - most used values: `OwnerRestControllerV1` clinicService 21; `OwnerRestControllerV1` clinicService 20; `OwnerRestControllerV1` clinicService 18; `OwnerRestControllerV1` clinicService 17; `OwnerRestControllerV1` clinicService 17
  - most used combinations: `OwnerRestControllerV1` {clinicService} 19; `OwnerRestControllerV1` {clinicService} 18; `OwnerRestControllerV1` {clinicService} 18; `OwnerRestControllerV1` {clinicService} 16; `OwnerRestControllerV1` {clinicService} 16
- Reported, spring, the sinew shape at the method: 256 places, 789 uses; effective number of values 1.583 (over the thirds 1.426, 1.345, 1.648); the most used value's share 0.764; changes repeating a combination already used there 0.422 of 578
  - most used values: `OwnerRestControllerV1 addOwner` owner 22; `OwnerRestControllerV1 addOwner` owner 20; `OwnerRestControllerV1 addOwner` owner 19; `OwnerRestControllerV1 addOwner` owner 19; `OwnerRestControllerV1 addOwner` owner 19
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 17; `OwnerRestControllerV1 addOwner` {owner} 17; `OwnerRestControllerV1 addOwner` {owner} 16; `OwnerRestControllerV1 addOwner` {owner} 15; `OwnerRestControllerV1 addOwner` {owner} 15
- Reported, at the class on its fields only (as until 19 November 2026): 5.731 [5.057, 6.495]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 9.650 [8.557, 10.883]
- Reported, officefloor, the core's width at the class: 1.107 values a row (median 1, 75 rows); over the thirds of the stream 1.150, 1.087, 1.094
- Reported, spring, the core's width at the class: 1.300 values a row (median 1, 457 rows); over the thirds of the stream 1.246, 1.369, 1.296
- Reported, officefloor, the core's width at the method: 1.320 values a row (median 1, 272 rows); over the thirds of the stream 1.362, 1.333, 1.291
- Reported, spring, the core's width at the method: 1.303 values a row (median 1, 531 rows); over the thirds of the stream 1.198, 1.302, 1.436
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.130 [1.110, 1.151]; method 1.085 [0.992, 1.187]
- Reported, officefloor: 399 bound rows; at the class 0.634 fields stood by, 22 of 327 later intrusions bound to one of them (0.067); at the method 1.043 values stood by, 13 of 95 (0.137)
- Reported, officefloor, introduced there by the change: at the class 0.211 fields, 11 of 327 later intrusions bound to one of them (0.034), to one that stood by or was introduced 32 (0.098); at the method 1.286 values, 12 of 95 (0.126), to either 23 (0.242)
- Reported, spring: 914 bound rows; at the class 7.591 fields stood by, 3801 of 11550 later intrusions bound to one of them (0.329); at the method 1.108 values stood by, 508 of 2439 (0.208)
- Reported, spring, introduced there by the change: at the class 0.303 fields, 38 of 11550 later intrusions bound to one of them (0.003), to one that stood by or was introduced 3836 (0.332); at the method 1.346 values, 31 of 2439 (0.013), to either 538 (0.221)
- Reported, on log(1 + bystanders): class 1.291 [1.143, 1.439]; method 1.598 [1.159, 2.038]
- Reported, per value that stood by, the function arm: class 1.990 [1.452, 2.728]; method 1.839 [1.287, 2.630]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.119 [1.100, 1.138]; method 1.121 [1.043, 1.204]; in the function arm, class 2.263 [1.741, 2.941]; method 1.236 [0.912, 1.674]
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.935 [0.881, 0.993]; method 0.714 [0.640, 0.797]
- For information, the same on the problem's own lines: 1.080 [0.884, 1.320]
- Reported, per binding, any later change, bound or not: class 0.956 [0.903, 1.012]; method 0.673 [0.601, 0.754]
- Reported, per binding, existing hosts only: class 0.961 [0.910, 1.014]; method 0.719 [0.644, 0.803]
- Reported, per binding, without injected dependencies: class 0.789 [0.746, 0.834]; method 0.701 [0.625, 0.786]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 855 over 10 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.010 [0.004, 0.015]**
- **Within a class, the class's bystanders: 0.020 [0.016, 0.023]** (48 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.010 [0.001, 0.015]** (130 methods)
- Reported, within a place in the function arm: class 0.003 [-0.000662, 0.007]; method 0.002 [-0.003, 0.005]
- Reported, method bystanders -0.004 [-0.010, 0.001]; class bystanders 0.012 [0.008, 0.016]
- Reported, without injected dependencies 0.019 [0.013, 0.024]; without constants 0.001 [-0.004, 0.006]
- Reported, the function arm's slope: -0.005 [-0.012, 0.001]
- Reported, officefloor: 656 of 1687 runs need a pre-existing value (0.611 free); per such run, needed 1.457, bystanders 1.491 (method 1.145, class 0.346; without constants 1.178); over the thirds of the stream 1.713, 1.409, 1.446; fields left behind per addition 0.543; method values introduced per addition 6.176
- Reported, spring: 855 of 1420 runs need a pre-existing value (0.398 free); per such run, needed 1.408, bystanders 8.794 (method 1.287, class 7.508; without constants 6.131); over the thirds of the stream 5.785, 9.231, 10.955; fields left behind per addition 0.725; method values introduced per addition 4.187
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) -0.023 [-0.049, 0.002]; on the checkpoint index 0.004 [0.000571, 0.007]
- Reported, bindings in the function arm: on host size -0.082 [-0.123, -0.042]
- Reported, bindings at class level (methods arm): on class size -0.006 [-0.035, 0.023]
- Reported, bindings without injected dependencies: on host size -0.015 [-0.041, 0.011]; class level on class size -0.036 [-0.064, -0.008]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -1.288 [-1.412, -1.164]**
- **Their slope on the checkpoint index (interaction): -0.011 [-0.018, -0.004]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.090 [0.060, 0.131]; at the method 0.283 [0.204, 0.368]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.620 [0.565, 0.681]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 13.777 (Java 10.027, wiring 3.750); spring 21.292 (Java 21.292, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.447 [1.327, 1.584]; per checkpoint: officefloor 2.482 (Java 2.050, wiring 0.432); spring 1.715 (Java 1.715, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.057 [0.009, 0.110]; at the method 0.281 [0.178, 0.405]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.344 (7 uses of 83 values in 75 rows), periphery 0.472; at the method core 0.929 (76 uses of 359 values in 272 rows), periphery 0.344
- Reported, spring, uses per 100 values and later checkpoints: at the class core 8.982 (1577 uses of 594 values in 457 rows), periphery 1.042; at the method core 9.108 (1718 uses of 692 values in 531 rows), periphery 0.869
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.300, wiring files changed again 0.388
- Reported, spring: per checkpoint, classes its bound code goes back into 0.930, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.323 [0.273, 0.382]; with wiring files 0.740 [0.652, 0.841]
- Reported, bystanders without injected dependencies: arm -0.695 [-0.871, -0.518], slope -0.021 [-0.025, -0.017]
- Reported, the needed values, function arm against methods arm: -0.022 [-0.048, 0.005] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 5.5 positions -0.460 [-0.504, -0.417]; slope on host size -0.053 [-0.097, -0.009]
- Reported, the arm difference in bindings at a host of 10 positions -0.492 [-0.544, -0.439]; 25 positions -0.540 [-0.623, -0.458]; 50 positions -0.577 [-0.687, -0.467]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.124 [1.042, 1.211], in band: yes
- Reported, the ratio of the totals: 0.892
- Wiring growth: slope -0.004, interval [-0.006793553764934704, -0.0018005001389274796], against: no
- Wiring concentration: largest file 0.149, against: no
- Reported, bindings without parameters: arm -0.307 [-0.352, -0.262], slope -0.016 [-0.061, 0.029]
- Reported, bindings without injected dependencies: arm -0.397 [-0.441, -0.353], slope -0.061 [-0.106, -0.017]
- Reported, trajectory of the bindings (arm × checkpoint): 0.002 [-0.000737, 0.004]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **not supported** (p 0.164)
- **Weighted links added, function arm / methods arm, for the same logic: 0.802 [0.732, 0.876]** (one-sided p 0.000999; cluster bootstrap); Wald: 0.802 [0.730, 0.881]
- **The gap over the stream (arm × checkpoint index): 0.868 [0.608, 1.153]** (one-sided p 0.164; cluster bootstrap); Wald: 0.868 [0.660, 1.141]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 0.791 [0.713, 0.878], over the stream 0.829 [0.625, 1.101]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 0.910 [0.848, 0.977], over the stream 0.751 [0.591, 0.952]
- Weight added a checkpoint: officefloor 14.077, spring 15.232; links added: officefloor 6.712, spring 6.811; logic added: officefloor 9.184, spring 7.099
- Reported, call links weighed: function arm / methods arm 0.734 [0.652, 0.827], over the stream 0.924 [0.680, 1.256]; a checkpoint officefloor 11.945, spring 13.590
- Reported, state links weighed: function arm / methods arm 0.711 [0.601, 0.842], over the stream 0.819 [0.541, 1.239]; a checkpoint officefloor 0.813, spring 1.038
- Reported, constant links weighed: function arm / methods arm 0.829 [0.652, 1.055], over the stream 1.566 [0.901, 2.723]; a checkpoint officefloor 0.533, spring 0.604
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 0.785, spring 0
- Reported, lost links weighed: function arm / methods arm 0.791 [0.605, 1.035], over the stream 0.361 [0.159, 0.818]; a checkpoint officefloor 5.267, spring 6.724
- Reported, without the logic in the model: arm 0.876 [0.787, 0.974], over the stream 0.933 [0.706, 1.234]; the methods arm's own rise over the stream 4.017 [2.108, 7.655]; links per e-fold logic 1.446 [1.340, 1.560]
- Reported, officefloor: 587 checkpoints; links added a checkpoint 6.712 (call 4.586, state 0.813, constant 0.533, flow 0.780; lost 2.468); over the thirds 4.915, 6.770, 8.572; links per position of logic 0.731; the tree's links per method at the end 1.798
  - weighed: 14.077 a checkpoint (call 11.945, state 0.813, constant 0.533, flow 0.785; lost 5.267); per position of logic 1.533; wiring edges whose weight could not be read from the Java (weighed 1) 3 of 458
  - its call links by caller: from wired functions 3.056, from other methods 1.530 (over the thirds 0.260, 1.625, 2.786); within the caller's class 0.763, across classes 3.823
- Reported, spring: 586 checkpoints; links added a checkpoint 6.811 (call 5.169, state 1.038, constant 0.604, flow 0.000; lost 2.811); over the thirds 4.285, 7.240, 9.065; links per position of logic 0.959; the tree's links per method at the end 1.828
  - weighed: 15.232 a checkpoint (call 13.590, state 1.038, constant 0.604, flow 0.000; lost 6.724); per position of logic 2.146; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 5.169 (over the thirds 2.995, 5.400, 7.258); within the caller's class 2.155, across classes 3.014

## H6, shape does not draw code in

- **not above** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 861), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 913); reported, two-sided (0.800 to 1.250): outside
  - s1_long (method): 0.690 [0.554, 0.858], one-sided p 0.002 (two-sided TOST p 0.868)
  - s4_cognitive (method): 0.624 [0.536, 0.716], one-sided p 0.000999 (two-sided TOST p 1.000)
  - m_cyclomatic (method): 0.619 [0.513, 0.717], one-sided p 0.000999 (two-sided TOST p 1.000)
  - The class measures are not tested here: later arrivals in 58 distinct classes (at least 10 needed), the busiest holding 0.856 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over m_cyclomatic, m_fanout, s1_long, s4_cognitive; wholly above the margin: m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s1_long 0.987 [0.802, 1.214]; s4_cognitive 0.618 [0.550, 0.693]; s5_class_gini 0.630 [0.556, 0.713]
- Reported, that block on class-level intrusion: s1_long 0.769 [0.685, 0.863]; s4_cognitive 0.893 [0.844, 0.946]; s5_class_gini 1.354 [1.266, 1.448]
- Reported, that block without the problem terms, the bindings and the bystanders: s1_long 3.227 [2.270, 4.588]; s4_cognitive 1.084 [0.935, 1.256]; s5_class_gini 0.497 [0.418, 0.591]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 3.013 [2.492, 3.644]; c_cbo 1.371 [1.096, 1.715]; c_fanout 1.371 [1.096, 1.715]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 0.768 [0.572, 1.029], at the class 1.013 [0.895, 1.145]; left out by the variation rule: s2_stuck ({'officefloor': 2, 'spring': 43})
- Reported, junction × arm (s3_junction): 0.347 [0.198, 0.609]
- Reported, junction × arm (s3_junction_injection_aware): 0.984 [0.531, 1.823]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **unresolved** (unresolved)
- **Forced: 1.071 [0.842, 1.362]** (n = 538, poisson; one-sided p below the margin 0.145)
- Reported, forced by binding with no alternative (H1's): 1.212 [0.923, 1.591]; forced without the change's size: 2.229 [1.708, 2.910]
- Reported, the spread's rise over the stream (end against start): all units 0.917 [0.637, 1.320] (n = 538, poisson); forced units 1.158 [0.758, 1.770] (n = 324, poisson); unforced units 0.451 [0.223, 0.914] (n = 214, nbinom2)
- Reported, methods arm: 538 units, 1.571 existing classes a unit (1.745 with new ones), 0.467 in more than one; units with a forced placement 0.602, their classes 1.725 against 1.336; over the thirds, all 1.583, 1.522, 1.609; forced 1.658, 1.716, 1.808; unforced 1.439, 1.247, 1.350
- Reported, function arm: 413 units, 1.910 existing classes a unit (2.562 with new ones), 0.419 in more than one; units with a forced placement 0.153, their classes 3.159 against 1.686; over the thirds, all 1.500, 1.605, 2.530; forced 2.500, 2.278, 3.879; unforced 1.380, 1.515, 2.147
- Reported, the function arm: forced 1.561 [1.213, 2.008]; rise 2.742 [1.870, 4.022]; function arm / methods arm: 0.613 [0.434, 0.866]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 2570.000 positions; forced 0.097, chosen 0.070, unbound 0.832; forced over the thirds 0.089, 0.089, 0.109
- spring arm: 4003.000 positions; forced 0.387, chosen 0.035, unbound 0.578; forced over the thirds 0.412, 0.371, 0.382

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.097, package 0.019, protected 0.006, public 0.032, unbound 0.846
- spring arm: private 0.387, package 0.006, protected 0.004, public 0.019, unbound 0.584

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 250.000 positions forced (0.097 of the growth, 92 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 1550.000 positions forced (0.387 of the growth, 480 placements); own private members 0.638; injected only 0.362 (another class already holds the dependencies 0.297, none yet 0.065)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 1001 calls added over 590 units; in units with a forced placement 68 (0.068), in the others 599; between existing classes changed together 58 (0.058), of it in forced units 8 (0.008)
- spring arm: 580 calls added over 590 units; in units with a forced placement 369 (0.636), in the others 174; between existing classes changed together 109 (0.188), of it in forced units 84 (0.145)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 6.355 [5.120, 7.889] (52 pairs, 291 rows)
- officefloor arm: 656 pairs of classes changed together, 90 more than once; of those, coupling rose in 8 and fell in 1
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609031757/chain2), changed together 4 times, calls between them 3 → 10
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609031757/chain0), changed together 3 times, calls between them 3 → 10
  - candidate for redistribution: `ApplyOwner` and `Owner` (officefloor/blind-202609031757/chain5), changed together 3 times, calls between them 1 → 2
  - candidate for redistribution: `BuildOwner` and `Owner` (officefloor/blind-202609031757/chain4), changed together 3 times, calls between them 0 → 1
  - candidate for redistribution: `BuildOwner` and `Owner` (officefloor/blind-202609031757/chain5), changed together 3 times, calls between them 0 → 1
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609031757/chain4), changed together 2 times, calls between them 6 → 7
  - candidate for redistribution: `CheckOwnerHouseholdUnique` and `Owner` (officefloor/blind-202609031757/chain5), changed together 2 times, calls between them 1 → 2
  - candidate for redistribution: `DetectPossibleDuplicate` and `IdentityKey` (officefloor/blind-202609031757/chain3), changed together 2 times, calls between them 0 → 1
- spring arm: 147 pairs of classes changed together, 52 more than once; of those, coupling rose in 28 and fell in 3
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain6), changed together 20 times, calls between them 3 → 13
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain3), changed together 17 times, calls between them 3 → 20
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain7), changed together 16 times, calls between them 2 → 23
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain0), changed together 16 times, calls between them 3 → 19
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain9), changed together 15 times, calls between them 4 → 18
  - candidate for redistribution: `Owner` and `OwnerDerivations` (spring/blind-202609031757/chain6), changed together 12 times, calls between them 7 → 19
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain5), changed together 12 times, calls between them 3 → 15
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain8), changed together 12 times, calls between them 2 → 12
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain1), changed together 11 times, calls between them 3 → 9
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain2), changed together 11 times, calls between them 3 → 7

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 68: contained 14 (0.206), problem or reuse 12 (0.176), other 42 (0.618)
  - calls of forced changes: problem 2, reuse 50, other 50
  - calls of unforced changes: problem 0, reuse 616, other 423
- spring arm, forced class rows 374: contained 77 (0.206), problem or reuse 135 (0.361), other 162 (0.433)
  - calls of forced changes: problem 48, reuse 627, other 251
  - calls of unforced changes: problem 0, reuse 294, other 159

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 29 classes with two or more forced changes; flagged 17, of which 4 with groups changed with different classes
  - `ExceptionControllerAdvice` (spring/blind-202609031757/chain4, at 18): groups ERROR_INVALID_REQUEST, detailBuild() | conflict(); changed with different classes: no
  - `ExceptionControllerAdvice` (spring/blind-202609031757/chain8, at 18): groups ERROR_INVALID_REQUEST, detailBuild() | errorResponse(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain0, at 44): groups clinicService, normalizeName() | addressNormalizer; changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain1, at 22): groups clinicService | rejectDailyRegistrationLimitReached(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain2, at 43): groups addressNormalizer, clinicService, normalizeIdentity() | ownerMapper; changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain3, at 22): groups clinicService, normalizeHouseholdField() | countOwnersRegisteredOn(), toBusinessDay(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain4, at 36): groups clinicService, equalsIgnoreCase(), telephoneNormalizer | emailNormalizer, existingOwnerMatches(), identityKey(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain5, at 51): groups clinicService | buildIdentityKey(), findPossibleDuplicate(), rejectHouseholdDuplicate(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain7, at 12): groups clinicService | collapseWhitespace(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/blind-202609031757/chain8, at 32): groups clinicService, collapseWhitespace(), emailNormalizer, findHouseholdMembers() | identityKeyResolver; changed with different classes: no
- spring arm, concentrate: 144 pairs changed together, 31 at least three times; flagged 9
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain6): changed together 20 times, the same data 0.526
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain7): changed together 16 times, the same data 0.533
  - `Owner` and `OwnerDerivations` (spring/blind-202609031757/chain6): changed together 12 times, the same data 0.636
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609031757/chain8): changed together 12 times, the same data 0.545
  - `OwnerMapper` and `OwnerRestControllerV1` (spring/blind-202609031757/chain4): changed together 6 times, the same data 0.600
  - `IdentityKeyResolver` and `OwnerRestControllerV1` (spring/blind-202609031757/chain8): changed together 4 times, the same data 1.000
  - `CityRegionResolver` and `OwnerMapper` (spring/blind-202609031757/chain2): changed together 3 times, the same data 1.000
  - `OwnerMapper` and `OwnerRegistrar` (spring/blind-202609031757/chain2): changed together 3 times, the same data 1.000
  - `HouseholdNormalizer` and `OwnerRestControllerV1` (spring/blind-202609031757/chain9): changed together 3 times, the same data 1.000
- officefloor arm, split: 19 classes with two or more forced changes; flagged 1, of which 0 with groups changed with different classes
  - `IdentityKeys` (officefloor/blind-202609031757/chain8, at 60): groups build() | normalizeEmail(); changed with different classes: no
- officefloor arm, concentrate: 651 pairs changed together, 37 at least three times; flagged 0

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.739 [0.697, 0.780] (1732 classes); within a class as it grows 0.758 [0.633, 0.882] (274 classes, 729 changes)
  - surface a change added, forced against unforced at the same methods added: 0.082 [-0.247, 0.410]; forced 0.471 calls for 0.471 methods; unforced 0.461 calls for 0.620 methods
- spring arm: exponent across the classes of the last tree 0.768 [0.711, 0.826] (704 classes); within a class as it grows 0.721 [0.627, 0.815] (80 classes, 805 changes)
  - surface a change added, forced against unforced at the same methods added: 0.333 [0.168, 0.499]; forced 0.850 calls for 0.904 methods; unforced 0.622 calls for 1.195 methods
- Ripple, officefloor arm, forced, opened: 52 new calls; 4 reach a method changed later, 4 later changes, 1 of them changing the caller too (0.250; by chance 0.053; ratio 4.714)
- Ripple, officefloor arm, forced, existing: 50 new calls; 10 reach a method changed later, 10 later changes, 2 of them changing the caller too (0.200; by chance 0.066; ratio 3.045)
- Ripple, officefloor arm, unforced, opened: 423 new calls; 48 reach a method changed later, 59 later changes, 11 of them changing the caller too (0.186; by chance 0.093; ratio 1.998)
- Ripple, officefloor arm, unforced, existing: 616 new calls; 17 reach a method changed later, 19 later changes, 2 of them changing the caller too (0.105; by chance 0.082; ratio 1.278)
- Ripple, spring arm, forced, opened: 268 new calls; 25 reach a method changed later, 43 later changes, 26 of them changing the caller too (0.605; by chance 0.636; ratio 0.951)
- Ripple, spring arm, forced, existing: 658 new calls; 13 reach a method changed later, 17 later changes, 13 of them changing the caller too (0.765; by chance 0.694; ratio 1.101)
- Ripple, spring arm, unforced, opened: 159 new calls; 21 reach a method changed later, 30 later changes, 12 of them changing the caller too (0.400; by chance 0.658; ratio 0.608)
- Ripple, spring arm, unforced, existing: 294 new calls; 10 reach a method changed later, 13 later changes, 8 of them changing the caller too (0.615; by chance 0.418; ratio 1.474)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 80 at the end; blocks 5.025, volume a block 4.071, largest block 0.616, internal links a block 0.513; growth exponent 0.453 [0.374, 0.560] (71 containers that grew)
- officefloor, class, rest: 1652 at the end; blocks 2.153, volume a block 3.097, largest block 0.866, internal links a block 0.237; growth exponent 0.250 [0.176, 0.328] (181 containers that grew)
- officefloor, class, all: 1732 at the end; blocks 2.286, volume a block 3.142, largest block 0.855, internal links a block 0.250; growth exponent 0.378 [0.315, 0.453] (252 containers that grew)
- officefloor, flow, concentrations: 11 at the end; blocks 25.182, volume a block 5.658, largest block 0.169, internal links a block 1.232; growth exponent 0.626 [0.530, 0.724] (11 containers that grew)
- officefloor, flow, rest: 490 at the end; blocks 2.384, volume a block 2.336, largest block 0.697, internal links a block 0.883; growth exponent 0.244 [0.033, 0.393] (62 containers that grew)
- officefloor, flow, all: 501 at the end; blocks 2.884, volume a block 2.409, largest block 0.685, internal links a block 0.891; growth exponent 0.523 [0.430, 0.601] (73 containers that grew)
- spring, class, concentrations: 65 at the end; blocks 19.308, volume a block 4.205, largest block 0.325, internal links a block 0.787; growth exponent 0.754 [0.613, 0.920] (62 containers that grew)
- spring, class, rest: 639 at the end; blocks 4.358, volume a block 3.797, largest block 0.583, internal links a block 0.627; growth exponent 0.586 [0.490, 0.734] (28 containers that grew)
- spring, class, all: 704 at the end; blocks 5.739, volume a block 3.835, largest block 0.559, internal links a block 0.642; growth exponent 0.729 [0.612, 0.855] (90 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 552 units in 10 repositories; private share 0.384 of 2380.000 introduced; forced share 0.097; opened per class row 0.808 (735 rows); class methods mean 8.188, median 2.000; splits per unit 0.002; median tokens 33094.500
- officefloor, below 200k: 552 units in 10 repositories; private share 0.384 of 2380.000 introduced; forced share 0.097; opened per class row 0.808 (735 rows); class methods mean 8.188, median 2.000; splits per unit 0.002; median tokens 33094.500
- spring, all: 550 units in 10 repositories; private share 0.554 of 2147.000 introduced; forced share 0.387; opened per class row 0.790 (806 rows); class methods mean 23.359, median 21.000; splits per unit 0.000; median tokens 29864.000
- spring, below 200k: 550 units in 10 repositories; private share 0.554 of 2147.000 introduced; forced share 0.387; opened per class row 0.790 (806 rows); class methods mean 23.359, median 21.000; splits per unit 0.000; median tokens 29864.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 547, spring 859
  - H1, placements with no other place, at the class: half-way 0.322 [0.251, 0.420], rise 4.130 [2.248, 8.968] (a checkpoint: officefloor 0.261, spring 0.651)
  - the same at the method (reported under every rule): half-way 1.458 [1.128, 1.884], rise 3.621 [1.723, 7.609] (a checkpoint: officefloor 0.285, spring 0.174)
  - H4, later intrusion at the class: 0.102 [0.078, 0.133]
  - H4, later intrusion at the method: 0.440 [0.347, 0.545]
  - H2, uses of a core value at the class: 0.057 [0.006, 0.113] (core records: function 75, methods 457)
  - H2, uses of a core value at the method: 0.452 [0.340, 0.585] (core records: function 486, methods 531)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 343, spring 859
  - H1, placements with no other place, at the class: half-way 0.322 [0.252, 0.410], rise 4.130 [2.089, 8.163] (a checkpoint: officefloor 0.261, spring 0.651)
  - the same at the method (reported under every rule): half-way 0.559 [0.400, 0.781], rise 5.366 [1.915, 15.041] (a checkpoint: officefloor 0.111, spring 0.174)
  - H4, later intrusion at the class: 0.090 [0.061, 0.134]
  - H4, later intrusion at the method: 0.283 [0.204, 0.392]
  - H2, uses of a core value at the class: 0.057 [0.023, 0.142] (core records: function 75, methods 457)
  - H2, uses of a core value at the method: 0.281 [0.196, 0.402] (core records: function 272, methods 531)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 341, spring 713
  - H1, placements with no other place, at the class: half-way 0.341 [0.267, 0.438], rise 4.172 [2.299, 8.568] (a checkpoint: officefloor 0.261, spring 0.614)
  - the same at the method (reported under every rule): half-way 0.975 [0.658, 1.444], rise 1.929 [0.528, 7.048] (a checkpoint: officefloor 0.111, spring 0.104)
  - H4, later intrusion at the class: 0.100 [0.064, 0.148]
  - H4, later intrusion at the method: 0.331 [0.245, 0.417]
  - H2, uses of a core value at the class: 0.154 [1.48e-09, 0.334] (core records: function 75, methods 284)
  - H2, uses of a core value at the method: 0.281 [0.171, 0.415] (core records: function 272, methods 491)

## Reported readings: choice, formation, review

- Choice, officefloor: 15 of 58 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.670, median distinct hosts 14.500
- Choice, spring: 7 of 60 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.908, median distinct hosts 12.500
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far 0.063 [-0.425, 0.551] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far -0.070 [-0.251, 0.111] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.179 [0.023, 0.335] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.111 [-0.044, 0.266] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 861): later intrusion per value that stood by, size held fixed, 0.986 [0.974, 0.998] (predicted above 1); per log of size, with what stood by held fixed, 2.627 [2.421, 2.851]; size alone 2.575 [2.376, 2.791]; within arms, bystanders 0.983 [0.972, 0.995] and size 2.533 [2.343, 2.739]; Spearman's rho of size with what stood by: pooled 0.872, officefloor 0.408, spring 0.723
- Size or data, at the method (both arms pooled, no arm term, n = 1202): later intrusion per value that stood by, size held fixed, 0.877 [0.823, 0.934] (predicted above 1); per log of size, with what stood by held fixed, 4.051 [3.336, 4.920]; size alone 3.146 [2.715, 3.645]; within arms, bystanders 0.882 [0.832, 0.935] and size 3.925 [3.254, 4.735]; Spearman's rho of size with what stood by: pooled 0.799, officefloor 0.709, spring 0.821
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share 0.097 [-0.6862745098039216, 0.7261081981828944] over 10 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.079 [-0.7232704402515723, 0.803921568627451] over 10 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 5507 placed, 393 lost track of (7.1%)
- Own lines followed, spring: 4271 placed, 945 lost track of (22.1%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 399 | 0.827 | 0.165 | 0.008 | 0.758 (n 333) | 0.588 | 0.825 (n 395) | 0.558 | 0.586 | 0.204 |
| officefloor | unbound | 1496 | 0.152 | 0.326 | 0.523 | 0.588 (n 228) | 0.431 | 0.796 (n 708) | 0.724 | 0.670 | 0.452 |
| spring | bound | 914 | 0.687 | 0.313 | 0.000 | 0.654 (n 628) | 0.801 | 0.903 (n 914) | 0.893 | 0.414 | 0.586 |
| spring | unbound | 802 | 0.052 | 0.721 | 0.227 | 0.603 (n 42) | 0.799 | 0.907 (n 619) | 0.874 | 0.203 | -0.010 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.165 [0.077, 0.351] (shares {'officefloor': 0.477272727272727, 'spring': 0.773067331670823}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (913 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s1_long | method | long: 26 or more code lines | 861 | 0.690 [0.554, 0.858] | 0.002 | below |
| s4_cognitive | method | Campbell 2018, cognitive complexity | 861 | 0.624 [0.536, 0.716] | 0.000999 | below |
| c_gini | class | concentration of the class's positions (Gini) | 913 | 0.935 [0.881, 0.993] | 5.29e-16 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 855 | 0.619 [0.513, 0.717] | 0.000999 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 861 | 0.681 [0.612, 0.758] | 6.3e-21 | below |
| m_nesting | method | deepest nested block (CK) | 855 | 0.662 [0.603, 0.726] | 6.55e-30 | below |
| m_fanout | method | fan-out (CK) | 855 | 3.013 [2.492, 3.644] | 1.000 | above |
| m_halstead | method | Halstead 1977, volume | 861 | 1.407 [1.011, 1.957] | 0.722 | reaches above |
| m_mi (reversed) | method | Maintainability Index | 855 | 0.712 [0.486, 1.044] | 0.008 | below |
| m_duplicated | method | clone lines (jscpd) | 861 | 0.556 [0.355, 0.872] | 0.002 | below |
| c_wmc † | class | Chidamber and Kemerer 1994 (CK) | 907 | 2.248 [1.916, 2.636] | 1.000 | above |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 907 | 0.968 [0.889, 1.055] | 5.06e-07 | below |
| c_tcc (reversed) † | class | Bieman and Kang 1995 (CK) | 664 | 1.059 [0.982, 1.142] | 0.000151 | below |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 907 | 1.371 [1.096, 1.715] | 0.752 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 907 | 0.958 [0.790, 1.164] | 0.012 | below |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | 907 | 1.016 [0.819, 1.262] | 0.058 | reaches above |
| c_fanout | class | fan-out (CK) | 907 | 1.371 [1.096, 1.715] | 0.752 | reaches above |
| c_imports | class | import count (PMD) | 913 | 1.479 [1.184, 1.846] | 0.894 | reaches above |
| c_halstead | class | Halstead 1977, volume | 913 | 0.823 [0.537, 1.260] | 0.053 | reaches above |
| c_mi (reversed) | class | Maintainability Index | 907 | 0.800 [0.625, 1.025] | 0.002 | below |
| c_duplicated † | class | clone lines (jscpd) | 913 | 2.192 [1.946, 2.469] | 1.000 | above |

**Read the class rows with care.** Later arrivals fall in 58 distinct classes here, and the busiest holds 0.856 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): m_demeter ({'officefloor': 0, 'spring': 0}), c_god_class ({'officefloor': 0, 'spring': 329}), c_data_class ({'officefloor': 0, 'spring': 5}), c_demeter ({'officefloor': 0, 'spring': 0}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 9.224 (7.980, 9.840, 9.863) | 7.166 (6.270, 7.605, 7.633) | 1.287 [1.172, 1.412] | 1.032 [0.860, 1.238] |
| Organisation in bodies (positions) | 0.658 (0.710, 0.675, 0.589) | 0.688 (0.750, 0.710, 0.602) | 0.957 [0.791, 1.157] | 0.968 [0.583, 1.610] |
| Declarations (lines outside bodies) | 8.184 (7.435, 8.330, 8.797) | 5.851 (5.790, 5.580, 6.189) | 1.401 [1.223, 1.605] | 1.070 [0.891, 1.285] |
| Wiring (lines) | 1.893 (2.320, 1.975, 1.376) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 10.735 (10.465, 10.980, 10.761) | 6.539 (6.540, 6.290, 6.791) | 1.626 [1.431, 1.848] | 0.924 [0.766, 1.115] |
| Imports (lines) | 4.477 (5.615, 4.280, 3.523) | 0.856 (0.965, 0.805, 0.796) | 5.610 [4.408, 7.140] | 0.673 [0.496, 0.914] |
| Where logic landed: methods that existed | 2.216 (1.270, 2.205, 3.188) | 2.258 (2.015, 2.060, 2.709) | 0.845 [0.761, 0.938] | 2.319 [1.593, 3.377] |
| Where logic landed: new called methods | 4.588 (3.340, 5.150, 5.284) | 4.908 (4.255, 5.545, 4.923) | 0.809 [0.665, 0.985] | 1.654 [1.126, 2.431] |
| Where logic landed: new wired functions | 2.420 (3.370, 2.485, 1.391) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.940 (0.545, 0.765, 1.518) | 1.124 (0.960, 1.005, 1.413) | 0.832 [0.757, 0.914] | 2.345 [1.615, 3.406] |
| New wired functions | 0.519 (0.750, 0.530, 0.274) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.425 (1.240, 1.490, 1.548) | 1.272 (1.190, 1.275, 1.352) | 1.132 [0.991, 1.293] | 1.101 [0.766, 1.582] |
| Handed along: parameters of new called methods | 1.476 (1.245, 1.585, 1.599) | 1.367 (1.455, 1.335, 1.311) | 1.125 [0.915, 1.382] | 1.496 [1.088, 2.056] |
| Declared: injected parameters of new wired functions | 1.047 (1.465, 0.925, 0.746) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.802 (2.965, 2.810, 2.629) | 1.639 (1.720, 1.625, 1.571) | 1.752 [1.502, 2.044] | 0.862 [0.662, 1.122] |
| Handed along: values callers pass new methods | 0.044 (0.040, 0.060, 0.030) | 0.250 (0.180, 0.285, 0.286) | 0.169 [0.110, 0.260] | 0.600 [0.141, 2.555] |
| Introduced: parameters and locals | 5.710 (5.600, 5.845, 5.685) | 3.864 (3.830, 3.995, 3.765) | 1.492 [1.344, 1.656] | 0.999 [0.831, 1.202] |
| Introduced: fields left in existing classes | 0.509 (0.285, 0.620, 0.624) | 0.674 (0.555, 0.645, 0.827) | 0.756 [0.663, 0.862] | 1.408 [0.828, 2.394] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 0.696
- officefloor: organisation's share of logic and organisation together 0.538 (597 checkpoints)
- spring: organisation's share of logic and organisation together 0.477 (596 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 120 (10) | 0.991, 0.984 (of 39040 and 34516) | 0.989, 0.982 (of 34362 and 29838) | 1.000, 1.000 (of 166 and 166) | 1.000 of 93, 1.000 of 23, 1.000 of 56 |
| spring | 120 (10) | 0.985, 0.977 (of 47845 and 44067) | 0.984, 0.971 (of 39020 and 35325) | 1.000, 0.936 (of 131 and 140) | 1.000 of 168, 1.000 of 91, 1.000 of 93 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.991, calls leaving the class 0.989; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 4525; its calls to a method with no body in the tree (an interface's) 4483; checkpoints read with the project's libraries on the classpath 120 of 120
- spring: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.985, calls leaving the class 0.984; the instrument's calls the compiler left unresolved (unverified) 5; the compiler's calls to an application method's name it could not resolve 3277; its calls to a method with no body in the tree (an interface's) 4705; checkpoints read with the project's libraries on the classpath 120 of 120

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method yes, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint yes, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | blind-202609031757 | 0 | `52e337a62e42` |
| officefloor | blind-202609031757 | 1 | `f5ee97786232` |
| officefloor | blind-202609031757 | 2 | `55ec90668f82` |
| officefloor | blind-202609031757 | 3 | `b6d7827ef2e2` |
| officefloor | blind-202609031757 | 4 | `5aad385ff4d0` |
| officefloor | blind-202609031757 | 5 | `de6d8c55f469` |
| officefloor | blind-202609031757 | 6 | `4e9d3b8900a6` |
| officefloor | blind-202609031757 | 7 | `47c647135568` |
| officefloor | blind-202609031757 | 8 | `4dcf0c4c5c75` |
| officefloor | blind-202609031757 | 9 | `5f93c02a8669` |
| spring | blind-202609031757 | 0 | `08bc1c2fb2e9` |
| spring | blind-202609031757 | 1 | `6e53ab550d32` |
| spring | blind-202609031757 | 2 | `65a2bd006c15` |
| spring | blind-202609031757 | 3 | `13e5aa17a8d1` |
| spring | blind-202609031757 | 4 | `42a22206511f` |
| spring | blind-202609031757 | 5 | `bb6185bbf57e` |
| spring | blind-202609031757 | 6 | `993d3bc1d800` |
| spring | blind-202609031757 | 7 | `72834f2935a9` |
| spring | blind-202609031757 | 8 | `18b6070bbe42` |
| spring | blind-202609031757 | 9 | `c53c9d9588d3` |
