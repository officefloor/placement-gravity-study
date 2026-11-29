# petclinic-just-solve-202608081920

Role: **secondary**. Chains: officefloor 2, spring 2. **Descriptive only.**

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | descriptive only | 0.739 |
| H2 | confirmatory | descriptive only | 0.739 |
| H3 | secondary | descriptive only | 0.000999 |
| H4 | confirmatory | descriptive only | 0.739 |
| H5 | confirmatory | descriptive only | 1.000 |
| H6 | secondary | descriptive only | 0.113 |
| H7 | secondary | descriptive only | 0.744 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **descriptive only** (p 0.203)
- **Forced per checkpoint, function arm / methods arm: 0.649 [0.360, 1.091]** (one-sided p 0.053; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 0.535 [0.103, 3.504]** (one-sided p 0.188; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.280, spring 0.492; the methods arm's own rise over the stream 11.880 [4.039, 34.949]
- Reported, choice narrows at the class: 0.040 [0.034, 0.040] (n = 87; one-sided p 0.000999; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.040 [0.008, 0.199]
- Reported, methods arm at the class: 87 rows, 0.678 forced, 1.908 alternatives a row; over the thirds, forced 0.435, 0.600, 0.841; alternatives 3.957, 1.900, 0.841
- Reported, function arm at the class: 33 rows, 1 forced, 0 alternatives a row; over the thirds, forced 1, 1, 1; alternatives 0, 0, 0
- Reported, the function arm's ratio at the class: not estimated (every placement forced); function arm / methods arm: 3.59e-10 [0, –]
- Reported, choice narrows at the method: 3.474 [2.814, 5.457] (n = 122; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 3.474 [1.551, 7.782]
- Reported, methods arm at the method: 122 rows, 0.377 forced, 6.148 alternatives a row; over the thirds, forced 0.419, 0.459, 0.296; alternatives 3.806, 5.162, 8.167
- Reported, function arm at the method: 69 rows, 0.290 forced, 9.406 alternatives a row; over the thirds, forced 0.200, 0.500, 0.205; alternatives 4.800, 7.600, 11.513
- Reported, the function arm's ratio at the method: 3.772 [0.886, 16.053]; function arm / methods arm: 1.331 [0.378, 4.690]
- Reported, at the method by type alone over the whole tree (as first built): 2.639 [1.241, 5.612]; methods on a host's control flow, per arm: officefloor 52.449, spring 43.902; by type over the whole tree: officefloor 32.696, spring 19.828; calls to a name the application declares that were followed by their receiver's type: 0.885 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.678; method values of no declared type left out of the match: 10

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (234 of 654 problem and host rows, both arms; 158 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 8.109 [7.105, 8.884]** (cluster bootstrap; Wald: 8.109 [6.607, 9.951])
- **At the method (its values): 10.021 [6.536, 15.131]** (cluster bootstrap; Wald: 10.021 [7.244, 13.864])
- **A core value come back to, function arm / methods arm, at the class: 0.024 [3.78e-14, 0.032]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 73 (437 uses), function arm 23 (3 uses))
- **A core value come back to, function arm / methods arm, at the method: 0.200 [0.065, 0.232]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 113 (858 uses), function arm 60 (18 uses))
- Reported, the function arm: class 2.542 [0.677, 9.536]; method 2.537 [1.079, 5.966]
- Reported, officefloor, how bound uses are spread: at the class 14 uses of 10 fields, 0.571 to a chain's three most used, 0.500 to fields no checkpoint introduced; of 61 fields introduced, 5 used by later bound code (0.082); at the method 139 uses of 100 values, 0.115 to the three most used, 0.245 to values no checkpoint introduced; of 729 introduced, 79 used later (0.108)
- Reported, spring, how bound uses are spread: at the class 61 uses of 16 fields, 0.836 to a chain's three most used, 0.869 to fields no checkpoint introduced; of 52 fields introduced, 7 used by later bound code (0.135); at the method 214 uses of 90 values, 0.416 to the three most used, 0.369 to values no checkpoint introduced; of 534 introduced, 65 used later (0.122)
- Reported, officefloor, the sinew shape at the class: 8 places, 14 uses; effective number of values 1.208 (over the thirds 1.000, 1.333, 1.000); the most used value's share 0.938; changes repeating a combination already used there 0.250 of 12
  - most used values: `Owner` email 2; `JpaOwnerRepositoryImpl` em 2; `JdbcOwnerRepositoryImpl` namedParameterJdbcTemplate 2; `AuditOwnerCreated` SEQ 2; `OwnerMapper` REGION_TIMEZONE 1
  - most used combinations: `JdbcOwnerRepositoryImpl` {namedParameterJdbcTemplate} 2; `JpaOwnerRepositoryImpl` {em} 2; `AuditOwnerCreated` {SEQ} 2; `Owner` {email, householdId, telephone} 1; `Owner` {email} 1
- Reported, officefloor, the sinew shape at the method: 48 places, 139 uses; effective number of values 2.029 (over the thirds 2.200, 1.529, 2.013); the most used value's share 0.660; changes repeating a combination already used there 0.178 of 73
  - most used values: `RespondWithOwnerCreated service` owner 3; `RespondWithOwnerCreated service` dto 3; `OwnerMapper locality` owner 3; `RejectDuplicateOwnerIdentity service` existing 3; `ValidateOwner service` request 2
  - most used combinations: `OwnerMapper locality` {owner} 3; `ValidateOwner service` {binding, request} 2; `RespondWithOwnerCreated service` {dto, owner, ownerRepository} 2; `RejectDuplicateOwnerIdentity service` {existing, owner} 2; `OwnerMapper locality` {owner} 2
- Reported, spring, the sinew shape at the class: 6 places, 61 uses; effective number of values 1.567 (over the thirds 1.749, 1.482, 1.786); the most used value's share 0.807; changes repeating a combination already used there 0.714 of 56
  - most used values: `OwnerRestControllerV1` clinicService 25; `OwnerRestControllerV1` clinicService 16; `OwnerRestControllerV1` ownerMapper 5; `OwnerRestControllerV1` ownerMapper 2; `OwnerLocality` REGION_TIMEZONE 2
  - most used combinations: `OwnerRestControllerV1` {clinicService} 23; `OwnerRestControllerV1` {clinicService} 15; `OwnerRestControllerV1` {ownerMapper} 3; `OwnerRestControllerV1` {clinicService, ownerMapper} 2; `OwnerLocality` {REGION_TIMEZONE} 2
- Reported, spring, the sinew shape at the method: 39 places, 214 uses; effective number of values 1.828 (over the thirds 1.758, 1.877, 2.080); the most used value's share 0.716; changes repeating a combination already used there 0.443 of 122
  - most used values: `OwnerRestControllerV1 addOwner` owner 31; `OwnerRestControllerV1 addOwner` owner 24; `OwnerRestControllerV1 addOwner` ownerDto 12; `OwnerRestControllerV1 addOwner` ownerFieldsDto 11; `OwnerRestControllerV1 addOwner` existing 6
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 17; `OwnerRestControllerV1 addOwner` {owner} 10; `OwnerRestControllerV1 addOwner` {owner, ownerDto} 7; `OwnerRestControllerV1 addOwner` {ownerFieldsDto} 5; `OwnerRestControllerV1 getOwner` {owner, ownerDto} 4
- Reported, at the class on its fields only (as until 19 November 2026): 6.545 [5.187, 8.258]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 7.278 [5.915, 8.955]
- Reported, officefloor, the core's width at the class: 1.348 values a row (median 1, 23 rows); over the thirds of the stream 1.222, 1.375, 1.500
- Reported, spring, the core's width at the class: 1.438 values a row (median 1, 73 rows); over the thirds of the stream 1.333, 1.450, 1.565
- Reported, officefloor, the core's width at the method: 1.283 values a row (median 1, 60 rows); over the thirds of the stream 1.438, 1.208, 1.250
- Reported, spring, the core's width at the method: 1.681 values a row (median 1, 113 rows); over the thirds of the stream 1.511, 1.472, 2.156
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.189 [1.123, 1.259]; method 1.048 [0.987, 1.113]
- Reported, officefloor: 85 bound rows; at the class 1.188 fields stood by, 0 of 79 later intrusions bound to one of them (0.000); at the method 1.165 values stood by, 1 of 20 (0.050)
- Reported, officefloor, introduced there by the change: at the class 0.188 fields, 2 of 79 later intrusions bound to one of them (0.025), to one that stood by or was introduced 2 (0.025); at the method 1.235 values, 3 of 20 (0.150), to either 4 (0.200)
- Reported, spring: 169 bound rows; at the class 6.692 fields stood by, 727 of 2161 later intrusions bound to one of them (0.336); at the method 4.604 values stood by, 351 of 1276 (0.275)
- Reported, spring, introduced there by the change: at the class 0.207 fields, 9 of 2161 later intrusions bound to one of them (0.004), to one that stood by or was introduced 733 (0.339); at the method 1.562 values, 41 of 1276 (0.032), to either 379 (0.297)
- Reported, on log(1 + bystanders): class 1.064 [0.773, 1.355]; method 0.909 [0.321, 1.497]
- Reported, per value that stood by, the function arm: class not estimated (standard error not computed: bystanders_class); method 2.341 [0.120, 45.576]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.175 [1.113, 1.240]; method 1.051 [0.989, 1.116]; in the function arm, class 1.485 [0.734, 3.005]; method not estimated (standard error not computed: left_method)
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.973 [0.913, 1.037]; method 1.010 [0.949, 1.074]
- For information, the same on the problem's own lines: 1.241 [1.014, 1.520]
- Reported, per binding, any later change, bound or not: class 0.984 [0.917, 1.057]; method 1.010 [0.958, 1.064]
- Reported, per binding, existing hosts only: class 0.988 [0.936, 1.043]; method 1.010 [0.949, 1.074]
- Reported, per binding, without injected dependencies: class 0.946 [0.881, 1.015]; method 1.011 [0.945, 1.083]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 187 over 2 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.009 [0.006, 0.014]**
- **Within a class, the class's bystanders: 0.020 [0.017, 0.030]** (6 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.019 [0.015, 0.022]** (15 methods)
- Reported, within a place in the function arm: class 0.006 [0.002, 0.006]; method 0.006 [0.003, 0.008]
- Reported, method bystanders -0.002 [-0.011, 0.006]; class bystanders 0.012 [0.006, 0.017]
- Reported, without injected dependencies 0.017 [0.010, 0.024]; without constants -8.67e-05 [-0.006, 0.006]
- Reported, the function arm's slope: 0.005 [-0.004, 0.014]
- Reported, officefloor: 128 of 330 runs need a pre-existing value (0.612 free); per such run, needed 1.578, bystanders 2.023 (method 1.219, class 0.805; without constants 1.617); over the thirds of the stream 1.875, 1.359, 2.477; fields left behind per addition 0.552; method values introduced per addition 6.207
- Reported, spring: 187 of 321 runs need a pre-existing value (0.417 free); per such run, needed 1.540, bystanders 12.278 (method 5.139, class 7.139; without constants 8.642); over the thirds of the stream 7.808, 12.160, 15.082; fields left behind per addition 0.469; method values introduced per addition 4.664
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) -0.022 [-0.081, 0.036]; on the checkpoint index 0.000924 [-0.004, 0.006]
- Reported, bindings in the function arm: on host size 0.061 [-0.043, 0.166]
- Reported, bindings at class level (methods arm): on class size 0.006 [-0.095, 0.107]
- Reported, bindings without injected dependencies: on host size -0.023 [-0.079, 0.032]; class level on class size -0.031 [-0.110, 0.048]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -1.568 [-1.873, -1.291]**
- **Their slope on the checkpoint index (interaction): -0.003 [-0.011, 0.005]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.092 [0.047, 0.190]; at the method 0.171 [0.113, 0.193]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.679 [0.635, 0.705]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 16.600 (Java 10.892, wiring 5.708); spring 23.567 (Java 23.567, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.604 [1.381, 1.844]; per checkpoint: officefloor 2.500 (Java 1.950, wiring 0.550); spring 1.558 (Java 1.558, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.024 [3.78e-14, 0.032]; at the method 0.200 [0.065, 0.232]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.358 (3 uses of 31 values in 23 rows), periphery 0.222; at the method core 0.999 (18 uses of 77 values in 60 rows), periphery 0.376
- Reported, spring, uses per 100 values and later checkpoints: at the class core 16.515 (437 uses of 105 values in 73 rows), periphery 2.027; at the method core 18.652 (858 uses of 190 values in 113 rows), periphery 2.039
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.333, wiring files changed again 0.492
- Reported, spring: per checkpoint, classes its bound code goes back into 0.792, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.421 [0.291, 0.609]; with wiring files 1.042 [0.786, 1.381]
- Reported, bystanders without injected dependencies: arm -1.177 [-1.527, -0.828], slope -0.011 [-0.020, -0.001]
- Reported, the needed values, function arm against methods arm: 0.020 [-0.039, 0.080] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 13.5 positions -0.325 [-0.462, -0.189]; slope on host size 0.095 [-0.017, 0.207]
- Reported, the arm difference in bindings at a host of 10 positions -0.354 [-0.480, -0.227]; 25 positions -0.267 [-0.443, -0.091]; 50 positions -0.201 [-0.439, 0.036]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.138 [1.105, 1.172], in band: yes
- Reported, the ratio of the totals: 0.907
- Wiring growth: slope -0.010, interval [-0.013642678521811615, -0.0071130869686023895], against: no
- Wiring concentration: largest file 0.174, against: no
- Reported, bindings without parameters: arm -0.185 [-0.333, -0.037], slope 0.043 [-0.079, 0.164]
- Reported, bindings without injected dependencies: arm -0.276 [-0.408, -0.143], slope 0.094 [-0.015, 0.203]
- Reported, trajectory of the bindings (arm × checkpoint): 0.003 [-0.003, 0.009]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **descriptive only** (p 1)
- **Weighted links added, function arm / methods arm, for the same logic: 1.397 [1.335, 1.411]** (one-sided p 1; cluster bootstrap); Wald: 1.397 [1.233, 1.583]
- **The gap over the stream (arm × checkpoint index): 0.662 [0.522, 0.816]** (one-sided p 0.000999; cluster bootstrap); Wald: 0.662 [0.434, 1.010]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.367 [1.198, 1.559], over the stream 0.689 [0.440, 1.076]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.597 [1.405, 1.815], over the stream 0.603 [0.394, 0.922]
- Weight added a checkpoint: officefloor 13.129, spring 8.364; links added: officefloor 6.698, spring 3.712; logic added: officefloor 11.103, spring 8.983
- Reported, call links weighed: function arm / methods arm 1.263 [1.093, 1.460], over the stream 0.826 [0.505, 1.353]; a checkpoint officefloor 10.836, spring 7.483
- Reported, state links weighed: function arm / methods arm 1.186 [0.818, 1.719], over the stream 0.735 [0.217, 2.484]; a checkpoint officefloor 0.750, spring 0.619
- Reported, constant links weighed: function arm / methods arm 2.027 [0.955, 4.305], over the stream 0.336 [0.061, 1.853]; a checkpoint officefloor 0.517, spring 0.263
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 1.026, spring 0
- Reported, lost links weighed: function arm / methods arm 3.660 [2.236, 5.992], over the stream 0.604 [0.110, 3.302]; a checkpoint officefloor 4.784, spring 1.627
- Reported, without the logic in the model: arm 1.698 [1.465, 1.970], over the stream 0.502 [0.301, 0.838]; the methods arm's own rise over the stream 1.614 [0.856, 3.042]; links per e-fold logic 2.190 [1.911, 2.509]
- Reported, officefloor: 116 checkpoints; links added a checkpoint 6.698 (call 4.405, state 0.750, constant 0.517, flow 1.026; lost 2.422); over the thirds 5.950, 6.725, 7.500; links per position of logic 0.603; the tree's links per method at the end 1.898
  - weighed: 13.129 a checkpoint (call 10.836, state 0.750, constant 0.517, flow 1.026; lost 4.784); per position of logic 1.182; wiring edges whose weight could not be read from the Java (weighed 1) 2 of 119
  - its call links by caller: from wired functions 3.207, from other methods 1.198 (over the thirds 0.475, 1.150, 2.056); within the caller's class 0.759, across classes 3.647
- Reported, spring: 118 checkpoints; links added a checkpoint 3.712 (call 2.831, state 0.619, constant 0.263, flow 0.000; lost 0.678); over the thirds 2.775, 3.350, 5.079; links per position of logic 0.413; the tree's links per method at the end 1.873
  - weighed: 8.364 a checkpoint (call 7.483, state 0.619, constant 0.263, flow 0.000; lost 1.627); per position of logic 0.931; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 2.831 (over the thirds 2.050, 2.750, 3.737); within the caller's class 1.263, across classes 1.568

## H6, shape does not draw code in

- **unresolved** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 183), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 169); reported, two-sided (0.800 to 1.250): unresolved
  - s4_cognitive (method): 0.817 [0.328, 1.456], one-sided p 0.113 (two-sided TOST p 0.476)
  - m_cyclomatic (method): 0.603 [0.353, 1.014], one-sided p 0.010 (two-sided TOST p 0.814)
  - Left out by the variation rule: s1_long ({'officefloor': 7, 'spring': 72})
  - The class measures are not tested here: later arrivals in 17 distinct classes (at least 10 needed), the busiest holding 0.918 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over m_cyclomatic, m_fanout, s4_cognitive; wholly above the margin: m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s4_cognitive 0.963 [0.665, 1.395]; s5_class_gini 0.326 [0.255, 0.417]
- Reported, that block on class-level intrusion: s4_cognitive 1.119 [0.825, 1.518]; s5_class_gini 1.042 [0.883, 1.231]
- Reported, that block without the problem terms, the bindings and the bystanders: s4_cognitive 2.741 [2.250, 3.339]; s5_class_gini 0.332 [0.246, 0.448]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 4.159 [2.464, 7.019]; c_cbo 1.232 [0.759, 2.000]; c_fanout 1.232 [0.759, 2.000]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 2.319 [1.332, 4.036], at the class 1.121 [0.876, 1.435]; left out by the variation rule: s2_stuck ({'officefloor': 0, 'spring': 59})
- Reported, junction × arm (s3_junction): 0.022 [0.004, 0.108]
- Reported, junction × arm (s3_junction_injection_aware): 0.105 [0.035, 0.314]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **descriptive only** (unresolved)
- **Forced: 1.259 [0.662, 2.394]** (n = 111, nbinom2; one-sided p below the margin 0.744)
- Reported, forced by binding with no alternative (H1's): 1.293 [0.640, 2.612]; forced without the change's size: 2.655 [1.296, 5.441]
- Reported, the spread's rise over the stream (end against start): all units 0.359 [0.118, 1.096] (n = 111, nbinom2); forced units not estimated (standard error not computed: x) (n = 58, nbinom2); unforced units 0.099 [0.009, 1.086] (n = 53, poisson)
- Reported, methods arm: 111 units, 1.360 existing classes a unit (1.450 with new ones), 0.315 in more than one; units with a forced placement 0.523, their classes 1.517 against 1.189; over the thirds, all 1.306, 1.324, 1.447; forced 1.333, 1.600, 1.636; unforced 1.267, 1.136, 1.188
- Reported, function arm: 99 units, 1.687 existing classes a unit (2.242 with new ones), 0.434 in more than one; units with a forced placement 0.192, their classes 2.579 against 1.475; over the thirds, all 1.258, 1.543, 2.242; forced 2.333, 2, 3.111; unforced 1.143, 1.429, 1.917
- Reported, the function arm: forced 1.758 [1.032, 2.994]; rise not estimated (standard error not computed: x); function arm / methods arm: 0.551 [0.222, 1.367]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 706.000 positions; forced 0.127, chosen 0.020, unbound 0.853; forced over the thirds 0.130, 0.161, 0.090
- spring arm: 975.000 positions; forced 0.360, chosen 0.054, unbound 0.586; forced over the thirds 0.358, 0.254, 0.466

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.127, public 0.020, unbound 0.853
- spring arm: private 0.360, package 0.022, public 0.031, unbound 0.588

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 90.000 positions forced (0.127 of the growth, 29 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 351.000 positions forced (0.360 of the growth, 77 placements); own private members 0.524; injected only 0.476 (another class already holds the dependencies 0.453, none yet 0.023)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 193 calls added over 118 units; in units with a forced placement 18 (0.093), in the others 116; between existing classes changed together 9 (0.047), of it in forced units 1 (0.005)
- spring arm: 70 calls added over 118 units; in units with a forced placement 55 (0.786), in the others 15; between existing classes changed together 6 (0.086), of it in forced units 4 (0.057)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 4.712 [2.230, 9.958] (7 pairs, 37 rows)
- officefloor arm: 86 pairs of classes changed together, 18 more than once; of those, coupling rose in 3 and fell in 0
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/202608081920/chain0), changed together 4 times, calls between them 3 → 10
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/202608081920/chain1), changed together 4 times, calls between them 2 → 7
  - candidate for redistribution: `AuditOwnerCreated` and `OwnerMapper` (officefloor/202608081920/chain0), changed together 3 times, calls between them 0 → 1
- spring arm: 16 pairs of classes changed together, 7 more than once; of those, coupling rose in 3 and fell in 0
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608081920/chain1), changed together 10 times, calls between them 3 → 12
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608081920/chain0), changed together 10 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerMapper` (spring/202608081920/chain0), changed together 3 times, calls between them 6 → 9

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 23: contained 5 (0.217), problem or reuse 4 (0.174), other 14 (0.609)
  - calls of forced changes: problem 0, reuse 24, other 14
  - calls of unforced changes: problem 0, reuse 124, other 78
- spring arm, forced class rows 59: contained 14 (0.237), problem or reuse 25 (0.424), other 20 (0.339)
  - calls of forced changes: problem 0, reuse 91, other 37
  - calls of unforced changes: problem 0, reuse 36, other 18

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- officefloor arm, split: 10 classes with two or more forced changes; flagged 0, of which 0 with groups changed with different classes
- officefloor arm, concentrate: 82 pairs changed together, 6 at least three times; flagged 0
- spring arm, split: 4 classes with two or more forced changes; flagged 2, of which 1 with groups changed with different classes
  - `OwnerRestControllerV1` (spring/202608081920/chain0, at 32): groups clinicService, normaliseIdentity(), ownerMapper, toBusinessDay(), toE164() | nextCustomerCode(); changed with different classes: no
  - `OwnerRestControllerV1` (spring/202608081920/chain1, at 22): groups clinicService, normalizeTelephone() | MAX_OWNERS_PER_DAY, countOwnersRegisteredOn(), toBusinessDay(); changed with different classes: yes
- spring arm, concentrate: 16 pairs changed together, 5 at least three times; flagged 1
  - `Owner` and `OwnerRestControllerV1` (spring/202608081920/chain0): changed together 10 times, the same data 0.556

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.748 [0.654, 0.842] (322 classes); within a class as it grows 0.709 [0.547, 0.871] (48 classes, 155 changes)
  - surface a change added, forced against unforced at the same methods added: -0.184 [-0.721, 0.354]; forced -0.087 calls for 0.174 methods; unforced 0.485 calls for 0.826 methods
- spring arm: exponent across the classes of the last tree 0.749 [0.600, 0.897] (126 classes); within a class as it grows 0.649 [0.498, 0.801] (11 classes, 144 changes)
  - surface a change added, forced against unforced at the same methods added: 0.779 [0.430, 1.129]; forced 0.949 calls for 0.864 methods; unforced 0.224 calls for 1.094 methods
- Ripple, officefloor arm, forced, opened: 14 new calls; 1 reach a method changed later, 2 later changes, 0 of them changing the caller too (0.000; by chance 0.034; ratio 0.000)
- Ripple, officefloor arm, forced, existing: 24 new calls; 2 reach a method changed later, 2 later changes, 0 of them changing the caller too (0.000; by chance 0.060; ratio 0.000)
- Ripple, officefloor arm, unforced, opened: 78 new calls; 3 reach a method changed later, 5 later changes, 1 of them changing the caller too (0.200; by chance 0.084; ratio 2.375)
- Ripple, officefloor arm, unforced, existing: 124 new calls; 2 reach a method changed later, 3 later changes, 0 of them changing the caller too (0.000; by chance 0.058; ratio 0.000)
- Ripple, spring arm, forced, opened: 37 new calls; 6 reach a method changed later, 7 later changes, 5 of them changing the caller too (0.714; by chance 0.674; ratio 1.060)
- Ripple, spring arm, forced, existing: 91 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, spring arm, unforced, opened: 18 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, spring arm, unforced, existing: 36 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 16 at the end; blocks 8.750, volume a block 5.636, largest block 0.487, internal links a block 0.613; growth exponent 0.617 [0.408, 0.793] (17 containers that grew)
- officefloor, class, rest: 306 at the end; blocks 2.007, volume a block 3.409, largest block 0.870, internal links a block 0.231; growth exponent 0.170 [0.035, 0.380] (30 containers that grew)
- officefloor, class, all: 322 at the end; blocks 2.342, volume a block 3.519, largest block 0.851, internal links a block 0.250; growth exponent 0.432 [0.238, 0.603] (47 containers that grew)
- officefloor, flow, concentrations: 3 at the end; blocks 28.000, volume a block 7.263, largest block 0.135, internal links a block 1.395; growth exponent 0.627 [0.242, 0.699] (3 containers that grew)
- officefloor, flow, rest: 93 at the end; blocks 2.409, volume a block 2.389, largest block 0.688, internal links a block 0.909; growth exponent 0.252 [0.000, 0.314] (7 containers that grew)
- officefloor, flow, all: 96 at the end; blocks 3.208, volume a block 2.542, largest block 0.671, internal links a block 0.925; growth exponent 0.511 [0.201, 0.629] (10 containers that grew)
- spring, class, concentrations: 10 at the end; blocks 17.800, volume a block 6.567, largest block 0.340, internal links a block 0.907; growth exponent 0.603 [0.411, 1.048] (7 containers that grew)
- spring, class, rest: 116 at the end; blocks 4.776, volume a block 3.782, largest block 0.563, internal links a block 0.633; growth exponent 0.515 [0.360, 1.452] (2 containers that grew)
- spring, class, all: 126 at the end; blocks 5.810, volume a block 4.003, largest block 0.545, internal links a block 0.654; growth exponent 0.595 [0.416, 0.950] (9 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 116 units in 2 repositories; private share 0.381 of 417.000 introduced; forced share 0.127; opened per class row 0.815 (157 rows); class methods mean 9.242, median 3.000; splits per unit 0.000; median tokens 33398.500
- officefloor, below 200k: 116 units in 2 repositories (too thin); private share 0.381 of 417.000 introduced; forced share 0.127; opened per class row 0.815 (157 rows); class methods mean 9.242, median 3.000; splits per unit 0.000; median tokens 33398.500
- spring, all: 113 units in 2 repositories; private share 0.575 of 266.000 introduced; forced share 0.360; opened per class row 0.590 (144 rows); class methods mean 20.556, median 20.000; splits per unit 0.018; median tokens 28992.000
- spring, below 200k: 113 units in 2 repositories (too thin); private share 0.575 of 266.000 introduced; forced share 0.360; opened per class row 0.590 (144 rows); class methods mean 20.556, median 20.000; splits per unit 0.018; median tokens 28992.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 103, spring 158
  - H1, placements with no other place, at the class: half-way 0.649 [0.360, 1.091], rise 0.535 [0.103, 3.504] (a checkpoint: officefloor 0.280, spring 0.492)
  - the same at the method (reported under every rule): half-way 0.654 [0.328, 1.305], rise 1.878 [0.419, 8.410] (a checkpoint: officefloor 0.254, spring 0.383)
  - H4, later intrusion at the class: 0.087 [0.049, 0.144]
  - H4, later intrusion at the method: 0.250 [0.183, 0.280]
  - H2, uses of a core value at the class: 0.024 [3.78e-14, 0.032] (core records: function 23, methods 73)
  - H2, uses of a core value at the method: 0.255 [0.127, 0.279] (core records: function 91, methods 113)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 76, spring 158
  - H1, placements with no other place, at the class: half-way 0.649 [0.383, 1.098], rise 0.535 [0.098, 2.916] (a checkpoint: officefloor 0.280, spring 0.492)
  - the same at the method (reported under every rule): half-way 0.419 [0.190, 0.922], rise 2.775 [0.479, 16.080] (a checkpoint: officefloor 0.169, spring 0.383)
  - H4, later intrusion at the class: 0.092 [0.050, 0.172]
  - H4, later intrusion at the method: 0.171 [0.101, 0.292]
  - H2, uses of a core value at the class: 0.024 [0.006, 0.101] (core records: function 23, methods 73)
  - H2, uses of a core value at the method: 0.200 [0.088, 0.458] (core records: function 60, methods 113)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 76, spring 141
  - H1, placements with no other place, at the class: half-way 0.649 [0.360, 1.091], rise 0.535 [0.103, 3.504] (a checkpoint: officefloor 0.280, spring 0.492)
  - the same at the method (reported under every rule): half-way 0.593 [0.305, 1.152], rise 1.363 [0.218, 8.510] (a checkpoint: officefloor 0.169, spring 0.275)
  - H4, later intrusion at the class: 0.106 [0.049, 0.217]
  - H4, later intrusion at the method: 0.185 [0.115, 0.239]
  - H2, uses of a core value at the class: 0.095 [1.18e-13, 1.684] (core records: function 23, methods 42)
  - H2, uses of a core value at the method: 0.189 [0.062, 0.240] (core records: function 60, methods 108)

## Reported readings: choice, formation, review

- Choice, officefloor: 32 of 57 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.000, median distinct hosts 4
- Choice, spring: 22 of 53 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.500, median distinct hosts 4
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far -0.145 [-1.346, 1.057] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far -0.133 [-0.558, 0.293] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.203 [0.029, 0.378] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class -0.061 [-0.330, 0.208] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 183): later intrusion per value that stood by, size held fixed, 0.951 [0.916, 0.987] (predicted above 1); per log of size, with what stood by held fixed, 2.586 [1.954, 3.421]; size alone 2.186 [1.709, 2.798]; within arms, bystanders 0.922 [0.886, 0.959] and size 2.206 [1.778, 2.737]; Spearman's rho of size with what stood by: pooled 0.889, officefloor 0.214, spring 0.913
- Size or data, at the method (both arms pooled, no arm term, n = 234): later intrusion per value that stood by, size held fixed, 1.001 [0.974, 1.029] (predicted above 1); per log of size, with what stood by held fixed, 3.149 [2.470, 4.015]; size alone 3.170 [2.597, 3.870]; within arms, bystanders 0.993 [0.963, 1.025] and size 3.213 [2.502, 4.126]; Spearman's rho of size with what stood by: pooled 0.855, officefloor 0.564, spring 0.902
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share – [no interval] over 2 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share – [no interval] over 2 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 1310 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 1078 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 85 | 0.847 | 0.141 | 0.012 | 0.770 (n 73) | 0.634 | 0.842 (n 84) | 0.579 | 0.380 | 0.248 |
| officefloor | unbound | 279 | 0.108 | 0.434 | 0.459 | 0.506 (n 30) | 0.378 | 0.820 (n 149) | 0.731 | 0.535 | 0.352 |
| spring | bound | 169 | 0.757 | 0.243 | 0.000 | 0.868 (n 128) | 0.894 | 0.936 (n 169) | 0.880 | 0.877 | 0.947 |
| spring | unbound | 145 | 0.034 | 0.793 | 0.172 | 0.994 (n 5) | 0.907 | 0.932 (n 120) | 0.804 | 1.000 | -0.359 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.246 [0.147, 0.411] (shares {'officefloor': 0.541218637992832, 'spring': 0.827586206896552}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (169 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s4_cognitive | method | Campbell 2018, cognitive complexity | 183 | 0.817 [0.328, 1.456] | 0.113 | reaches above |
| c_gini | class | concentration of the class's positions (Gini) | 169 | 0.890 [0.700, 1.132] | 0.010 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 183 | 0.603 [0.353, 1.014] | 0.010 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 183 | 0.549 [0.402, 0.750] | 7.03e-06 | below |
| m_nesting | method | deepest nested block (CK) | 183 | 1.056 [0.872, 1.280] | 0.074 | reaches above |
| m_fanout | method | fan-out (CK) | 183 | 4.159 [2.464, 7.019] | 1.000 | above |
| m_halstead | method | Halstead 1977, volume | 183 | 3.242 [1.828, 5.750] | 0.997 | above |
| m_mi (reversed) | method | Maintainability Index | 183 | 1.671 [0.888, 3.147] | 0.775 | reaches above |
| m_duplicated | method | clone lines (jscpd) | 183 | 0.965 [0.813, 1.146] | 0.007 | below |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 169 | 0.950 [0.544, 1.661] | 0.210 | reaches above |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 169 | 0.794 [0.580, 1.086] | 0.009 | below |
| c_tcc (reversed) | class | Bieman and Kang 1995 (CK) | 130 | 0.751 [0.608, 0.927] | 3.55e-05 | below |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 169 | 1.232 [0.759, 2.000] | 0.480 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 169 | 1.163 [0.621, 2.175] | 0.424 | reaches above |
| c_dit † | class | Chidamber and Kemerer 1994 (CK) | 169 | 0.103 [1.43e-119, 744703500332344954702702901607409480436777817767626235470842803461551800507328774196598770627234756907825156635754496.000] | 0.494 | reaches above |
| c_fanout | class | fan-out (CK) | 169 | 1.232 [0.759, 2.000] | 0.480 | reaches above |
| c_imports | class | import count (PMD) | 169 | 1.221 [0.736, 2.026] | 0.470 | reaches above |
| c_halstead | class | Halstead 1977, volume | 169 | 1.071 [0.189, 6.071] | 0.442 | reaches above |
| c_mi (reversed) † | class | Maintainability Index | 169 | 0.141 [0.088, 0.227] | 2.73e-14 | below |
| c_duplicated | class | clone lines (jscpd) | 169 | 1.410 [0.746, 2.664] | 0.622 | reaches above |

**Read the class rows with care.** Later arrivals fall in 17 distinct classes here, and the busiest holds 0.918 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): s1_long ({'officefloor': 7, 'spring': 72}), m_demeter ({'officefloor': 0, 'spring': 0}), c_god_class ({'officefloor': 0, 'spring': 85}), c_data_class ({'officefloor': 1, 'spring': 2}), c_demeter ({'officefloor': 0, 'spring': 0}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 11.102 (9.700, 11.325, 12.342) | 8.983 (6.525, 9.375, 11.050) | 1.285 [1.157, 1.427] | 0.638 [0.415, 0.980] |
| Organisation in bodies (positions) | 0.585 (0.550, 0.575, 0.632) | 0.517 (0.550, 0.400, 0.600) | 1.115 [0.836, 1.488] | 0.781 [0.228, 2.670] |
| Declarations (lines outside bodies) | 7.559 (7.250, 7.075, 8.395) | 4.542 (2.950, 4.025, 6.650) | 1.710 [1.352, 2.162] | 0.299 [0.167, 0.537] |
| Wiring (lines) | 2.305 (3.150, 2.350, 1.368) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 10.449 (10.950, 10.000, 10.395) | 5.058 (3.500, 4.425, 7.250) | 2.106 [1.735, 2.558] | 0.257 [0.136, 0.486] |
| Imports (lines) | 4.195 (5.425, 3.875, 3.237) | 0.633 (0.350, 0.500, 1.050) | 8.500 [5.627, 12.841] | 0.084 [0.018, 0.402] |
| Where logic landed: methods that existed | 2.254 (1.100, 2.550, 3.158) | 3.150 (3.050, 2.550, 3.850) | 0.643 [0.516, 0.802] | 3.748 [1.542, 9.109] |
| Where logic landed: new called methods | 5.432 (3.850, 5.250, 7.289) | 5.833 (3.475, 6.825, 7.200) | 0.870 [0.689, 1.099] | 0.688 [0.259, 1.826] |
| Where logic landed: new wired functions | 3.415 (4.750, 3.525, 1.895) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.873 (0.425, 0.800, 1.421) | 1.108 (0.900, 0.975, 1.450) | 0.788 [0.623, 0.996] | 2.229 [0.918, 5.412] |
| New wired functions | 0.576 (0.850, 0.575, 0.289) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.263 (1.125, 1.100, 1.579) | 1.133 (0.700, 1.200, 1.500) | 1.114 [0.895, 1.386] | 0.487 [0.203, 1.169] |
| Handed along: parameters of new called methods | 1.390 (1.300, 1.100, 1.789) | 1.383 (0.750, 1.550, 1.850) | 1.064 [0.871, 1.301] | 0.460 [0.202, 1.046] |
| Declared: injected parameters of new wired functions | 1.119 (1.550, 1.000, 0.789) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.788 (3.125, 2.375, 2.868) | 1.642 (1.025, 1.750, 2.150) | 1.737 [1.450, 2.082] | 0.264 [0.127, 0.549] |
| Handed along: values callers pass new methods | 0.025 (0.025, 0.025, 0.026) | 0.333 (0.100, 0.525, 0.375) | 0.076 [0.025, 0.230] | 0.112 [0.001, 11.066] |
| Introduced: parameters and locals | 6.102 (6.450, 5.900, 5.947) | 4.392 (3.275, 4.525, 5.375) | 1.464 [1.297, 1.653] | 0.401 [0.249, 0.645] |
| Introduced: fields left in existing classes | 0.542 (0.400, 0.550, 0.684) | 0.450 (0.375, 0.375, 0.600) | 1.195 [0.797, 1.792] | 1.000 [0.289, 3.459] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 0.667
- officefloor: organisation's share of logic and organisation together 0.485 (118 checkpoints)
- spring: organisation's share of logic and organisation together 0.360 (120 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 24 (2) | 0.991, 0.988 (of 8019 and 7085) | 0.990, 0.987 (of 7090 and 6156) | 1.000, 1.000 (of 37 and 37) | 1.000 of 21, 1.000 of 5, 1.000 of 11 |
| spring | 24 (2) | 0.988, 0.981 (of 9134 and 8366) | 0.985, 0.976 (of 7591 and 6823) | 1.000, 1.000 (of 24 and 24) | 1.000 of 60, 1.000 of 17, 1.000 of 23 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.991, calls leaving the class 0.990; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 700; its calls to a method with no body in the tree (an interface's) 910; checkpoints read with the project's libraries on the classpath 24 of 24
- spring: methods matched between the two 0.994, hosts 0.966; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.988, calls leaving the class 0.985; the instrument's calls the compiler left unresolved (unverified) 5; the compiler's calls to an application method's name it could not resolve 550; its calls to a method with no body in the tree (an interface's) 936; checkpoints read with the project's libraries on the classpath 24 of 24

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method no, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint no, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | 202608081920 | 0 | `fd20d15d174f` |
| officefloor | 202608081920 | 1 | `f42143fc31aa` |
| spring | 202608081920 | 0 | `910f79c09e85` |
| spring | 202608081920 | 1 | `c82c0a03bf71` |
