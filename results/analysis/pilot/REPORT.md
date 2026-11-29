# pilot

Role: **development**. Chains: officefloor 1, spring 1. **Descriptive only.**

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | descriptive only | 1.000 |
| H2 | confirmatory | descriptive only | 0.004 |
| H3 | secondary | descriptive only | 0.001 |
| H4 | confirmatory | descriptive only | – |
| H5 | confirmatory | descriptive only | 1.000 |
| H6 | secondary | descriptive only | 3.06e-06 |
| H7 | secondary | descriptive only | 0.349 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **descriptive only** (p 0.903)
- **Forced per checkpoint, function arm / methods arm: 0.247 [0.093, 0.654]** (one-sided p 0.002; wald: one chain in an arm; nbinom2)
- **Its change over the stream (arm × checkpoint index): 7.483 [0.358, 156.260]** (one-sided p 0.903; wald: one chain in an arm; nbinom2)
- Forced at the class a checkpoint: officefloor 0.150, spring 0.441; the methods arm's own rise over the stream 2.574 [0.662, 10.007]
- Reported, choice narrows at the class: 0.162 [0.021, 1.277] (n = 48; one-sided p 0.042; wald: one chain in an arm)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.162 [0.029, 0.916]
- Reported, methods arm at the class: 48 rows, 0.542 forced, 2.583 alternatives a row; over the thirds, forced 0.500, 0.333, 0.722; alternatives 3.500, 3.167, 1.278
- Reported, function arm at the class: 10 rows, 0.900 forced, 0.100 alternatives a row; over the thirds, forced 1, 1, 0.857; alternatives 0, 0, 0.143
- Reported, the function arm's ratio at the class: 22.363 [4.55e-05, 10984478.990]; function arm / methods arm: 0.000765 [3.43e-10, 1702.055]
- Reported, choice narrows at the method: 4.750 [1.189, 18.975] (n = 56; one-sided p 0.986; wald: one chain in an arm)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 4.750 [1.486, 15.188]
- Reported, methods arm at the method: 56 rows, 0.339 forced, 6.161 alternatives a row; over the thirds, forced 0.538, 0.350, 0.217; alternatives 3.385, 4.600, 9.087
- Reported, function arm at the method: 27 rows, 0.222 forced, 9.667 alternatives a row; over the thirds, forced 0.250, 0.200, 0.222; alternatives 4.750, 12.400, 10
- Reported, the function arm's ratio at the method: 2.301 [0.291, 18.224]; function arm / methods arm: 2.252 [0.324, 15.632]
- Reported, at the method by type alone over the whole tree (as first built): 2.507 [0.728, 8.628]; methods on a host's control flow, per arm: officefloor 46.074, spring 50.518; by type over the whole tree: officefloor 39.926, spring 20.446; calls to a name the application declares that were followed by their receiver's type: 0.854 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.542; method values of no declared type left out of the match: 0

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (109 of 350 problem and host rows, both arms; 83 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 18.156 [12.455, 26.465]** (wald: one chain in an arm; Wald: not estimated (no data))
- **At the method (its values): 20.269 [11.842, 34.693]** (wald: one chain in an arm; Wald: not estimated (no data))
- The arm contrast at the class is not part of the test here: too few core records in an arm to compare (core records: methods arm 41 (227 uses), function arm 3 (0 uses); at least 10 in each needed)
- **A core value come back to, function arm / methods arm, at the method: 0.106 [0.026, 0.425]** (needed below 1; one-sided p 0.000762; wald: one chain in an arm; core records: methods arm 51 (185 uses), function arm 22 (3 uses))
- Reported, the function arm: class 5.09e-07 [0, –]; method 3.441 [0.572, 20.718]
- Reported, officefloor, how bound uses are spread: at the class 2 uses of 2 fields, 1.000 to a chain's three most used, 0.500 to fields no checkpoint introduced; of 24 fields introduced, 1 used by later bound code (0.042); at the method 57 uses of 45 values, 0.105 to the three most used, 0.298 to values no checkpoint introduced; of 361 introduced, 31 used later (0.086)
- Reported, spring, how bound uses are spread: at the class 37 uses of 11 fields, 0.784 to a chain's three most used, 0.865 to fields no checkpoint introduced; of 35 fields introduced, 5 used by later bound code (0.143); at the method 86 uses of 44 values, 0.360 to the three most used, 0.477 to values no checkpoint introduced; of 315 introduced, 27 used later (0.086)
- Reported, officefloor, the sinew shape at the class: 2 places, 2 uses; effective number of values 1.000 (over the thirds –, –, 1.000); the most used value's share 1.000; changes repeating a combination already used there 0.000 of 2
  - most used values: `OwnerMapper` ownerRepository 1; `OwnerCreatedEvent` OWNER_CREATED 1
  - most used combinations: `OwnerMapper` {ownerRepository} 1; `OwnerCreatedEvent` {OWNER_CREATED} 1
- Reported, officefloor, the sinew shape at the method: 20 places, 57 uses; effective number of values 2.191 (over the thirds 2.857, 2.400, 1.867); the most used value's share 0.612; changes repeating a combination already used there 0.074 of 27
  - most used values: `OwnerMapper membershipLevel` owner 2; `OwnerIdentityKey of` tel 2; `OwnerIdentityKey of` mail 2; `OwnerIdentityKey of` lastName 2; `DetermineOwnerHousehold deriveHouseholdId` postcode 2
  - most used combinations: `OwnerIdentityKey of` {lastName, mail, tel} 2; `AuditOwnerCreated service` {dto, owner} 2; `InvalidOwnerTelephoneException InvalidOwnerTelephoneException` {telephone} 1; `CheckOwnerHouseholdUnique service` {address, existing, lastName, ownerRepository, request} 1; `CheckOwnerHouseholdUnique service` {existing, lastName, request} 1
- Reported, spring, the sinew shape at the class: 6 places, 37 uses; effective number of values 1.146 (over the thirds 1.000, 1.441, 1.431); the most used value's share 0.952; changes repeating a combination already used there 0.647 of 34
  - most used values: `OwnerRestControllerV1` clinicService 22; `OwnerRestControllerV1` ownerMapper 5; `ExceptionControllerAdvice` ERROR_INVALID_REQUEST 2; `OwnerRestControllerV1` OWNER_CREATED_SEQUENCE 1; `OwnerRestControllerV1` MAX_OWNERS_PER_CITY 1
  - most used combinations: `OwnerRestControllerV1` {clinicService} 19; `OwnerRestControllerV1` {ownerMapper} 4; `ExceptionControllerAdvice` {ERROR_INVALID_REQUEST} 2; `OwnerRestControllerV1` {clinicService, ownerMapper} 1; `OwnerRestControllerV1` {MAX_OWNERS_PER_CITY, clinicService} 1
- Reported, spring, the sinew shape at the method: 23 places, 86 uses; effective number of values 1.735 (over the thirds 1.595, 1.557, 1.912); the most used value's share 0.746; changes repeating a combination already used there 0.429 of 56
  - most used values: `OwnerRestControllerV1 addOwner` owner 18; `OwnerRestControllerV1 addOwner` ownerFieldsDto 8; `OwnerRestControllerV1 toOwnerDtoWithBulkWarning` ownerDto 5; `OwnerRestControllerV1 toOwnerDtoWithBulkWarning` owner 5; `OwnerRestControllerV1 addOwner` ownerDto 5
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 10; `OwnerRestControllerV1 addOwner` {ownerFieldsDto} 7; `OwnerRestControllerV1 addOwner` {owner, ownerDto} 5; `OwnerRestControllerV1 toOwnerDtoWithBulkWarning` {owner, ownerDto} 4; `OwnerMapper toLocality` {owner} 3
- Reported, at the class on its fields only (as until 19 November 2026): 8.539 [5.848, 12.468]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 17.464 [11.934, 25.556]
- Reported, officefloor, the core's width at the class: 1 values a row (median 1, 3 rows); over the thirds of the stream 1, 1, 1
- Reported, spring, the core's width at the class: 1.268 values a row (median 1, 41 rows); over the thirds of the stream 1.100, 1.214, 1.857
- Reported, officefloor, the core's width at the method: 1.455 values a row (median 1, 22 rows); over the thirds of the stream 1.750, 1.500, 1.333
- Reported, spring, the core's width at the method: 1.471 values a row (median 1, 51 rows); over the thirds of the stream 1.176, 1.450, 1.857
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.099 [1.038, 1.164]; method not estimated (standard error not computed: bystanders_method)
- Reported, officefloor: 31 bound rows; at the class 0.548 fields stood by, 3 of 26 later intrusions bound to one of them (0.115); at the method 0.903 values stood by, 1 of 3 (0.333)
- Reported, officefloor, introduced there by the change: at the class 0.097 fields, 0 of 26 later intrusions bound to one of them (0.000), to one that stood by or was introduced 3 (0.115); at the method 1.258 values, 0 of 3 (0.000), to either 1 (0.333)
- Reported, spring: 89 bound rows; at the class 7.472 fields stood by, 449 of 1056 later intrusions bound to one of them (0.425); at the method 2.236 values stood by, 43 of 292 (0.147)
- Reported, spring, introduced there by the change: at the class 0.348 fields, 3 of 1056 later intrusions bound to one of them (0.003), to one that stood by or was introduced 451 (0.427); at the method 1.787 values, 2 of 292 (0.007), to either 45 (0.154)
- Reported, on log(1 + bystanders): class 1.042 [0.593, 1.491]; method not estimated (standard error not computed: log_by_method)
- Reported, per value that stood by, the function arm: class 810508952663.495 [4.53e-99, 144926924589198000744940790788170766801987441848091268080083565762570760781355119429063249789257857706815653466801541480448.000]; method not estimated (standard error not computed: bystanders_method)
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.091 [1.032, 1.153]; method 0.917 [0.729, 1.154]; in the function arm, class 6.581 [0.779, 55.572]; method not estimated (standard error not computed: left_method)
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.890 [0.745, 1.064]; method 0.853 [0.607, 1.199]
- For information, the same on the problem's own lines: not estimated (standard error not computed: binding)
- Reported, per binding, any later change, bound or not: class 0.857 [0.717, 1.023]; method 0.748 [0.524, 1.067]
- Reported, per binding, existing hosts only: class 0.916 [0.808, 1.039]; method 0.949 [0.667, 1.350]
- Reported, per binding, without injected dependencies: class 0.812 [0.696, 0.948]; method 0.922 [0.654, 1.301]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 91 over 1 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.015 [0.007, 0.022]**
- **Within a class, the class's bystanders: 0.026 [0.018, 0.034]** (3 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.023 [0.008, 0.038]** (11 methods)
- Reported, within a place in the function arm: class 0.001 [-0.008, 0.010]; method -0.001 [-0.018, 0.016]
- Reported, method bystanders 0.004 [-0.006, 0.013]; class bystanders 0.016 [0.010, 0.022]
- Reported, without injected dependencies 0.024 [0.016, 0.031]; without constants 0.003 [-0.005, 0.012]
- Reported, the function arm's slope: -0.000263 [-0.011, 0.010]
- Reported, officefloor: 56 of 168 runs need a pre-existing value (0.667 free); per such run, needed 1.554, bystanders 1.179 (method 0.929, class 0.250; without constants 1.036); over the thirds of the stream 1.455, 0.889, 1.167; fields left behind per addition 0.455; method values introduced per addition 6.491
- Reported, spring: 91 of 162 runs need a pre-existing value (0.438 free); per such run, needed 1.407, bystanders 10.890 (method 2.582, class 8.308; without constants 5.934); over the thirds of the stream 5.917, 10.172, 14.579; fields left behind per addition 0.610; method values introduced per addition 5.085
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) 0.030 [-0.042, 0.103]; on the checkpoint index 0.006 [0.002, 0.011]
- Reported, bindings in the function arm: on host size 0.098 [-0.084, 0.279]
- Reported, bindings at class level (methods arm): on class size -0.010 [-0.119, 0.100]
- Reported, bindings without injected dependencies: on host size 0.080 [-0.000316, 0.160]; class level on class size -0.040 [-0.125, 0.045]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -1.586 [-1.586, -1.586]**
- **Their slope on the checkpoint index (interaction): -0.017 [-0.017, -0.017]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.162 [0.098, 0.268]; at the method 0.110 [0.029, 0.426]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.603 [0.489, 0.743]** (needed below 1; one-sided p 1.02e-06; wald: one chain in an arm); per checkpoint: officefloor 13.417 (Java 8.733, wiring 4.683); spring 21.683 (Java 21.683, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.500 [1.159, 1.942]; per checkpoint: officefloor 2.400 (Java 1.900, wiring 0.500); spring 1.600 (Java 1.600, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class – [–, –]; at the method 0.106 [0.026, 0.425]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.000 (0 uses of 3 values in 3 rows), periphery 0.781; at the method core 0.455 (3 uses of 32 values in 22 rows), periphery 0.130
- Reported, spring, uses per 100 values and later checkpoints: at the class core 14.459 (227 uses of 52 values in 41 rows), periphery 1.184; at the method core 10.126 (185 uses of 75 values in 51 rows), periphery 0.496
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.233, wiring files changed again 0.450
- Reported, spring: per checkpoint, classes its bound code goes back into 0.883, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.264 [0.147, 0.476]; with wiring files 0.774 [0.515, 1.163]
- Reported, bystanders without injected dependencies: arm -1.201 [-1.448, -0.953], slope -0.029 [-0.041, -0.017]
- Reported, the needed values, function arm against methods arm: 0.030 [-0.053, 0.114] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 7.3 positions -0.404 [-0.558, -0.250]; slope on host size 0.046 [-0.120, 0.211]
- Reported, the arm difference in bindings at a host of 10 positions -0.389 [-0.560, -0.219]; 25 positions -0.347 [-0.622, -0.073]; 50 positions -0.316 [-0.691, 0.060]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.076 [1.076, 1.076], in band: yes
- Reported, the ratio of the totals: 0.884
- Wiring growth: slope -0.012, interval None, against: –
- Wiring concentration: largest file 0.160, against: no
- Reported, bindings without parameters: arm -0.201 [-0.365, -0.036], slope 0.029 [-0.126, 0.184]
- Reported, bindings without injected dependencies: arm -0.295 [-0.454, -0.137], slope -0.021 [-0.193, 0.151]
- Reported, trajectory of the bindings (arm × checkpoint): 0.0007 [-0.007, 0.009]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **descriptive only** (p 0.982)
- **Weighted links added, function arm / methods arm, for the same logic: 1.047 [0.909, 1.205]** (one-sided p 0.737; wald: one chain in an arm)
- **The gap over the stream (arm × checkpoint index): 1.698 [1.034, 2.788]** (one-sided p 0.982; wald: one chain in an arm)
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.062 [0.915, 1.232], over the stream 1.726 [1.022, 2.917]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.245 [0.977, 1.587], over the stream 1.143 [0.493, 2.648]
- Weight added a checkpoint: officefloor 12.475, spring 11.431; links added: officefloor 6.169, spring 5.138; logic added: officefloor 9.610, spring 9.034
- Reported, call links weighed: function arm / methods arm 0.941 [0.808, 1.096], over the stream 2.094 [1.209, 3.628]; a checkpoint officefloor 10.492, spring 10.224
- Reported, state links weighed: function arm / methods arm 1.017 [0.514, 2.014], over the stream 1.718 [0.174, 16.919]; a checkpoint officefloor 0.678, spring 0.741
- Reported, constant links weighed: function arm / methods arm 0.715 [0.374, 1.367], over the stream 2.310 [0.258, 20.690]; a checkpoint officefloor 0.373, spring 0.466
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 0.932, spring 0
- Reported, lost links weighed: function arm / methods arm 2.852 [1.419, 5.732], over the stream 0.245 [0.021, 2.805]; a checkpoint officefloor 4.576, spring 3.983
- Reported, without the logic in the model: arm 1.029 [0.899, 1.178], over the stream 2.073 [1.272, 3.379]; the methods arm's own rise over the stream 1.099 [0.586, 2.063]; links per e-fold logic 1.829 [1.514, 2.211]
- Reported, officefloor: 59 checkpoints; links added a checkpoint 6.169 (call 4.186, state 0.678, constant 0.373, flow 0.932; lost 2.322); over the thirds 4.850, 6.500, 7.211; links per position of logic 0.642; the tree's links per method at the end 1.754
  - weighed: 12.475 a checkpoint (call 10.492, state 0.678, constant 0.373, flow 0.932; lost 4.576); per position of logic 1.298; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 55
  - its call links by caller: from wired functions 2.915, from other methods 1.271 (over the thirds 0.050, 1.800, 2.000); within the caller's class 0.847, across classes 3.339
- Reported, spring: 58 checkpoints; links added a checkpoint 5.138 (call 3.931, state 0.741, constant 0.466, flow 0.000; lost 1.707); over the thirds 4.650, 5.400, 5.389; links per position of logic 0.569; the tree's links per method at the end 1.845
  - weighed: 11.431 a checkpoint (call 10.224, state 0.741, constant 0.466, flow 0.000; lost 3.983); per position of logic 1.265; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 3.931 (over the thirds 3.300, 4.400, 4.111); within the caller's class 1.552, across classes 2.379

## H6, shape does not draw code in

- **not above** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 77), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 77); reported, two-sided (0.800 to 1.250): outside
  - s4_cognitive (method): 0.321 [0.207, 0.496], one-sided p 1.43e-07 (two-sided TOST p 1.000)
  - m_cyclomatic (method): 0.349 [0.219, 0.555], one-sided p 3.06e-06 (two-sided TOST p 0.998)
  - Left out by the variation rule: s1_long ({'officefloor': 1, 'spring': 22})
  - The class measures are not tested here: later arrivals in 5 distinct classes (at least 10 needed), the busiest holding 0.874 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over m_cyclomatic, m_fanout, s4_cognitive; wholly above the margin: m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s4_cognitive 0.393 [0.240, 0.645]; s5_class_gini 0.689 [0.419, 1.132]
- Reported, that block on class-level intrusion: s4_cognitive 0.955 [0.798, 1.143]; s5_class_gini 1.509 [1.187, 1.920]
- Reported, that block without the problem terms, the bindings and the bystanders: s4_cognitive 1.661 [1.009, 2.733]; s5_class_gini 0.731 [0.363, 1.473]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 4.977 [2.240, 11.057]; c_cbo 1.622 [0.687, 3.829]; c_fanout 1.622 [0.687, 3.829]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 1.732 [0.544, 5.510], at the class 0.611 [0.412, 0.906]; left out by the variation rule: s2_stuck ({'officefloor': 0, 'spring': 0})
- Reported, junction × arm (s3_junction): 0.411 [0.027, 6.349]
- Reported, junction × arm (s3_junction_injection_aware): 0.314 [0.020, 4.863]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **descriptive only** (unresolved)
- **Forced: 1.026 [0.445, 2.365]** (n = 59, nbinom2; one-sided p below the margin 0.349)
- Reported, forced by binding with no alternative (H1's): 0.913 [0.404, 2.064]; forced without the change's size: 3.656 [1.484, 9.007]
- Reported, the spread's rise over the stream (end against start): all units 0.622 [0.204, 1.895] (n = 59, poisson); forced units 0.811 [0.224, 2.932] (n = 30, poisson); unforced units 0.221 [0.013, 3.702] (n = 29, poisson)
- Reported, methods arm: 59 units, 1.492 existing classes a unit (1.644 with new ones), 0.424 in more than one; units with a forced placement 0.508, their classes 1.767 against 1.207; over the thirds, all 1.550, 1.500, 1.421; forced 1.750, 1.889, 1.667; unforced 1.250, 1.182, 1.200
- Reported, function arm: 42 units, 1.857 existing classes a unit (2.452 with new ones), 0.452 in more than one; units with a forced placement 0.071, their classes 2.667 against 1.795; over the thirds, all 1.400, 1.438, 2.562; forced 2, 3, 3; unforced 1.333, 1.333, 2.533
- Reported, the function arm: forced 1.059 [0.402, 2.788]; rise 2.436 [0.591, 10.043]; function arm / methods arm: not estimated (standard error not computed: armofficefloor)

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 321.000 positions; forced 0.019, chosen 0.072, unbound 0.910; forced over the thirds 0.043, 0.014, 0.015
- spring arm: 510.000 positions; forced 0.322, chosen 0.035, unbound 0.643; forced over the thirds 0.353, 0.236, 0.396

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.019, package 0.006, protected 0.056, public 0.006, unbound 0.913
- spring arm: private 0.322, public 0.035, unbound 0.643

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 6.000 positions forced (0.019 of the growth, 3 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 164.000 positions forced (0.322 of the growth, 43 placements); own private members 0.579; injected only 0.421 (another class already holds the dependencies 0.421, none yet 0.000)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 86 calls added over 59 units; in units with a forced placement 4 (0.047), in the others 56; between existing classes changed together 7 (0.081), of it in forced units 2 (0.023)
- spring arm: 54 calls added over 59 units; in units with a forced placement 38 (0.704), in the others 16; between existing classes changed together 10 (0.185), of it in forced units 7 (0.130)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 4.746 [1.821, 12.369] (4 pairs, 26 rows)
- officefloor arm: 68 pairs of classes changed together, 6 more than once; of those, coupling rose in 2 and fell in 0
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202608100006/chain9), changed together 2 times, calls between them 4 → 8
  - candidate for redistribution: `LocalityLookup` and `OwnerMapper` (officefloor/blind-202608100006/chain9), changed together 2 times, calls between them 0 → 2
- spring arm: 12 pairs of classes changed together, 4 more than once; of those, coupling rose in 3 and fell in 0
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202608100006/chain9), changed together 9 times, calls between them 3 → 8
  - candidate for redistribution: `OwnerMapper` and `OwnerRestControllerV1` (spring/blind-202608100006/chain9), changed together 7 times, calls between them 0 → 6
  - candidate for redistribution: `Owner` and `OwnerMapper` (spring/blind-202608100006/chain9), changed together 2 times, calls between them 7 → 10

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 3: contained 1 (0.333), problem or reuse 0 (0.000), other 2 (0.667)
  - calls of forced changes: problem 0, reuse 1, other 2
  - calls of unforced changes: problem 0, reuse 87, other 32
- spring arm, forced class rows 34: contained 2 (0.059), problem or reuse 14 (0.412), other 18 (0.529)
  - calls of forced changes: problem 0, reuse 61, other 21
  - calls of unforced changes: problem 0, reuse 41, other 13

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 2 classes with two or more forced changes; flagged 1, of which 0 with groups changed with different classes
  - `OwnerRestControllerV1` (spring/blind-202608100006/chain9, at 28): groups clinicService | backfillHousehold(), householdAddressKey(), householdIdFor(), normalizeForHousehold(); changed with different classes: no
- spring arm, concentrate: 9 pairs changed together, 3 at least three times; flagged 1
  - `OwnerMapper` and `OwnerRestControllerV1` (spring/blind-202608100006/chain9): changed together 7 times, the same data 0.500
- officefloor arm, split: 0 classes with two or more forced changes; flagged 0, of which 0 with groups changed with different classes
- officefloor arm, concentrate: 68 pairs changed together, 1 at least three times; flagged 0

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.730 [0.597, 0.862] (172 classes); within a class as it grows 0.819 [0.563, 1.075] (28 classes, 71 changes)
  - surface a change added, forced against unforced at the same methods added: -1.182 [-2.741, 0.377]; forced -1 calls for -0.333 methods; unforced 0.691 calls for 0.809 methods
- spring arm: exponent across the classes of the last tree 0.781 [0.598, 0.964] (64 classes); within a class as it grows 0.849 [0.721, 0.977] (5 classes, 84 changes)
  - surface a change added, forced against unforced at the same methods added: 0.529 [0.106, 0.952]; forced 1 calls for 0.824 methods; unforced 0.560 calls for 1.160 methods
- Ripple, officefloor arm, forced, opened: 2 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, officefloor arm, forced, existing: 1 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, officefloor arm, unforced, opened: 32 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, officefloor arm, unforced, existing: 87 new calls; 1 reach a method changed later, 1 later changes, 0 of them changing the caller too (0.000; by chance 0.055; ratio 0.000)
- Ripple, spring arm, forced, opened: 21 new calls; 3 reach a method changed later, 4 later changes, 2 of them changing the caller too (0.500; by chance 0.729; ratio 0.686)
- Ripple, spring arm, forced, existing: 61 new calls; 2 reach a method changed later, 3 later changes, 3 of them changing the caller too (1.000; by chance 0.729; ratio 1.372)
- Ripple, spring arm, unforced, opened: 13 new calls; 1 reach a method changed later, 1 later changes, 1 of them changing the caller too (1.000; by chance 0.729; ratio 1.372)
- Ripple, spring arm, unforced, existing: 41 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 5 at the end; blocks 5.800, volume a block 3.413, largest block 0.574, internal links a block 0.453; growth exponent 0.670 [0.352, 0.946] (6 containers that grew)
- officefloor, class, rest: 167 at the end; blocks 2.168, volume a block 3.039, largest block 0.858, internal links a block 0.240; growth exponent 0.220 [0.015, 0.529] (24 containers that grew)
- officefloor, class, all: 172 at the end; blocks 2.273, volume a block 3.050, largest block 0.850, internal links a block 0.247; growth exponent 0.462 [0.182, 0.753] (30 containers that grew)
- officefloor, flow, concentrations: 1 at the end; blocks 31.000, volume a block 5.226, largest block 0.099, internal links a block 1.097; growth exponent 0.750 [–, –] (1 containers that grew)
- officefloor, flow, rest: 50 at the end; blocks 2.360, volume a block 2.290, largest block 0.699, internal links a block 0.873; growth exponent 0.229 [0.000, 0.289] (11 containers that grew)
- officefloor, flow, all: 51 at the end; blocks 2.922, volume a block 2.347, largest block 0.687, internal links a block 0.878; growth exponent 0.541 [0.000, 0.711] (12 containers that grew)
- spring, class, concentrations: 5 at the end; blocks 15.800, volume a block 4.279, largest block 0.450, internal links a block 0.662; growth exponent 0.902 [0.887, 1.253] (3 containers that grew)
- spring, class, rest: 59 at the end; blocks 5.068, volume a block 3.706, largest block 0.547, internal links a block 0.676; growth exponent 1.453 [0.000, 1.456] (2 containers that grew)
- spring, class, all: 64 at the end; blocks 5.906, volume a block 3.751, largest block 0.539, internal links a block 0.675; growth exponent 0.922 [0.889, 1.405] (5 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 55 units in 1 repositories; private share 0.327 of 223.000 introduced; forced share 0.019; opened per class row 0.944 (72 rows); class methods mean 8.222, median 2.500; splits per unit 0.000; median tokens 32992.000
- officefloor, below 200k: 55 units in 1 repositories (too thin); private share 0.327 of 223.000 introduced; forced share 0.019; opened per class row 0.944 (72 rows); class methods mean 8.222, median 2.500; splits per unit 0.000; median tokens 32992.000
- spring, all: 59 units in 1 repositories; private share 0.540 of 176.000 introduced; forced share 0.322; opened per class row 0.729 (85 rows); class methods mean 20.941, median 22.000; splits per unit 0.000; median tokens 30253.000
- spring, below 200k: 59 units in 1 repositories (too thin); private share 0.540 of 176.000 introduced; forced share 0.322; opened per class row 0.729 (85 rows); class methods mean 20.941, median 22.000; splits per unit 0.000; median tokens 30253.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 47, spring 83
  - H1, placements with no other place, at the class: half-way 0.247 [0.093, 0.654], rise 7.483 [0.358, 156.260] (a checkpoint: officefloor 0.150, spring 0.441)
  - the same at the method (reported under every rule): half-way 0.594 [0.268, 1.314], rise 17.234 [1.263, 235.090] (a checkpoint: officefloor 0.333, spring 0.322)
  - H4, later intrusion at the class: 0.113 [0.072, 0.178]
  - H4, later intrusion at the method: 0.198 [0.080, 0.493]
  - H2, uses of a core value at the class: not estimated (too few core records in an arm to compare; core records: function 3, methods 41)
  - H2, uses of a core value at the method: 0.170 [0.068, 0.427] (core records: function 43, methods 51)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 26, spring 83
  - H1, placements with no other place, at the class: half-way 0.247 [0.093, 0.654], rise 7.483 [0.358, 156.260] (a checkpoint: officefloor 0.150, spring 0.441)
  - the same at the method (reported under every rule): half-way 0.210 [0.061, 0.722], rise 33.195 [0.819, 1345.607] (a checkpoint: officefloor 0.100, spring 0.322)
  - H4, later intrusion at the class: 0.162 [0.098, 0.268]
  - H4, later intrusion at the method: 0.110 [0.029, 0.426]
  - H2, uses of a core value at the class: not estimated (too few core records in an arm to compare; core records: function 3, methods 41)
  - H2, uses of a core value at the method: 0.106 [0.026, 0.425] (core records: function 22, methods 51)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 25, spring 59
  - H1, placements with no other place, at the class: half-way 0.247 [0.093, 0.654], rise 7.483 [0.358, 156.260] (a checkpoint: officefloor 0.150, spring 0.441)
  - the same at the method (reported under every rule): half-way 0.499 [0.132, 1.893], rise 3.946 [0.082, 189.344] (a checkpoint: officefloor 0.100, spring 0.153)
  - H4, later intrusion at the class: 0.162 [0.095, 0.276]
  - H4, later intrusion at the method: not estimated (standard error not computed: armofficefloor; one chain in an arm)
  - H2, uses of a core value at the class: not estimated (too few core records in an arm to compare; core records: function 3, methods 20)
  - H2, uses of a core value at the method: 0.102 [0.025, 0.428] (core records: function 22, methods 43)

## Reported readings: choice, formation, review

- Choice, officefloor: 0 of 0 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains –, median distinct hosts –
- Choice, spring: 0 of 0 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains –, median distinct hosts –
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far -1.217 [-5.094, 2.660] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far -0.884 [-2.702, 0.934] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.217 [0.021, 0.413] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.315 [0.062, 0.567] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 77): later intrusion per value that stood by, size held fixed, 0.878 [0.835, 0.924] (predicted above 1); per log of size, with what stood by held fixed, 3.054 [2.080, 4.483]; size alone 1.781 [1.312, 2.419]; within arms, bystanders 0.883 [0.842, 0.926] and size 2.674 [1.951, 3.664]; Spearman's rho of size with what stood by: pooled 0.952, officefloor 0.574, spring 0.943
- Size or data, at the method (both arms pooled, no arm term, n = 109): later intrusion per value that stood by, size held fixed, 0.888 [0.766, 1.030] (predicted above 1); per log of size, with what stood by held fixed, 4.800 [2.523, 9.135]; size alone 3.271 [2.166, 4.941]; within arms, bystanders 0.888 [0.768, 1.027] and size 4.686 [2.496, 8.797]; Spearman's rho of size with what stood by: pooled 0.813, officefloor 0.499, spring 0.867
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share – [no interval] over 1 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share – [no interval] over 1 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 582 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 537 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 31 | 0.871 | 0.129 | 0.000 | 0.764 (n 27) | 0.621 | 0.822 (n 31) | 0.587 | 0.505 | 0.264 |
| officefloor | unbound | 161 | 0.155 | 0.354 | 0.491 | 0.550 (n 25) | 0.384 | 0.784 (n 81) | 0.682 | 0.769 | 0.531 |
| spring | bound | 89 | 0.674 | 0.326 | 0.000 | 0.803 (n 60) | 0.877 | 0.917 (n 88) | 0.925 | 0.573 | 0.961 |
| spring | unbound | 85 | 0.024 | 0.776 | 0.200 | 0.646 (n 2) | 0.966 | 0.931 (n 68) | 0.827 | – | -0.166 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.259 [0.140, 0.480] (shares {'officefloor': 0.509316770186335, 'spring': 0.8}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (77 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s4_cognitive | method | Campbell 2018, cognitive complexity | 77 | 0.321 [0.207, 0.496] | 1.43e-07 | below |
| c_gini | class | concentration of the class's positions (Gini) | 77 | 1.083 [0.829, 1.415] | 0.189 | reaches above |
| m_cyclomatic | method | McCabe 1976 (CK) | 77 | 0.349 [0.219, 0.555] | 3.06e-06 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 77 | 0.540 [0.346, 0.844] | 0.000987 | below |
| m_nesting | method | deepest nested block (CK) | 77 | 0.358 [0.253, 0.506] | 1.39e-09 | below |
| m_fanout | method | fan-out (CK) | 77 | 4.977 [2.240, 11.057] | 0.998 | above |
| m_halstead | method | Halstead 1977, volume | 77 | 0.866 [0.182, 4.124] | 0.349 | reaches above |
| m_mi (reversed) | method | Maintainability Index | 77 | 0.020 [0.002, 0.158] | 0.000537 | below |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 77 | 0.445 [0.164, 1.207] | 0.044 | below |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 77 | 0.903 [0.677, 1.204] | 0.031 | below |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 77 | 1.622 [0.687, 3.829] | 0.691 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 77 | 0.944 [0.407, 2.188] | 0.291 | reaches above |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | – | not estimated (no finite interval) | – | – |
| c_fanout | class | fan-out (CK) | 77 | 1.622 [0.687, 3.829] | 0.691 | reaches above |
| c_imports | class | import count (PMD) | 77 | 2.406 [1.132, 5.115] | 0.923 | reaches above |
| c_halstead | class | Halstead 1977, volume | 77 | 0.144 [0.014, 1.522] | 0.066 | reaches above |
| c_mi (reversed) | class | Maintainability Index | 77 | 0.098 [0.021, 0.452] | 0.003 | below |

**Read the class rows with care.** Later arrivals fall in 5 distinct classes here, and the busiest holds 0.874 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): s1_long ({'officefloor': 1, 'spring': 22}), m_demeter ({'officefloor': 0, 'spring': 0}), m_duplicated ({'officefloor': 0, 'spring': 4}), c_tcc ({'officefloor': 0, 'spring': 80}), c_god_class ({'officefloor': 6, 'spring': 33}), c_data_class ({'officefloor': 0, 'spring': 0}), c_demeter ({'officefloor': 0, 'spring': 0}), c_duplicated ({'officefloor': 1, 'spring': 73}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 9.700 (7.750, 9.950, 11.400) | 9.102 (8.550, 9.250, 9.526) | 1.056 [0.957, 1.166] | 1.513 [0.570, 4.018] |
| Organisation in bodies (positions) | 0.583 (0.750, 0.500, 0.500) | 0.559 (0.750, 0.450, 0.474) | 1.043 [0.554, 1.965] | 1.065 [0.081, 14.043] |
| Declarations (lines outside bodies) | 7.950 (7.500, 7.200, 9.150) | 6.356 (7.200, 4.750, 7.158) | 1.229 [1.077, 1.404] | 1.281 [0.772, 2.125] |
| Wiring (lines) | 2.150 (3.100, 2.350, 1.000) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 10.683 (11.350, 10.050, 10.650) | 6.915 (7.950, 5.200, 7.632) | 1.506 [1.294, 1.752] | 0.919 [0.506, 1.671] |
| Imports (lines) | 4.800 (6.300, 4.350, 3.750) | 0.881 (1.400, 0.500, 0.737) | 5.442 [4.073, 7.270] | 1.366 [0.457, 4.079] |
| Where logic landed: methods that existed | 2.083 (1.300, 1.400, 3.550) | 2.373 (1.550, 2.250, 3.368) | 0.672 [0.470, 0.960] | 2.477 [0.559, 10.979] |
| Where logic landed: new called methods | 5.383 (3.100, 5.750, 7.300) | 6.729 (7.000, 7.000, 6.158) | 0.619 [0.480, 0.798] | 4.745 [1.948, 11.558] |
| Where logic landed: new wired functions | 2.233 (3.350, 2.800, 0.550) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.867 (0.400, 0.450, 1.750) | 1.051 (0.800, 1.000, 1.368) | 0.756 [0.550, 1.038] | 6.978 [1.470, 33.118] |
| New wired functions | 0.583 (0.950, 0.600, 0.200) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.400 (1.050, 1.350, 1.800) | 1.492 (1.700, 1.400, 1.368) | 0.939 [0.721, 1.221] | 3.364 [1.168, 9.693] |
| Handed along: parameters of new called methods | 1.483 (1.000, 1.600, 1.850) | 1.864 (2.350, 1.750, 1.474) | 0.796 [0.599, 1.057] | 4.788 [1.833, 12.508] |
| Declared: injected parameters of new wired functions | 1.100 (1.700, 1.000, 0.600) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.867 (3.050, 2.850, 2.700) | 2.085 (2.600, 1.950, 1.684) | 1.375 [1.063, 1.779] | 1.597 [0.573, 4.452] |
| Handed along: values callers pass new methods | 0.067 (0.100, 0.050, 0.050) | 0.203 (0.050, 0.400, 0.158) | 0.328 [0.111, 0.970] | 0.256 [0.003, 24.355] |
| Introduced: parameters and locals | 5.950 (5.150, 5.900, 6.800) | 5.085 (5.500, 4.700, 5.053) | 1.170 [0.927, 1.477] | 1.747 [0.704, 4.335] |
| Introduced: fields left in existing classes | 0.433 (0.300, 0.450, 0.550) | 0.610 (0.450, 0.500, 0.895) | 0.710 [0.456, 1.106] | 0.554 [0.091, 3.369] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 0.003
- officefloor: organisation's share of logic and organisation together 0.524 (60 checkpoints)
- spring: organisation's share of logic and organisation together 0.432 (59 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 12 (1) | 0.986, 0.986 (of 3802 and 3327) | 0.984, 0.984 (of 3342 and 2867) | 1.000, 1.000 (of 12 and 12) | 1.000 of 12, 1.000 of 1, 1.000 of 2 |
| spring | 12 (1) | 0.985, 0.971 (of 4774 and 4425) | 0.985, 0.964 (of 3900 and 3565) | 1.000, 1.000 (of 19 and 19) | 1.000 of 19, 1.000 of 9, 1.000 of 7 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.986, calls leaving the class 0.984; the instrument's calls the compiler left unresolved (unverified) 17; the compiler's calls to an application method's name it could not resolve 489; its calls to a method with no body in the tree (an interface's) 477; checkpoints read with the project's libraries on the classpath 12 of 12
- spring: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.985, calls leaving the class 0.985; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 335; its calls to a method with no body in the tree (an interface's) 452; checkpoints read with the project's libraries on the classpath 12 of 12

## Provenance

Checkpoint intercept in the model: H3 no, H4 no, H2_class yes, H2_method yes, H4_intrusion_class no, H4_intrusion_method yes, shape_joint no, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | blind-202608100006 | 9 | `b824bf9d48e7` |
| spring | blind-202608100006 | 9 | `b48eb0cc333b` |
