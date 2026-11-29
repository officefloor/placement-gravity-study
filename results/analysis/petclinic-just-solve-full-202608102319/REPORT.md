# petclinic-just-solve-full-202608102319

Role: **secondary**. Chains: officefloor 10, spring 10.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | supported | 0.004 |
| H3 | secondary | supported | 0.000999 |
| H4 | confirmatory | supported | 0.004 |
| H5 | confirmatory | reversed | 1.000 |
| H6 | secondary | supported | 0.000999 |
| H7 | secondary | unresolved | 0.423 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 1)
- **Forced per checkpoint, function arm / methods arm: 0.309 [0.222, 0.406]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 6.778 [3.840, 13.468]** (one-sided p 1; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.245, spring 0.612; the methods arm's own rise over the stream 1.884 [1.244, 2.854]
- Reported, choice narrows at the class: 0.242 [0.147, 0.394] (n = 520; one-sided p 0.000999; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.242 [0.122, 0.480]
- Reported, methods arm at the class: 520 rows, 0.698 forced, 1.767 alternatives a row; over the thirds, forced 0.637, 0.739, 0.725; alternatives 2.374, 1.652, 1.295
- Reported, function arm at the class: 146 rows, 1 forced, 0 alternatives a row; over the thirds, forced 1, 1, 1; alternatives 0, 0, 0
- Reported, the function arm's ratio at the class: not estimated (every placement forced); function arm / methods arm: 1.26e-09 [0, –]
- Reported, choice narrows at the method: 4.667 [3.596, 6.222] (n = 547; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 4.667 [3.459, 6.297]
- Reported, methods arm at the method: 547 rows, 0.269 forced, 7.667 alternatives a row; over the thirds, forced 0.350, 0.266, 0.203; alternatives 3.893, 7.981, 10.585
- Reported, function arm at the method: 267 rows, 0.213 forced, 9.165 alternatives a row; over the thirds, forced 0.170, 0.306, 0.183; alternatives 5.245, 9.125, 10.648
- Reported, the function arm's ratio at the method: 2.483 [1.340, 4.602]; function arm / methods arm: 1.620 [1.015, 2.586]
- Reported, at the method by type alone over the whole tree (as first built): 2.610 [1.881, 3.621]; methods on a host's control flow, per arm: officefloor 48.644, spring 48.483; by type over the whole tree: officefloor 31.423, spring 23.750; calls to a name the application declares that were followed by their receiver's type: 0.863 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.698; method values of no declared type left out of the match: 18

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (1093 of 3428 problem and host rows, both arms; 797 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 14.006 [11.400, 17.422]** (cluster bootstrap; Wald: 14.006 [12.380, 15.844])
- **At the method (its values): 12.012 [8.301, 18.829]** (cluster bootstrap; Wald: 12.012 [10.052, 14.354])
- **A core value come back to, function arm / methods arm, at the class: 0.101 [0.016, 0.187]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 435 (2306 uses), function arm 74 (20 uses))
- **A core value come back to, function arm / methods arm, at the method: 0.355 [0.219, 0.538]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 504 (3357 uses), function arm 236 (87 uses))
- Reported, the function arm: class 2.092 [1.143, 3.829]; method 2.740 [1.779, 4.220]
- Reported, officefloor, how bound uses are spread: at the class 62 uses of 43 fields, 0.677 to a chain's three most used, 0.468 to fields no checkpoint introduced; of 265 fields introduced, 17 used by later bound code (0.064); at the method 550 uses of 397 values, 0.162 to the three most used, 0.235 to values no checkpoint introduced; of 3355 introduced, 307 used later (0.092)
- Reported, spring, how bound uses are spread: at the class 388 uses of 108 fields, 0.755 to a chain's three most used, 0.799 to fields no checkpoint introduced; of 417 fields introduced, 48 used by later bound code (0.115); at the method 841 uses of 389 values, 0.435 to the three most used, 0.527 to values no checkpoint introduced; of 2700 introduced, 269 used later (0.100)
- Reported, officefloor, the sinew shape at the class: 21 places, 62 uses; effective number of values 1.774 (over the thirds 2.200, 4.269, 1.394); the most used value's share 0.818; changes repeating a combination already used there 0.239 of 46
  - most used values: `Owner` registrationDate 4; `Owner` email 4; `Owner` registrationDate 4; `Owner` email 4; `OwnerCreatedEvent` SEQUENCE 2
  - most used combinations: `Owner` {registrationDate} 4; `Owner` {registrationDate} 4; `Owner` {email} 2; `OwnerCreatedEvent` {EVENT} 2; `OwnerCreatedEvent` {OWNER_CREATED} 2
- Reported, officefloor, the sinew shape at the method: 183 places, 550 uses; effective number of values 2.065 (over the thirds 2.242, 1.797, 1.974); the most used value's share 0.648; changes repeating a combination already used there 0.121 of 281
  - most used values: `ValidateOwnerFields service` request 5; `ValidateOwnerFields service` errors 5; `ValidateOwnerFields service` errors 4; `EnsureUniqueIdentity service` existing 4; `RespondWithOwnerCreated service` owner 4
  - most used combinations: `ValidateOwnerFields service` {errors, request} 5; `RespondWithOwnerCreated service` {dto, owner} 4; `ValidateOwnerFields service` {errors, request} 3; `ValidateOwnerFields service` {errors, request} 2; `ValidateOwnerFields service` {errors, request} 2
- Reported, spring, the sinew shape at the class: 41 places, 388 uses; effective number of values 1.814 (over the thirds 1.535, 2.255, 1.757); the most used value's share 0.819; changes repeating a combination already used there 0.694 of 333
  - most used values: `OwnerRestControllerV1` clinicService 26; `OwnerRestControllerV1` clinicService 23; `OwnerRestControllerV1` clinicService 22; `OwnerRestControllerV1` clinicService 21; `OwnerRestControllerV1` clinicService 19
  - most used combinations: `OwnerRestControllerV1` {clinicService} 24; `OwnerRestControllerV1` {clinicService} 21; `OwnerRestControllerV1` {clinicService} 20; `OwnerRestControllerV1` {clinicService} 20; `OwnerRestControllerV1` {clinicService} 17
- Reported, spring, the sinew shape at the method: 179 places, 841 uses; effective number of values 1.830 (over the thirds 1.567, 1.572, 1.957); the most used value's share 0.717; changes repeating a combination already used there 0.450 of 547
  - most used values: `OwnerRestControllerV1 addOwner` owner 31; `OwnerRestControllerV1 addOwner` owner 31; `OwnerRestControllerV1 addOwner` owner 31; `OwnerRestControllerV1 addOwner` owner 27; `OwnerRestControllerV1 addOwner` owner 27
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 25; `OwnerRestControllerV1 addOwner` {owner} 21; `OwnerRestControllerV1 addOwner` {owner} 20; `OwnerRestControllerV1 addOwner` {owner} 19; `OwnerRestControllerV1 addOwner` {owner} 17
- Reported, at the class on its fields only (as until 19 November 2026): 9.037 [7.858, 10.393]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 12.984 [11.476, 14.689]
- Reported, officefloor, the core's width at the class: 1.284 values a row (median 1, 74 rows); over the thirds of the stream 1.300, 1.346, 1.214
- Reported, spring, the core's width at the class: 1.375 values a row (median 1, 435 rows); over the thirds of the stream 1.315, 1.376, 1.469
- Reported, officefloor, the core's width at the method: 1.424 values a row (median 1, 236 rows); over the thirds of the stream 1.491, 1.419, 1.394
- Reported, spring, the core's width at the method: 1.470 values a row (median 1, 504 rows); over the thirds of the stream 1.350, 1.415, 1.656
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.172 [1.140, 1.204]; method 1.069 [1.004, 1.138]
- Reported, officefloor: 341 bound rows; at the class 1.815 fields stood by, 62 of 340 later intrusions bound to one of them (0.182); at the method 1.238 values stood by, 10 of 100 (0.100)
- Reported, officefloor, introduced there by the change: at the class 0.194 fields, 3 of 340 later intrusions bound to one of them (0.009), to one that stood by or was introduced 65 (0.191); at the method 0.988 values, 12 of 100 (0.120), to either 20 (0.200)
- Reported, spring: 857 bound rows; at the class 8.422 fields stood by, 3698 of 10971 later intrusions bound to one of them (0.337); at the method 2.560 values stood by, 938 of 4480 (0.209)
- Reported, spring, introduced there by the change: at the class 0.357 fields, 34 of 10971 later intrusions bound to one of them (0.003), to one that stood by or was introduced 3728 (0.340); at the method 1.776 values, 115 of 4480 (0.026), to either 1034 (0.231)
- Reported, on log(1 + bystanders): class 1.722 [1.502, 1.942]; method 1.904 [1.452, 2.356]
- Reported, per value that stood by, the function arm: class 1.183 [1.045, 1.339]; method 2.473 [1.433, 4.268]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.163 [1.134, 1.193]; method 1.048 [0.996, 1.102]; in the function arm, class 1.172 [1.041, 1.320]; method 1.698 [1.160, 2.487]
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.972 [0.930, 1.015]; method 0.875 [0.814, 0.939]
- For information, the same on the problem's own lines: 1.180 [1.065, 1.306]
- Reported, per binding, any later change, bound or not: class 0.982 [0.939, 1.026]; method 0.884 [0.824, 0.948]
- Reported, per binding, existing hosts only: class 0.984 [0.949, 1.021]; method 0.893 [0.833, 0.958]
- Reported, per binding, without injected dependencies: class 0.883 [0.844, 0.924]; method 0.819 [0.756, 0.886]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 853 over 10 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.023 [0.020, 0.025]**
- **Within a class, the class's bystanders: 0.022 [0.020, 0.025]** (30 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.018 [0.014, 0.022]** (89 methods)
- Reported, within a place in the function arm: class 0.005 [0.000599, 0.012]; method 0.00087 [-0.003, 0.004]
- Reported, method bystanders 0.007 [-0.001, 0.016]; class bystanders 0.023 [0.020, 0.025]
- Reported, without injected dependencies 0.032 [0.028, 0.037]; without constants 0.012 [0.007, 0.017]
- Reported, the function arm's slope: -0.005 [-0.013, 0.004]
- Reported, officefloor: 582 of 1574 runs need a pre-existing value (0.630 free); per such run, needed 1.497, bystanders 2.144 (method 1.220, class 0.924; without constants 1.893); over the thirds of the stream 1.784, 2.727, 2.007; fields left behind per addition 0.490; method values introduced per addition 6.040
- Reported, spring: 853 of 1446 runs need a pre-existing value (0.410 free); per such run, needed 1.501, bystanders 12.045 (method 3.192, class 8.852; without constants 7.374); over the thirds of the stream 5.973, 11.743, 18.334; fields left behind per addition 0.766; method values introduced per addition 4.966
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) 0.015 [-0.013, 0.043]; on the checkpoint index 0.000878 [-0.003, 0.005]
- Reported, bindings in the function arm: on host size -0.047 [-0.095, 0.001]
- Reported, bindings at class level (methods arm): on class size -0.019 [-0.067, 0.028]
- Reported, bindings without injected dependencies: on host size 0.026 [-0.002, 0.054]; class level on class size -0.037 [-0.078, 0.004]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -1.474 [-1.635, -1.313]**
- **Their slope on the checkpoint index (interaction): -0.023 [-0.027, -0.018]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.096 [0.056, 0.149]; at the method 0.274 [0.179, 0.392]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.605 [0.537, 0.684]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 14.783 (Java 9.792, wiring 4.992); spring 23.220 (Java 23.220, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.436 [1.353, 1.523]; per checkpoint: officefloor 2.343 (Java 1.860, wiring 0.483); spring 1.632 (Java 1.632, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.101 [0.016, 0.187]; at the method 0.355 [0.219, 0.538]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.795 (20 uses of 95 values in 74 rows), periphery 0.403; at the method core 1.096 (87 uses of 336 values in 236 rows), periphery 0.407
- Reported, spring, uses per 100 values and later checkpoints: at the class core 12.220 (2306 uses of 598 values in 435 rows), periphery 1.192; at the method core 15.620 (3357 uses of 741 values in 504 rows), periphery 1.310
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.267, wiring files changed again 0.442
- Reported, spring: per checkpoint, classes its bound code goes back into 0.912, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.293 [0.245, 0.349]; with wiring files 0.777 [0.684, 0.882]
- Reported, bystanders without injected dependencies: arm -1.075 [-1.290, -0.860], slope -0.032 [-0.036, -0.028]
- Reported, the needed values, function arm against methods arm: -0.026 [-0.057, 0.005] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 8.7 positions -0.421 [-0.475, -0.367]; slope on host size -0.060 [-0.110, -0.011]
- Reported, the arm difference in bindings at a host of 10 positions -0.430 [-0.486, -0.374]; 25 positions -0.485 [-0.568, -0.403]; 50 positions -0.527 [-0.638, -0.417]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.050 [0.955, 1.162], in band: yes
- Reported, the ratio of the totals: 0.876
- Wiring growth: slope -0.007, interval [-0.008452347874409558, -0.005312586829674909], against: no
- Wiring concentration: largest file 0.160, against: no
- Reported, bindings without parameters: arm -0.250 [-0.313, -0.187], slope -0.072 [-0.123, -0.020]
- Reported, bindings without injected dependencies: arm -0.355 [-0.409, -0.301], slope -0.075 [-0.125, -0.026]
- Reported, trajectory of the bindings (arm × checkpoint): 0.003 [0.000118, 0.005]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **reversed** (p 1)
- **Weighted links added, function arm / methods arm, for the same logic: 1.288 [1.138, 1.454]** (one-sided p 1; cluster bootstrap); Wald: 1.288 [1.144, 1.451]
- **The gap over the stream (arm × checkpoint index): 1.645 [1.385, 1.920]** (one-sided p 1; cluster bootstrap); Wald: 1.645 [1.351, 2.003]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.310 [1.168, 1.470], over the stream 1.661 [1.357, 2.033]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.386 [1.247, 1.541], over the stream 1.270 [1.062, 1.519]
- Weight added a checkpoint: officefloor 12.431, spring 8.854; links added: officefloor 6.341, spring 4.345; logic added: officefloor 9.262, spring 8.602
- Reported, call links weighed: function arm / methods arm 1.217 [1.048, 1.413], over the stream 2.001 [1.585, 2.527]; a checkpoint officefloor 10.089, spring 7.340
- Reported, state links weighed: function arm / methods arm 0.971 [0.766, 1.230], over the stream 0.931 [0.525, 1.651]; a checkpoint officefloor 1.056, spring 1.029
- Reported, constant links weighed: function arm / methods arm 0.819 [0.608, 1.104], over the stream 2.028 [1.050, 3.917]; a checkpoint officefloor 0.412, spring 0.485
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 0.874, spring 0
- Reported, lost links weighed: function arm / methods arm 2.783 [2.153, 3.597], over the stream 0.393 [0.188, 0.822]; a checkpoint officefloor 4.307, spring 2.041
- Reported, without the logic in the model: arm 1.355 [1.153, 1.592], over the stream 1.818 [1.458, 2.267]; the methods arm's own rise over the stream 1.322 [0.671, 2.603]; links per e-fold logic 1.926 [1.794, 2.068]
- Reported, officefloor: 587 checkpoints; links added a checkpoint 6.341 (call 4.002, state 1.056, constant 0.412, flow 0.871; lost 2.208); over the thirds 5.265, 6.325, 7.508; links per position of logic 0.685; the tree's links per method at the end 1.806
  - weighed: 12.431 a checkpoint (call 10.089, state 1.056, constant 0.412, flow 0.874; lost 4.307); per position of logic 1.342; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 511
  - its call links by caller: from wired functions 2.910, from other methods 1.092 (over the thirds 0.195, 1.240, 1.893); within the caller's class 0.734, across classes 3.267
- Reported, spring: 583 checkpoints; links added a checkpoint 4.345 (call 2.830, state 1.029, constant 0.485, flow 0.000; lost 0.930); over the thirds 4.050, 4.150, 4.880; links per position of logic 0.505; the tree's links per method at the end 1.845
  - weighed: 8.854 a checkpoint (call 7.340, state 1.029, constant 0.485, flow 0.000; lost 2.041); per position of logic 1.029; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 2.830 (over the thirds 2.620, 2.485, 3.437); within the caller's class 1.165, across classes 1.666

## H6, shape does not draw code in

- **not above** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 787), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 843); reported, two-sided (0.800 to 1.250): outside
  - s1_long (method): 0.659 [0.519, 0.836], one-sided p 0.000999 (two-sided TOST p 0.910)
  - s4_cognitive (method): 0.629 [0.512, 0.729], one-sided p 0.000999 (two-sided TOST p 0.999)
  - m_cyclomatic (method): 0.629 [0.535, 0.747], one-sided p 0.000999 (two-sided TOST p 0.999)
  - The class measures are not tested here: later arrivals in 36 distinct classes (at least 10 needed), the busiest holding 0.839 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over m_cyclomatic, m_fanout, s1_long, s4_cognitive; wholly above the margin: m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s1_long 0.805 [0.643, 1.007]; s4_cognitive 0.747 [0.659, 0.846]; s5_class_gini 0.514 [0.444, 0.595]
- Reported, that block on class-level intrusion: s1_long 0.747 [0.664, 0.841]; s4_cognitive 0.992 [0.932, 1.056]; s5_class_gini 1.022 [0.946, 1.104]
- Reported, that block without the problem terms, the bindings and the bystanders: s1_long 4.168 [3.056, 5.684]; s4_cognitive 1.098 [0.937, 1.288]; s5_class_gini 0.473 [0.388, 0.577]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 5.018 [4.123, 6.108]; c_cbo 1.120 [0.954, 1.315]; c_fanout 1.120 [0.954, 1.315]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 1.079 [0.761, 1.529], at the class 1.010 [0.891, 1.146]; left out by the variation rule: s2_stuck ({'officefloor': 1, 'spring': 50})
- Reported, junction × arm (s3_junction): 0.199 [0.110, 0.357]
- Reported, junction × arm (s3_junction_injection_aware): 0.483 [0.251, 0.930]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **unresolved** (unresolved)
- **Forced: 1.207 [0.899, 1.620]** (n = 543, nbinom2; one-sided p below the margin 0.423)
- Reported, forced by binding with no alternative (H1's): 1.033 [0.774, 1.380]; forced without the change's size: 3.537 [2.617, 4.779]
- Reported, the spread's rise over the stream (end against start): all units 0.799 [0.554, 1.152] (n = 543, nbinom2); forced units 0.905 [0.605, 1.355] (n = 298, nbinom2); unforced units 0.508 [0.200, 1.291] (n = 245, nbinom2)
- Reported, methods arm: 543 units, 1.527 existing classes a unit (1.669 with new ones), 0.449 in more than one; units with a forced placement 0.549, their classes 1.782 against 1.216; over the thirds, all 1.643, 1.490, 1.459; forced 1.793, 1.793, 1.756; unforced 1.308, 1.210, 1.172
- Reported, function arm: 408 units, 1.779 existing classes a unit (2.368 with new ones), 0.387 in more than one; units with a forced placement 0.167, their classes 2.721 against 1.591; over the thirds, all 1.473, 1.367, 2.426; forced 2.500, 1.909, 3.324; unforced 1.347, 1.273, 2.158
- Reported, the function arm: forced 1.492 [1.178, 1.888]; rise not estimated (standard error not computed: x); function arm / methods arm: 0.436 [0.302, 0.631]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 2690.000 positions; forced 0.096, chosen 0.039, unbound 0.865; forced over the thirds 0.091, 0.101, 0.093
- spring arm: 5220.000 positions; forced 0.361, chosen 0.028, unbound 0.612; forced over the thirds 0.429, 0.374, 0.295

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.096, package 0.006, public 0.022, unbound 0.877
- spring arm: private 0.361, protected 0.003, public 0.020, unbound 0.615

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 258.000 positions forced (0.096 of the growth, 99 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 1883.000 positions forced (0.361 of the growth, 469 placements); own private members 0.668; injected only 0.332 (another class already holds the dependencies 0.323, none yet 0.010)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 891 calls added over 590 units; in units with a forced placement 43 (0.048), in the others 535; between existing classes changed together 38 (0.043), of it in forced units 8 (0.009)
- spring arm: 359 calls added over 590 units; in units with a forced placement 265 (0.738), in the others 93; between existing classes changed together 71 (0.198), of it in forced units 57 (0.159)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 3.774 [2.987, 4.770] (40 pairs, 287 rows)
- officefloor arm: 596 pairs of classes changed together, 60 more than once; of those, coupling rose in 4 and fell in 2
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/full-202608102319/chain4), changed together 4 times, calls between them 3 → 12
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/full-202608102319/chain0), changed together 3 times, calls between them 3 → 7
  - candidate for redistribution: `ApplyOwner` and `Owner` (officefloor/full-202608102319/chain9), changed together 2 times, calls between them 1 → 2
  - candidate for redistribution: `EnsureUniqueIdentity` and `Owner` (officefloor/full-202608102319/chain9), changed together 2 times, calls between them 1 → 2
- spring arm: 90 pairs of classes changed together, 40 more than once; of those, coupling rose in 21 and fell in 0
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain7), changed together 19 times, calls between them 3 → 14
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain4), changed together 17 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain2), changed together 17 times, calls between them 3 → 7
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain8), changed together 15 times, calls between them 4 → 17
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain3), changed together 15 times, calls between them 3 → 9
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain9), changed together 14 times, calls between them 3 → 9
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain5), changed together 13 times, calls between them 3 → 12
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain6), changed together 12 times, calls between them 4 → 11
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain1), changed together 11 times, calls between them 3 → 5
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain0), changed together 9 times, calls between them 4 → 7

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 69: contained 18 (0.261), problem or reuse 12 (0.174), other 39 (0.565)
  - calls of forced changes: problem 2, reuse 45, other 41
  - calls of unforced changes: problem 0, reuse 598, other 353
- spring arm, forced class rows 353: contained 87 (0.246), problem or reuse 119 (0.337), other 147 (0.416)
  - calls of forced changes: problem 18, reuse 407, other 215
  - calls of unforced changes: problem 0, reuse 232, other 96

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 29 classes with two or more forced changes; flagged 12, of which 6 with groups changed with different classes
  - `OwnerRestControllerV1` (spring/full-202608102319/chain0, at 8): groups clinicService | normalizeTelephone(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/full-202608102319/chain1, at 56): groups clinicService, collapse(), findPossibleDuplicate(), householdId(), identityKey(), isBlank(), normalizeAddress(), ownerMapper | customerCode(), deduplicateMemberId(), deriveRegion(), memberId(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/full-202608102319/chain3, at 60): groups clinicService, findHouseholdMembers(), findPossibleDuplicate(), normalizeForHousehold(), ownerMapper | householdId(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/full-202608102319/chain5, at 32): groups clinicService, normalizeForComparison() | generateCustomerCode(); changed with different classes: yes
  - `OwnerRestControllerV1` (spring/full-202608102319/chain6, at 8): groups clinicService | normalizeTelephone(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/full-202608102319/chain7, at 36): groups clinicService | collapse(), sha256Hex(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/full-202608102319/chain8, at 12): groups clinicService | collapse(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/full-202608102319/chain9, at 32): groups clinicService, findHouseholdMembers(), normalizeForComparison() | generateCustomerCode(); changed with different classes: yes
  - `Owner` (spring/full-202608102319/chain3, at 24): groups address, city, telephone | email, namesakeCount; changed with different classes: no
  - `Owner` (spring/full-202608102319/chain4, at 27): groups address, city, telephone | email, namesakeCount; changed with different classes: yes
- spring arm, concentrate: 90 pairs changed together, 31 at least three times; flagged 12
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain7): changed together 19 times, the same data 0.500
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain3): changed together 15 times, the same data 0.571
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain9): changed together 14 times, the same data 0.615
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain5): changed together 13 times, the same data 0.667
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain6): changed together 12 times, the same data 0.636
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain1): changed together 11 times, the same data 0.700
  - `Owner` and `OwnerRestControllerV1` (spring/full-202608102319/chain0): changed together 9 times, the same data 0.500
  - `OwnerMapper` and `OwnerRestControllerV1` (spring/full-202608102319/chain0): changed together 6 times, the same data 1.000
  - `OwnerMapper` and `OwnerRestControllerV1` (spring/full-202608102319/chain1): changed together 6 times, the same data 0.800
  - `OwnerMapper` and `OwnerRestControllerV1` (spring/full-202608102319/chain5): changed together 6 times, the same data 0.800
- officefloor arm, split: 18 classes with two or more forced changes; flagged 4, of which 2 with groups changed with different classes
  - `AssignHousehold` (officefloor/full-202608102319/chain2, at 60): groups householdId() | sha256hex(); changed with different classes: no
  - `Owner` (officefloor/full-202608102319/chain3, at 39): groups email, householdId, namesakeCount, telephone | registrationDate; changed with different classes: yes
  - `Owner` (officefloor/full-202608102319/chain2, at 39): groups email, householdId, namesakeCount, telephone | registrationDate; changed with different classes: yes
  - `OwnerCreatedEvent` (officefloor/full-202608102319/chain8, at 60): groups OWNER_CREATED, SEQUENCE | quote(); changed with different classes: no
- officefloor arm, concentrate: 587 pairs changed together, 15 at least three times; flagged 0

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.697 [0.654, 0.741] (1698 classes); within a class as it grows 0.657 [0.539, 0.775] (256 classes, 668 changes)
  - surface a change added, forced against unforced at the same methods added: -0.267 [-0.533, -0.002]; forced 0.188 calls for 0.594 methods; unforced 0.514 calls for 0.745 methods
- spring arm: exponent across the classes of the last tree 0.777 [0.717, 0.837] (652 classes); within a class as it grows 0.647 [0.558, 0.737] (58 classes, 801 changes)
  - surface a change added, forced against unforced at the same methods added: 0.429 [0.305, 0.553]; forced 0.722 calls for 0.856 methods; unforced 0.400 calls for 1.250 methods
- Ripple, officefloor arm, forced, opened: 41 new calls; 3 reach a method changed later, 7 later changes, 0 of them changing the caller too (0.000; by chance 0.083; ratio 0.000)
- Ripple, officefloor arm, forced, existing: 47 new calls; 8 reach a method changed later, 8 later changes, 0 of them changing the caller too (0.000; by chance 0.063; ratio 0.000)
- Ripple, officefloor arm, unforced, opened: 353 new calls; 33 reach a method changed later, 44 later changes, 3 of them changing the caller too (0.068; by chance 0.077; ratio 0.887)
- Ripple, officefloor arm, unforced, existing: 598 new calls; 16 reach a method changed later, 19 later changes, 0 of them changing the caller too (0.000; by chance 0.055; ratio 0.000)
- Ripple, spring arm, forced, opened: 228 new calls; 12 reach a method changed later, 23 later changes, 15 of them changing the caller too (0.652; by chance 0.658; ratio 0.991)
- Ripple, spring arm, forced, existing: 412 new calls; 11 reach a method changed later, 13 later changes, 10 of them changing the caller too (0.769; by chance 0.699; ratio 1.100)
- Ripple, spring arm, unforced, opened: 96 new calls; 3 reach a method changed later, 5 later changes, 3 of them changing the caller too (0.600; by chance 0.601; ratio 0.998)
- Ripple, spring arm, unforced, existing: 232 new calls; 1 reach a method changed later, 1 later changes, 0 of them changing the caller too (0.000; by chance 0.655; ratio 0.000)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 64 at the end; blocks 7.594, volume a block 5.226, largest block 0.602, internal links a block 0.655; growth exponent 0.486 [0.386, 0.617] (57 containers that grew)
- officefloor, class, rest: 1634 at the end; blocks 2.093, volume a block 3.123, largest block 0.860, internal links a block 0.258; growth exponent 0.263 [0.184, 0.353] (173 containers that grew)
- officefloor, class, all: 1698 at the end; blocks 2.300, volume a block 3.202, largest block 0.850, internal links a block 0.273; growth exponent 0.364 [0.294, 0.441] (230 containers that grew)
- officefloor, flow, concentrations: 9 at the end; blocks 33.444, volume a block 6.136, largest block 0.119, internal links a block 1.056; growth exponent 0.726 [0.710, 0.744] (9 containers that grew)
- officefloor, flow, rest: 491 at the end; blocks 2.393, volume a block 2.398, largest block 0.696, internal links a block 0.888; growth exponent 0.262 [0.080, 0.339] (75 containers that grew)
- officefloor, flow, all: 500 at the end; blocks 2.952, volume a block 2.465, largest block 0.686, internal links a block 0.891; growth exponent 0.513 [0.408, 0.597] (84 containers that grew)
- spring, class, concentrations: 47 at the end; blocks 22.617, volume a block 5.832, largest block 0.291, internal links a block 0.942; growth exponent 0.760 [0.633, 0.870] (43 containers that grew)
- spring, class, rest: 605 at the end; blocks 4.519, volume a block 3.568, largest block 0.570, internal links a block 0.672; growth exponent 1.422 [1.410, 1.430] (8 containers that grew)
- spring, class, all: 652 at the end; blocks 5.824, volume a block 3.731, largest block 0.550, internal links a block 0.692; growth exponent 0.772 [0.644, 0.888] (51 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 551 units in 10 repositories; private share 0.396 of 2279.000 introduced; forced share 0.096; opened per class row 0.871 (676 rows); class methods mean 10.827, median 2.000; splits per unit 0.000; median tokens 33089.000
- officefloor, below 200k: 551 units in 10 repositories; private share 0.396 of 2279.000 introduced; forced share 0.096; opened per class row 0.871 (676 rows); class methods mean 10.827, median 2.000; splits per unit 0.000; median tokens 33089.000
- spring, all: 551 units in 10 repositories; private share 0.523 of 1678.000 introduced; forced share 0.361; opened per class row 0.783 (801 rows); class methods mean 23.075, median 22.000; splits per unit 0.000; median tokens 30001.000
- spring, below 200k: 551 units in 10 repositories; private share 0.523 of 1678.000 introduced; forced share 0.361; opened per class row 0.783 (801 rows); class methods mean 23.075, median 22.000; splits per unit 0.000; median tokens 30001.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 472, spring 797
  - H1, placements with no other place, at the class: half-way 0.309 [0.214, 0.405], rise 6.778 [3.825, 14.028] (a checkpoint: officefloor 0.245, spring 0.612)
  - the same at the method (reported under every rule): half-way 0.792 [0.537, 1.170], rise 6.593 [3.082, 14.103] (a checkpoint: officefloor 0.245, spring 0.248)
  - H4, later intrusion at the class: 0.101 [0.066, 0.147]
  - H4, later intrusion at the method: 0.324 [0.249, 0.420]
  - H2, uses of a core value at the class: 0.101 [0.015, 0.194] (core records: function 74, methods 435)
  - H2, uses of a core value at the method: 0.346 [0.254, 0.470] (core records: function 424, methods 504)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 296, spring 797
  - H1, placements with no other place, at the class: half-way 0.309 [0.240, 0.398], rise 6.778 [3.037, 15.129] (a checkpoint: officefloor 0.245, spring 0.612)
  - the same at the method (reported under every rule): half-way 0.371 [0.231, 0.594], rise 7.178 [2.622, 19.647] (a checkpoint: officefloor 0.095, spring 0.248)
  - H4, later intrusion at the class: 0.096 [0.061, 0.149]
  - H4, later intrusion at the method: 0.274 [0.184, 0.408]
  - H2, uses of a core value at the class: 0.101 [0.050, 0.201] (core records: function 74, methods 435)
  - H2, uses of a core value at the method: 0.355 [0.214, 0.588] (core records: function 236, methods 504)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 296, spring 674
  - H1, placements with no other place, at the class: half-way 0.309 [0.222, 0.399], rise 6.778 [3.801, 13.532] (a checkpoint: officefloor 0.245, spring 0.612)
  - the same at the method (reported under every rule): half-way 0.633 [0.363, 1.103], rise 2.146 [0.711, 6.478] (a checkpoint: officefloor 0.095, spring 0.147)
  - H4, later intrusion at the class: 0.103 [0.063, 0.160]
  - H4, later intrusion at the method: 0.317 [0.200, 0.479]
  - H2, uses of a core value at the class: 0.287 [0.042, 0.506] (core records: function 74, methods 277)
  - H2, uses of a core value at the method: 0.381 [0.204, 0.644] (core records: function 236, methods 473)

## Reported readings: choice, formation, review

- Choice, officefloor: 12 of 58 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.458, median distinct hosts 14.500
- Choice, spring: 7 of 59 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.917, median distinct hosts 9
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far -0.191 [-0.773, 0.392] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far 0.050 [-0.117, 0.217] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.109 [-0.063, 0.280] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.111 [-0.053, 0.274] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 787): later intrusion per value that stood by, size held fixed, 0.986 [0.973, 0.998] (predicted above 1); per log of size, with what stood by held fixed, 2.395 [2.153, 2.665]; size alone 2.318 [2.093, 2.567]; within arms, bystanders 0.984 [0.972, 0.997] and size 2.264 [2.048, 2.502]; Spearman's rho of size with what stood by: pooled 0.907, officefloor 0.439, spring 0.825
- Size or data, at the method (both arms pooled, no arm term, n = 1093): later intrusion per value that stood by, size held fixed, 0.969 [0.934, 1.006] (predicted above 1); per log of size, with what stood by held fixed, 4.380 [3.622, 5.297]; size alone 4.007 [3.427, 4.685]; within arms, bystanders 0.969 [0.935, 1.005] and size 3.931 [3.256, 4.746]; Spearman's rho of size with what stood by: pooled 0.852, officefloor 0.654, spring 0.898
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share 0.164 [-0.5649559982256086, 0.8136645962732919] over 10 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.685 [-0.05660377358490566, 0.9876543209876543] over 10 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 5537 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 5155 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 341 | 0.842 | 0.138 | 0.021 | 0.768 (n 294) | 0.631 | 0.857 (n 334) | 0.564 | 0.601 | 0.350 |
| officefloor | unbound | 1538 | 0.133 | 0.332 | 0.535 | 0.541 (n 205) | 0.407 | 0.799 (n 707) | 0.736 | 0.644 | 0.556 |
| spring | bound | 857 | 0.672 | 0.327 | 0.001 | 0.814 (n 577) | 0.893 | 0.921 (n 856) | 0.922 | 0.558 | 0.561 |
| spring | unbound | 821 | 0.035 | 0.773 | 0.191 | 0.756 (n 29) | 0.874 | 0.940 (n 664) | 0.906 | 0.443 | -0.234 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.154 [0.084, 0.283] (shares {'officefloor': 0.464889466840052, 'spring': 0.808769792935445}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (843 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s1_long | method | long: 26 or more code lines | 787 | 0.659 [0.519, 0.836] | 0.000999 | below |
| s4_cognitive | method | Campbell 2018, cognitive complexity | 787 | 0.629 [0.512, 0.729] | 0.000999 | below |
| c_gini † | class | concentration of the class's positions (Gini) | 843 | 0.740 [0.696, 0.786] | 8.68e-47 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 781 | 0.629 [0.535, 0.747] | 0.000999 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 787 | 0.740 [0.643, 0.853] | 5.41e-10 | below |
| m_nesting | method | deepest nested block (CK) | 781 | 0.652 [0.591, 0.719] | 2.49e-28 | below |
| m_fanout | method | fan-out (CK) | 781 | 5.018 [4.123, 6.108] | 1 | above |
| m_halstead | method | Halstead 1977, volume | 787 | 3.010 [1.957, 4.631] | 1.000 | above |
| m_mi (reversed) | method | Maintainability Index | 781 | 0.747 [0.467, 1.194] | 0.035 | below |
| m_duplicated | method | clone lines (jscpd) | 787 | 0.396 [0.250, 0.628] | 2.1e-05 | below |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 838 | 0.894 [0.697, 1.147] | 0.013 | below |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 838 | 1.019 [0.936, 1.109] | 3.84e-05 | below |
| c_tcc (reversed) | class | Bieman and Kang 1995 (CK) | 657 | 1.449 [1.095, 1.918] | 0.807 | reaches above |
| c_cbo † | class | Chidamber and Kemerer 1994 (CK) | 838 | 1.120 [0.954, 1.315] | 0.130 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 838 | 1.188 [0.980, 1.441] | 0.333 | reaches above |
| c_dit † | class | Chidamber and Kemerer 1994 (CK) | 838 | 1.158 [1.099, 1.220] | 0.008 | below |
| c_fanout † | class | fan-out (CK) | 838 | 1.120 [0.954, 1.315] | 0.130 | reaches above |
| c_imports † | class | import count (PMD) | 843 | 0.884 [0.778, 1.003] | 3.61e-06 | below |
| c_halstead † | class | Halstead 1977, volume | 843 | 0.135 [0.101, 0.181] | 3.42e-36 | below |
| c_mi (reversed) | class | Maintainability Index | 838 | 0.767 [0.583, 1.009] | 0.002 | below |
| c_god_class | class | Lanza and Marinescu 2006 (PMD) | 843 | 0.979 [0.910, 1.054] | 2.49e-08 | below |
| c_duplicated † | class | clone lines (jscpd) | 843 | 2.108 [1.898, 2.341] | 1 | above |

**Read the class rows with care.** Later arrivals fall in 36 distinct classes here, and the busiest holds 0.839 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): m_demeter ({'officefloor': 1, 'spring': 0}), c_data_class ({'officefloor': 8, 'spring': 9}), c_demeter ({'officefloor': 1, 'spring': 0}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 9.275 (7.895, 9.665, 10.279) | 8.693 (7.470, 8.580, 10.078) | 1.070 [0.987, 1.160] | 0.986 [0.833, 1.167] |
| Organisation in bodies (positions) | 0.834 (0.995, 0.860, 0.645) | 0.766 (0.855, 0.820, 0.617) | 1.084 [0.876, 1.341] | 0.875 [0.431, 1.778] |
| Declarations (lines outside bodies) | 7.816 (7.555, 7.525, 8.376) | 6.201 (6.305, 6.190, 6.104) | 1.244 [1.088, 1.424] | 1.112 [0.913, 1.353] |
| Wiring (lines) | 2.054 (2.665, 2.145, 1.340) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 10.704 (11.215, 10.530, 10.360) | 6.966 (7.160, 7.010, 6.720) | 1.502 [1.309, 1.723] | 0.921 [0.751, 1.129] |
| Imports (lines) | 4.687 (5.800, 4.425, 3.822) | 0.710 (1.045, 0.600, 0.477) | 7.131 [5.443, 9.344] | 1.633 [1.106, 2.410] |
| Where logic landed: methods that existed | 2.000 (1.075, 1.815, 3.127) | 2.528 (2.370, 2.230, 3.000) | 0.644 [0.570, 0.728] | 3.258 [2.162, 4.908] |
| Where logic landed: new called methods | 4.672 (3.325, 5.115, 5.589) | 6.165 (5.100, 6.350, 7.078) | 0.638 [0.548, 0.742] | 1.712 [1.141, 2.567] |
| Where logic landed: new wired functions | 2.603 (3.495, 2.735, 1.563) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.836 (0.490, 0.635, 1.391) | 1.022 (1.000, 0.850, 1.223) | 0.818 [0.726, 0.921] | 4.144 [2.579, 6.660] |
| New wired functions | 0.559 (0.810, 0.570, 0.294) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.315 (1.140, 1.320, 1.487) | 1.223 (1.260, 1.160, 1.249) | 1.085 [0.936, 1.257] | 1.575 [1.125, 2.205] |
| Handed along: parameters of new called methods | 1.315 (1.195, 1.295, 1.457) | 1.415 (1.550, 1.400, 1.290) | 0.982 [0.770, 1.253] | 1.681 [1.208, 2.339] |
| Declared: injected parameters of new wired functions | 1.111 (1.535, 1.015, 0.777) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.714 (3.010, 2.610, 2.518) | 1.698 (1.800, 1.710, 1.580) | 1.666 [1.389, 1.997] | 0.914 [0.700, 1.193] |
| Handed along: values callers pass new methods | 0.057 (0.035, 0.095, 0.041) | 0.207 (0.150, 0.230, 0.244) | 0.256 [0.151, 0.435] | 0.861 [0.229, 3.231] |
| Introduced: parameters and locals | 5.575 (5.530, 5.510, 5.685) | 4.614 (4.490, 4.625, 4.731) | 1.215 [1.082, 1.364] | 0.922 [0.765, 1.112] |
| Introduced: fields left in existing classes | 0.457 (0.310, 0.490, 0.574) | 0.717 (0.520, 0.730, 0.907) | 0.642 [0.559, 0.738] | 0.914 [0.535, 1.561] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 0.000746
- officefloor: organisation's share of logic and organisation together 0.536 (597 checkpoints)
- spring: organisation's share of logic and organisation together 0.445 (593 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 120 (10) | 0.990, 0.985 (of 38477 and 33832) | 0.988, 0.983 (of 33787 and 29142) | 1.000, 1.000 (of 138 and 138) | 1.000 of 80, 1.000 of 19, 1.000 of 54 |
| spring | 120 (10) | 0.986, 0.977 (of 46430 and 42652) | 0.985, 0.972 (of 38299 and 34574) | 1.000, 1.000 (of 120 and 120) | 1.000 of 166, 1.000 of 78, 1.000 of 97 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.990, calls leaving the class 0.988; the instrument's calls the compiler left unresolved (unverified) 9; the compiler's calls to an application method's name it could not resolve 4466; its calls to a method with no body in the tree (an interface's) 4474; checkpoints read with the project's libraries on the classpath 120 of 120
- spring: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.986, calls leaving the class 0.985; the instrument's calls the compiler left unresolved (unverified) 5; the compiler's calls to an application method's name it could not resolve 3118; its calls to a method with no body in the tree (an interface's) 4685; checkpoints read with the project's libraries on the classpath 120 of 120

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method yes, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint yes, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | full-202608102319 | 0 | `8b32fec1f151` |
| officefloor | full-202608102319 | 1 | `00c42157a479` |
| officefloor | full-202608102319 | 2 | `e0697452d95a` |
| officefloor | full-202608102319 | 3 | `4a6d595f5c8a` |
| officefloor | full-202608102319 | 4 | `e129931d03ef` |
| officefloor | full-202608102319 | 5 | `9a466c8833ab` |
| officefloor | full-202608102319 | 6 | `94182fc196ad` |
| officefloor | full-202608102319 | 7 | `d19675abca76` |
| officefloor | full-202608102319 | 8 | `5044893ca915` |
| officefloor | full-202608102319 | 9 | `443f83891b08` |
| spring | full-202608102319 | 0 | `e21e23599b3d` |
| spring | full-202608102319 | 1 | `48e9087dad13` |
| spring | full-202608102319 | 2 | `1b5b2f30dd80` |
| spring | full-202608102319 | 3 | `ed4c498f1a9b` |
| spring | full-202608102319 | 4 | `05c068d39b1f` |
| spring | full-202608102319 | 5 | `f871938579e4` |
| spring | full-202608102319 | 6 | `405476e3281b` |
| spring | full-202608102319 | 7 | `56943c3a2467` |
| spring | full-202608102319 | 8 | `f4c61a3ffee1` |
| spring | full-202608102319 | 9 | `21d2a645428f` |
