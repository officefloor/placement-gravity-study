# petclinic-impact_gated-202609010045

Role: **secondary**. Chains: officefloor 10, spring 10.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | not supported | 1.000 |
| H3 | secondary | reversed | 1 |
| H4 | confirmatory | not supported | 1.000 |
| H5 | confirmatory | reversed | 1.000 |
| H6 | secondary | supported | 0.000999 |
| H7 | secondary | not supported | 1 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 1)
- **Forced per checkpoint, function arm / methods arm: 0.234 [0.137, 0.353]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 23.711 [7.892, 96.230]** (one-sided p 1; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.144, spring 0.297; the methods arm's own rise over the stream 4.388 [2.379, 8.094]
- Reported, choice narrows at the class: 0.473 [0.192, 0.998] (n = 256; one-sided p 0.025; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.473 [0.168, 1.336]
- Reported, methods arm at the class: 256 rows, 0.695 forced, 2.188 alternatives a row; over the thirds, forced 0.634, 0.691, 0.731; alternatives 2.521, 2.345, 1.938
- Reported, function arm at the class: 87 rows, 0.989 forced, 0.011 alternatives a row; over the thirds, forced 1, 1, 0.985; alternatives 0, 0, 0.015
- Reported, the function arm's ratio at the class: 1.166 [4.02e-05, 33768.281]; function arm / methods arm: 0.002 [3.3e-07, 12.432]
- Reported, choice narrows at the method: 5.080 [3.039, 9.023] (n = 398; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 5.080 [3.439, 7.502]
- Reported, methods arm at the method: 398 rows, 0.337 forced, 5.161 alternatives a row; over the thirds, forced 0.448, 0.366, 0.263; alternatives 2.271, 4.286, 7.137
- Reported, function arm at the method: 303 rows, 0.376 forced, 6.043 alternatives a row; over the thirds, forced 0.500, 0.566, 0.249; alternatives 3.700, 3.226, 7.994
- Reported, the function arm's ratio at the method: 6.296 [2.777, 14.275]; function arm / methods arm: 0.930 [0.446, 1.938]
- Reported, at the method by type alone over the whole tree (as first built): 3.041 [2.056, 4.498]; methods on a host's control flow, per arm: officefloor 41.026, spring 29.575; by type over the whole tree: officefloor 23.680, spring 22.508; calls to a name the application declares that were followed by their receiver's type: 0.863 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.691; method values of no declared type left out of the match: 23

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (731 of 2988 problem and host rows, both arms; 442 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 12.113 [4.641, 35.710]** (cluster bootstrap; Wald: 12.113 [8.878, 16.528])
- **At the method (its values): 8.806 [6.061, 14.158]** (cluster bootstrap; Wald: 8.806 [6.953, 11.152])
- **A core value come back to, function arm / methods arm, at the class: 0.280 [2.06e-09, 1.241]** (needed below 1; one-sided p 0.047; cluster bootstrap; core records: methods arm 187 (300 uses), function arm 39 (3 uses))
- **A core value come back to, function arm / methods arm, at the method: 1.083 [0.735, 1.826]** (needed below 1; one-sided p 0.694; cluster bootstrap; core records: methods arm 358 (1205 uses), function arm 274 (292 uses))
- Reported, the function arm: class 2.619 [0.664, 10.328]; method 2.151 [1.806, 2.562]
- Reported, officefloor, how bound uses are spread: at the class 28 uses of 21 fields, 0.929 to a chain's three most used, 0.464 to fields no checkpoint introduced; of 153 fields introduced, 9 used by later bound code (0.059); at the method 644 uses of 355 values, 0.255 to the three most used, 0.275 to values no checkpoint introduced; of 2755 introduced, 295 used later (0.107)
- Reported, spring, how bound uses are spread: at the class 163 uses of 88 fields, 0.601 to a chain's three most used, 0.798 to fields no checkpoint introduced; of 177 fields introduced, 20 used by later bound code (0.113); at the method 619 uses of 327 values, 0.384 to the three most used, 0.376 to values no checkpoint introduced; of 2471 introduced, 232 used later (0.094)
- Reported, officefloor, the sinew shape at the class: 18 places, 28 uses; effective number of values 1.156 (over the thirds 1.750, 1.000, 1.000); the most used value's share 0.926; changes repeating a combination already used there 0.240 of 25
  - most used values: `SaveOwner` EVENT_SEQ 2; `SaveOwner` EVENT_SEQ 2; `RespondWithOwnerCreated` SEQ 2; `RespondWithOwnerCreated` SEQ 2; `AuditOwnerCreated` SEQ 2
  - most used combinations: `EmitOwnerCreatedEvent` {SEQ} 2; `AuditOwnerCreated` {SEQ} 2; `RespondWithOwnerCreated` {SEQ} 2; `RespondWithOwnerCreated` {SEQ} 2; `SaveOwner` {EVENT_SEQ} 2
- Reported, officefloor, the sinew shape at the method: 167 places, 644 uses; effective number of values 1.992 (over the thirds 2.000, 1.859, 2.065); the most used value's share 0.649; changes repeating a combination already used there 0.240 of 317
  - most used values: `RespondWithOwner service` dto 13; `RespondWithOwner service` owner 11; `RespondWithOwnerCreated service` owner 10; `RespondWithOwner service` owner 9; `RespondWithOwner service` dto 9
  - most used combinations: `RespondWithOwnerCreated service` {dto, owner} 5; `RespondWithOwner service` {dto, owner} 5; `BuildOwner service` {owner} 4; `RespondWithOwnerCreated service` {membershipLevel, owner} 4; `RespondWithOwnerCreated service` {dto, owner, ownerRepository} 4
- Reported, spring, the sinew shape at the class: 63 places, 163 uses; effective number of values 1.319 (over the thirds 1.525, 1.286, 1.148); the most used value's share 0.890; changes repeating a combination already used there 0.451 of 153
  - most used values: `OwnerRestControllerV1` clinicService 17; `OwnerRestControllerV1` clinicService 12; `OwnerRestControllerV1` clinicService 7; `Owner` address 5; `Owner` telephone 4
  - most used combinations: `OwnerRestControllerV1` {clinicService} 17; `OwnerRestControllerV1` {clinicService} 12; `OwnerRestControllerV1` {clinicService} 7; `Owner` {address} 5; `OwnerRestControllerV1` {clinicService} 4
- Reported, spring, the sinew shape at the method: 192 places, 619 uses; effective number of values 1.618 (over the thirds 1.653, 1.605, 1.557); the most used value's share 0.749; changes repeating a combination already used there 0.367 of 398
  - most used values: `OwnerRestControllerV1 addOwner` owner 21; `OwnerRestControllerV1 addOwner` owner 16; `OwnerRestControllerV1 addOwner` owner 16; `OwnerRestControllerV1 addOwner` owner 15; `OwnerRestControllerV1 addOwner` owners 15
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 15; `OwnerRestControllerV1 addOwner` {owner} 12; `OwnerRestControllerV1 addOwner` {owner, owners} 11; `OwnerRestControllerV1 addOwner` {owner, owners} 10; `OwnerRestControllerV1 addOwner` {owner, owners} 7
- Reported, at the class on its fields only (as until 19 November 2026): 6.604 [4.600, 9.482]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 12.243 [9.006, 16.644]
- Reported, officefloor, the core's width at the class: 1.077 values a row (median 1, 39 rows); over the thirds of the stream 1, 1.062, 1.100
- Reported, spring, the core's width at the class: 1.086 values a row (median 1, 187 rows); over the thirds of the stream 1.062, 1.029, 1.250
- Reported, officefloor, the core's width at the method: 1.354 values a row (median 1, 274 rows); over the thirds of the stream 1.270, 1.370, 1.387
- Reported, spring, the core's width at the method: 1.547 values a row (median 1, 358 rows); over the thirds of the stream 1.604, 1.532, 1.486
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.420 [1.298, 1.553]; method 1.741 [1.234, 2.458]
- Reported, officefloor: 330 bound rows; at the class 0.127 fields stood by, 0 of 367 later intrusions bound to one of them (0.000); at the method 1.658 values stood by, 93 of 319 (0.292)
- Reported, officefloor, introduced there by the change: at the class 0.070 fields, 0 of 367 later intrusions bound to one of them (0.000), to one that stood by or was introduced 0 (0.000); at the method 0.670 values, 48 of 319 (0.150), to either 135 (0.423)
- Reported, spring: 488 bound rows; at the class 2.057 fields stood by, 250 of 1419 later intrusions bound to one of them (0.176); at the method 1.055 values stood by, 200 of 1034 (0.193)
- Reported, spring, introduced there by the change: at the class 0.102 fields, 1 of 1419 later intrusions bound to one of them (0.000705), to one that stood by or was introduced 251 (0.177); at the method 0.805 values, 33 of 1034 (0.032), to either 224 (0.217)
- Reported, on log(1 + bystanders): class 2.163 [1.603, 2.724]; method not estimated (standard error not computed: log_by_method)
- Reported, per value that stood by, the function arm: class not estimated (standard error not computed: bystanders_class); method 3.018 [2.054, 4.435]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.388 [1.275, 1.512]; method 1.701 [1.413, 2.046]; in the function arm, class 0.288 [0, –]; method 1.470 [1.246, 1.734]
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.915 [0.837, 0.999]; method 0.916 [0.803, 1.045]
- For information, the same on the problem's own lines: 1.136 [0.912, 1.416]
- Reported, per binding, any later change, bound or not: class 0.925 [0.844, 1.015]; method 0.900 [0.791, 1.025]
- Reported, per binding, existing hosts only: class 0.911 [0.833, 0.996]; method 0.946 [0.856, 1.046]
- Reported, per binding, without injected dependencies: class 0.876 [0.804, 0.953]; method 0.856 [0.777, 0.943]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 462 over 10 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: -0.014 [-0.018, -0.011]**
- **Within a class, the class's bystanders: 0.009 [0.006, 0.014]** (65 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.011 [0.007, 0.016]** (69 methods)
- Reported, within a place in the function arm: class 9.05e-05 [-0.002, 0.003]; method 0.009 [0.004, 0.016]
- Reported, method bystanders -0.007 [-0.014, -0.000531]; class bystanders -0.012 [-0.019, -0.006]
- Reported, without injected dependencies -0.010 [-0.016, -0.005]; without constants -0.015 [-0.023, -0.007]
- Reported, the function arm's slope: -0.000762 [-0.008, 0.007]
- Reported, officefloor: 507 of 1360 runs need a pre-existing value (0.627 free); per such run, needed 1.773, bystanders 1.509 (method 1.394, class 0.114; without constants 1.412); over the thirds of the stream 1.492, 1.621, 1.453; fields left behind per addition 0.269; method values introduced per addition 5.063
- Reported, spring: 462 of 1342 runs need a pre-existing value (0.656 free); per such run, needed 1.747, bystanders 3.377 (method 1.195, class 2.182; without constants 3.238); over the thirds of the stream 4.611, 4.030, 2.336; fields left behind per addition 0.325; method values introduced per addition 4.632
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) 0.037 [0.002, 0.071]; on the checkpoint index -0.003 [-0.007, 0.000747]
- Reported, bindings in the function arm: on host size 0.081 [0.030, 0.132]
- Reported, bindings at class level (methods arm): on class size 0.054 [0.026, 0.082]
- Reported, bindings without injected dependencies: on host size 0.009 [-0.026, 0.045]; class level on class size -0.000499 [-0.028, 0.027]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -0.417 [-0.573, -0.265]**
- **Their slope on the checkpoint index (interaction): 0.015 [0.008, 0.021]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.623 [0.443, 0.903]; at the method 1.035 [0.698, 1.508]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.976 [0.746, 1.387]** (needed below 1; one-sided p 0.430; cluster bootstrap); per checkpoint: officefloor 9.502 (Java 6.612, wiring 2.890); spring 10.832 (Java 10.832, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.191 [1.104, 1.287]; per checkpoint: officefloor 1.777 (Java 1.455, wiring 0.322); spring 1.492 (Java 1.492, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.280 [2.06e-09, 1.241]; at the method 1.083 [0.735, 1.826]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.452 (3 uses of 42 values in 39 rows), periphery 0.124; at the method core 4.053 (292 uses of 371 values in 274 rows), periphery 2.604
- Reported, spring, uses per 100 values and later checkpoints: at the class core 5.387 (300 uses of 203 values in 187 rows), periphery 0.354; at the method core 8.089 (1205 uses of 554 values in 358 rows), periphery 1.034
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.277, wiring files changed again 0.302
- Reported, spring: per checkpoint, classes its bound code goes back into 0.495, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.559 [0.438, 0.713]; with wiring files 1.169 [0.990, 1.380]
- Reported, bystanders without injected dependencies: arm -0.123 [-0.247, 0.002], slope 0.010 [0.006, 0.015]
- Reported, the needed values, function arm against methods arm: 0.006 [-0.036, 0.047] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 4.3 positions -0.380 [-0.431, -0.330]; slope on host size 0.029 [-0.030, 0.088]
- Reported, the arm difference in bindings at a host of 10 positions -0.356 [-0.428, -0.285]; 25 positions -0.330 [-0.446, -0.214]; 50 positions -0.310 [-0.464, -0.156]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.069 [0.954, 1.190], in band: yes
- Reported, the ratio of the totals: 0.862
- Wiring growth: slope -0.006, interval [-0.008268963601000278, -0.004148374548485691], against: no
- Wiring concentration: largest file 0.134, against: no
- Reported, bindings without parameters: arm -0.182 [-0.234, -0.129], slope -0.051 [-0.111, 0.008]
- Reported, bindings without injected dependencies: arm -0.327 [-0.391, -0.263], slope 0.052 [-0.008, 0.112]
- Reported, trajectory of the bindings (arm × checkpoint): 0.009 [0.006, 0.012]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **reversed** (p 1)
- **Weighted links added, function arm / methods arm, for the same logic: 1.222 [1.108, 1.347]** (one-sided p 1; cluster bootstrap); Wald: 1.222 [1.105, 1.351]
- **The gap over the stream (arm × checkpoint index): 0.900 [0.703, 1.160]** (one-sided p 0.237; cluster bootstrap); Wald: 0.900 [0.693, 1.169]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.224 [1.099, 1.363], over the stream 0.890 [0.675, 1.174]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.324 [1.203, 1.457], over the stream 0.685 [0.548, 0.858]
- Weight added a checkpoint: officefloor 9.889, spring 7.764; links added: officefloor 4.709, spring 3.458; logic added: officefloor 6.624, spring 6.120
- Reported, call links weighed: function arm / methods arm 1.173 [1.023, 1.344], over the stream 0.950 [0.691, 1.305]; a checkpoint officefloor 8.404, spring 6.841
- Reported, state links weighed: function arm / methods arm 0.779 [0.595, 1.019], over the stream 0.724 [0.294, 1.782]; a checkpoint officefloor 0.501, spring 0.632
- Reported, constant links weighed: function arm / methods arm 1.132 [0.902, 1.419], over the stream 0.823 [0.383, 1.764]; a checkpoint officefloor 0.324, spring 0.292
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 0.661, spring 0
- Reported, lost links weighed: function arm / methods arm 3.010 [2.176, 4.164], over the stream 0.048 [0.020, 0.117]; a checkpoint officefloor 2.303, spring 1.939
- Reported, without the logic in the model: arm 1.312 [1.134, 1.517], over the stream 0.743 [0.556, 0.994]; the methods arm's own rise over the stream 2.355 [1.215, 4.564]; links per e-fold logic 2.159 [1.993, 2.338]
- Reported, officefloor: 587 checkpoints; links added a checkpoint 4.709 (call 3.227, state 0.501, constant 0.324, flow 0.658; lost 1.208); over the thirds 3.980, 4.915, 5.267; links per position of logic 0.711; the tree's links per method at the end 1.785
  - weighed: 9.889 a checkpoint (call 8.404, state 0.501, constant 0.324, flow 0.661; lost 2.303); per position of logic 1.493; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 386
  - its call links by caller: from wired functions 2.191, from other methods 1.036 (over the thirds 0.265, 1.345, 1.529); within the caller's class 0.431, across classes 2.796
- Reported, spring: 590 checkpoints; links added a checkpoint 3.458 (call 2.534, state 0.632, constant 0.292, flow 0.000; lost 0.773); over the thirds 2.385, 3.500, 4.542; links per position of logic 0.565; the tree's links per method at the end 1.637
  - weighed: 7.764 a checkpoint (call 6.841, state 0.632, constant 0.292, flow 0.000; lost 1.939); per position of logic 1.269; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 2.534 (over the thirds 1.625, 2.785, 3.226); within the caller's class 0.676, across classes 1.858

## H6, shape does not draw code in

- **not above** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 664), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 676); reported, two-sided (0.800 to 1.250): outside
  - s4_cognitive (method): 0.669 [0.574, 0.761], one-sided p 0.000999 (two-sided TOST p 0.999)
  - m_cyclomatic (method): 0.669 [0.585, 0.752], one-sided p 0.000999 (two-sided TOST p 0.999)
  - Left out by the variation rule: s1_long ({'officefloor': 3, 'spring': 50})
  - The class measures are not tested here: later arrivals in 51 distinct classes (at least 10 needed), the busiest holding 0.610 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over m_cyclomatic, m_fanout, s4_cognitive; wholly above the margin: m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s4_cognitive 0.537 [0.481, 0.600]; s5_class_gini 0.700 [0.609, 0.804]
- Reported, that block on class-level intrusion: s4_cognitive 0.603 [0.550, 0.661]; s5_class_gini 0.963 [0.868, 1.068]
- Reported, that block without the problem terms, the bindings and the bystanders: s4_cognitive 0.813 [0.702, 0.941]; s5_class_gini 0.802 [0.665, 0.966]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 2.514 [2.190, 2.886]; c_cbo 1.568 [1.248, 1.970]; c_fanout 1.568 [1.248, 1.970]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 1.708 [1.344, 2.170], at the class 1.671 [1.378, 2.027]; left out by the variation rule: s2_stuck ({'officefloor': 0, 'spring': 0})
- Reported, junction × arm (s3_junction): 0.725 [0.447, 1.175]
- Reported, junction × arm (s3_junction_injection_aware): 0.975 [0.614, 1.547]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **not supported** (against)
- **Forced: 2.736 [2.104, 3.557]** (n = 398, nbinom2; one-sided p below the margin 1)
- Reported, forced by binding with no alternative (H1's): 2.216 [1.648, 2.979]; forced without the change's size: 3.684 [2.711, 5.008]
- Reported, the spread's rise over the stream (end against start): all units 2.797 [1.662, 4.706] (n = 398, nbinom2); forced units 1.860 [1.009, 3.429] (n = 152, nbinom2); unforced units 2.229 [0.799, 6.220] (n = 246, nbinom2)
- Reported, methods arm: 398 units, 1.550 existing classes a unit (2.020 with new ones), 0.372 in more than one; units with a forced placement 0.382, their classes 2.046 against 1.244; over the thirds, all 1.345, 1.362, 1.947; forced 1.692, 1.658, 2.581; unforced 1.138, 1.236, 1.386
- Reported, function arm: 367 units, 1.613 existing classes a unit (2.204 with new ones), 0.316 in more than one; units with a forced placement 0.117, their classes 3 against 1.429; over the thirds, all 1.139, 1.435, 2.106; forced 2, 2.833, 3.138; unforced 1.121, 1.286, 1.841
- Reported, the function arm: forced 1.937 [1.425, 2.632]; rise 6.907 [3.787, 12.597]; function arm / methods arm: 0.582 [0.329, 1.029]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 1588.000 positions; forced 0.089, chosen 0.020, unbound 0.891; forced over the thirds 0.017, 0.086, 0.128
- spring arm: 1601.000 positions; forced 0.236, chosen 0.044, unbound 0.720; forced over the thirds 0.305, 0.159, 0.264

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.089, package 0.00063, protected 0.003, public 0.008, unbound 0.899
- spring arm: private 0.236, package 0.009, protected 0.006, public 0.022, unbound 0.726

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 142.000 positions forced (0.089 of the growth, 69 placements); own private members 0.993; injected only 0.007 (another class already holds the dependencies 0.007, none yet 0.000)
- spring arm: 378.000 positions forced (0.236 of the growth, 221 placements); own private members 0.690; injected only 0.310 (another class already holds the dependencies 0.307, none yet 0.003)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 1048 calls added over 590 units; in units with a forced placement 61 (0.058), in the others 615; between existing classes changed together 53 (0.051), of it in forced units 22 (0.021)
- spring arm: 599 calls added over 590 units; in units with a forced placement 225 (0.376), in the others 213; between existing classes changed together 37 (0.062), of it in forced units 34 (0.057)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 1.609 [0.910, 2.845] (34 pairs, 117 rows)
- officefloor arm: 404 pairs of classes changed together, 25 more than once; of those, coupling rose in 2 and fell in 0
  - candidate for redistribution: `AssignCustomerCode` and `OwnerLocality` (officefloor/blind-202609010045/chain1), changed together 2 times, calls between them 0 → 1
  - candidate for redistribution: `FlagPossibleDuplicate` and `IdentityKey` (officefloor/blind-202609010045/chain3), changed together 2 times, calls between them 0 → 1
- spring arm: 259 pairs of classes changed together, 36 more than once; of those, coupling rose in 12 and fell in 1
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain2), changed together 9 times, calls between them 3 → 4
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain7), changed together 8 times, calls between them 4 → 5
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain8), changed together 7 times, calls between them 3 → 4
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain9), changed together 7 times, calls between them 3 → 4
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain5), changed together 6 times, calls between them 3 → 4
  - candidate for redistribution: `Owner` and `OwnerMapper` (spring/blind-202609010045/chain6), changed together 5 times, calls between them 0 → 3
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609010045/chain6), changed together 4 times, calls between them 0 → 1
  - candidate for redistribution: `Households` and `Owner` (spring/blind-202609010045/chain2), changed together 3 times, calls between them 1 → 3
  - candidate for redistribution: `Households` and `OwnerRestControllerV1` (spring/blind-202609010045/chain0), changed together 3 times, calls between them 1 → 2
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain6), changed together 2 times, calls between them 3 → 4

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 36: contained 10 (0.278), problem or reuse 11 (0.306), other 15 (0.417)
  - calls of forced changes: problem 1, reuse 64, other 22
  - calls of unforced changes: problem 0, reuse 402, other 275
- spring arm, forced class rows 175: contained 37 (0.211), problem or reuse 36 (0.206), other 102 (0.583)
  - calls of forced changes: problem 8, reuse 111, other 121
  - calls of unforced changes: problem 0, reuse 185, other 171

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 43 classes with two or more forced changes; flagged 5, of which 2 with groups changed with different classes
  - `Owner` (spring/blind-202609010045/chain2, at 32): groups telephone | city, customerCode; changed with different classes: yes
  - `Owner` (spring/blind-202609010045/chain7, at 12): groups telephone | address; changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202609010045/chain7, at 46): groups clinicService | sameHousehold(); changed with different classes: no
  - `Households` (spring/blind-202609010045/chain2, at 36): groups sameHousehold() | normalize(); changed with different classes: no
  - `HouseholdDuplicates` (spring/blind-202609010045/chain5, at 60): groups householdId() | blank(), norm(); changed with different classes: no
- spring arm, concentrate: 255 pairs changed together, 16 at least three times; flagged 3
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609010045/chain8): changed together 7 times, the same data 0.833
  - `Households` and `OwnerRestControllerV1` (spring/blind-202609010045/chain0): changed together 3 times, the same data 1.000
  - `Households` and `Owner` (spring/blind-202609010045/chain2): changed together 3 times, the same data 0.500
- officefloor arm, split: 20 classes with two or more forced changes; flagged 1, of which 0 with groups changed with different classes
  - `IdentityKey` (officefloor/blind-202609010045/chain3, at 60): groups household(), key() | lower(), sha256Hex(); changed with different classes: no
- officefloor arm, concentrate: 403 pairs changed together, 5 at least three times; flagged 0

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.780 [0.736, 0.824] (1764 classes); within a class as it grows 0.696 [0.477, 0.916] (235 classes, 543 changes)
  - surface a change added, forced against unforced at the same methods added: 0.281 [-0.055, 0.617]; forced 0.889 calls for 0.222 methods; unforced 0.639 calls for 0.536 methods
- spring arm: exponent across the classes of the last tree 0.776 [0.716, 0.835] (895 classes); within a class as it grows 0.727 [0.510, 0.944] (157 classes, 562 changes)
  - surface a change added, forced against unforced at the same methods added: 0.203 [0.032, 0.373]; forced 0.629 calls for 0.360 methods; unforced 0.488 calls for 0.894 methods
- Ripple, officefloor arm, forced, opened: 22 new calls; 4 reach a method changed later, 4 later changes, 0 of them changing the caller too (0.000; by chance 0.052; ratio 0.000)
- Ripple, officefloor arm, forced, existing: 65 new calls; 14 reach a method changed later, 14 later changes, 0 of them changing the caller too (0.000; by chance 0.058; ratio 0.000)
- Ripple, officefloor arm, unforced, opened: 275 new calls; 35 reach a method changed later, 49 later changes, 6 of them changing the caller too (0.122; by chance 0.125; ratio 0.977)
- Ripple, officefloor arm, unforced, existing: 402 new calls; 16 reach a method changed later, 18 later changes, 1 of them changing the caller too (0.056; by chance 0.091; ratio 0.610)
- Ripple, spring arm, forced, opened: 124 new calls; 39 reach a method changed later, 50 later changes, 21 of them changing the caller too (0.420; by chance 0.268; ratio 1.567)
- Ripple, spring arm, forced, existing: 116 new calls; 12 reach a method changed later, 13 later changes, 2 of them changing the caller too (0.154; by chance 0.144; ratio 1.069)
- Ripple, spring arm, unforced, opened: 171 new calls; 39 reach a method changed later, 56 later changes, 12 of them changing the caller too (0.214; by chance 0.237; ratio 0.903)
- Ripple, spring arm, unforced, existing: 185 new calls; 7 reach a method changed later, 7 later changes, 1 of them changing the caller too (0.143; by chance 0.048; ratio 2.991)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 51 at the end; blocks 3.706, volume a block 3.856, largest block 0.723, internal links a block 0.462; growth exponent 0.249 [0.156, 0.386] (44 containers that grew)
- officefloor, class, rest: 1713 at the end; blocks 2.072, volume a block 2.981, largest block 0.875, internal links a block 0.221; growth exponent 0.207 [0.154, 0.263] (174 containers that grew)
- officefloor, class, all: 1764 at the end; blocks 2.120, volume a block 3.007, largest block 0.871, internal links a block 0.228; growth exponent 0.216 [0.169, 0.268] (218 containers that grew)
- officefloor, flow, concentrations: 13 at the end; blocks 19.769, volume a block 4.931, largest block 0.194, internal links a block 1.253; growth exponent 0.681 [0.626, 0.746] (13 containers that grew)
- officefloor, flow, rest: 497 at the end; blocks 2.288, volume a block 2.291, largest block 0.709, internal links a block 0.864; growth exponent 0.062 [0.000, 0.113] (60 containers that grew)
- officefloor, flow, all: 510 at the end; blocks 2.733, volume a block 2.359, largest block 0.696, internal links a block 0.874; growth exponent 0.412 [0.263, 0.564] (73 containers that grew)
- spring, class, concentrations: 76 at the end; blocks 8.789, volume a block 3.101, largest block 0.483, internal links a block 0.658; growth exponent 0.435 [0.345, 0.567] (66 containers that grew)
- spring, class, rest: 819 at the end; blocks 4.131, volume a block 3.672, largest block 0.626, internal links a block 0.502; growth exponent 0.471 [0.355, 0.670] (71 containers that grew)
- spring, class, all: 895 at the end; blocks 4.526, volume a block 3.623, largest block 0.614, internal links a block 0.515; growth exponent 0.448 [0.370, 0.542] (137 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 543 units in 10 repositories; private share 0.403 of 1699.000 introduced; forced share 0.089; opened per class row 0.660 (544 rows); class methods mean 6.243, median 2.000; splits per unit 0.000; median tokens 32545.000
- officefloor, below 200k: 543 units in 10 repositories; private share 0.403 of 1699.000 introduced; forced share 0.089; opened per class row 0.660 (544 rows); class methods mean 6.243, median 2.000; splits per unit 0.000; median tokens 32545.000
- spring, all: 535 units in 10 repositories; private share 0.464 of 1850.000 introduced; forced share 0.236; opened per class row 0.726 (566 rows); class methods mean 11.514, median 10.000; splits per unit 0.000; median tokens 30026.000
- spring, below 200k: 535 units in 10 repositories; private share 0.464 of 1850.000 introduced; forced share 0.236; opened per class row 0.726 (566 rows); class methods mean 11.514, median 10.000; splits per unit 0.000; median tokens 30026.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 419, spring 442
  - H1, placements with no other place, at the class: half-way 0.234 [0.139, 0.355], rise 23.711 [8.340, 96.682] (a checkpoint: officefloor 0.144, spring 0.297)
  - the same at the method (reported under every rule): half-way 1.287 [0.973, 1.704], rise 4.302 [2.018, 9.174] (a checkpoint: officefloor 0.320, spring 0.223)
  - H4, later intrusion at the class: 0.551 [0.395, 0.764]
  - H4, later intrusion at the method: 0.886 [0.566, 1.279]
  - H2, uses of a core value at the class: 0.280 [2.04e-09, 1.229] (core records: function 39, methods 187)
  - H2, uses of a core value at the method: 0.917 [0.575, 1.448] (core records: function 409, methods 358)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 289, spring 442
  - H1, placements with no other place, at the class: half-way 0.234 [0.147, 0.371], rise 23.711 [6.115, 91.946] (a checkpoint: officefloor 0.144, spring 0.297)
  - the same at the method (reported under every rule): half-way 0.797 [0.554, 1.147], rise 2.341 [0.954, 5.745] (a checkpoint: officefloor 0.191, spring 0.223)
  - H4, later intrusion at the class: 0.623 [0.412, 0.943]
  - H4, later intrusion at the method: 1.035 [0.686, 1.562]
  - H2, uses of a core value at the class: 0.280 [0.053, 1.472] (core records: function 39, methods 187)
  - H2, uses of a core value at the method: 1.083 [0.698, 1.681] (core records: function 274, methods 358)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 289, spring 429
  - H1, placements with no other place, at the class: half-way 0.279 [0.184, 0.412], rise 10.739 [4.412, 27.724] (a checkpoint: officefloor 0.144, spring 0.295)
  - the same at the method (reported under every rule): half-way 0.922 [0.631, 1.348], rise 1.938 [0.783, 4.800] (a checkpoint: officefloor 0.191, spring 0.193)
  - H4, later intrusion at the class: 0.622 [0.438, 0.882]
  - H4, later intrusion at the method: 0.855 [0.511, 1.385]
  - H2, uses of a core value at the class: 0.469 [4.25e-09, 2.036] (core records: function 38, methods 112)
  - H2, uses of a core value at the method: 1.017 [0.683, 1.697] (core records: function 274, methods 352)

## Reported readings: choice, formation, review

- Choice, officefloor: 13 of 59 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.416, median distinct hosts 11
- Choice, spring: 8 of 59 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.900, median distinct hosts 16
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far -0.038 [-0.274, 0.198] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far 0.109 [0.005, 0.213] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.067 [-0.155, 0.290] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.112 [-0.052, 0.275] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 664): later intrusion per value that stood by, size held fixed, 0.944 [0.897, 0.993] (predicted above 1); per log of size, with what stood by held fixed, 1.525 [1.337, 1.739]; size alone 1.459 [1.303, 1.635]; within arms, bystanders 0.944 [0.897, 0.993] and size 1.520 [1.329, 1.738]; Spearman's rho of size with what stood by: pooled 0.737, officefloor 0.135, spring 0.776
- Size or data, at the method (both arms pooled, no arm term, n = 731): later intrusion per value that stood by, size held fixed, 1.164 [1.035, 1.310] (predicted above 1); per log of size, with what stood by held fixed, 1.770 [1.422, 2.202]; size alone 2.214 [1.940, 2.526]; within arms, bystanders 1.188 [1.052, 1.342] and size 1.715 [1.375, 2.139]; Spearman's rho of size with what stood by: pooled 0.745, officefloor 0.533, spring 0.842
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share 0.152 [-0.6233766233766234, 0.8238993710691824] over 10 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.818 [0.3246753246753247, 0.987012987012987] over 10 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 3981 placed, 10 lost track of (0.3%)
- Own lines followed, spring: 3701 placed, 58 lost track of (1.6%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 330 | 0.967 | 0.033 | 0.000 | 0.646 (n 319) | 0.631 | 0.668 (n 330) | 0.457 | -0.00044 | -0.021 |
| officefloor | unbound | 1188 | 0.127 | 0.265 | 0.608 | 0.521 (n 151) | 0.469 | 0.738 (n 465) | 0.723 | 0.451 | 0.693 |
| spring | bound | 488 | 0.865 | 0.121 | 0.014 | 0.682 (n 429) | 0.609 | 0.726 (n 478) | 0.575 | 0.291 | 0.566 |
| spring | unbound | 1092 | 0.017 | 0.361 | 0.622 | 0.656 (n 19) | 0.494 | 0.778 (n 410) | 0.740 | 0.504 | 0.605 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.966 [0.685, 1.362] (shares {'officefloor': 0.392255892255892, 'spring': 0.378205128205128}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (676 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s4_cognitive | method | Campbell 2018, cognitive complexity | 664 | 0.669 [0.574, 0.761] | 0.000999 | below |
| c_gini | class | concentration of the class's positions (Gini) | 676 | 0.904 [0.782, 1.045] | 0.000117 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 662 | 0.669 [0.585, 0.752] | 0.000999 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 664 | 0.527 [0.469, 0.592] | 9.2e-35 | below |
| m_nesting | method | deepest nested block (CK) | 662 | 0.631 [0.571, 0.699] | 4.46e-29 | below |
| m_fanout | method | fan-out (CK) | 662 | 2.514 [2.190, 2.886] | 1 | above |
| m_halstead | method | Halstead 1977, volume | 664 | 2.514 [1.968, 3.211] | 1.000 | above |
| m_mi (reversed) | method | Maintainability Index | 662 | 2.122 [1.391, 3.237] | 0.980 | above |
| m_duplicated | method | clone lines (jscpd) | 664 | 1.493 [1.155, 1.929] | 0.873 | reaches above |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 674 | 0.598 [0.457, 0.783] | 3.27e-06 | below |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 674 | 0.948 [0.780, 1.153] | 0.010 | below |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 674 | 1.568 [1.248, 1.970] | 0.949 | reaches above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 674 | 1.945 [1.468, 2.578] | 0.995 | above |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | 674 | 0.777 [0.647, 0.934] | 1.01e-05 | below |
| c_fanout | class | fan-out (CK) | 674 | 1.568 [1.248, 1.970] | 0.949 | reaches above |
| c_imports | class | import count (PMD) | 676 | 1.710 [1.371, 2.132] | 0.990 | above |
| c_halstead | class | Halstead 1977, volume | 676 | 1.558 [0.943, 2.573] | 0.765 | reaches above |
| c_mi (reversed) | class | Maintainability Index | 674 | 0.897 [0.468, 1.718] | 0.201 | reaches above |
| c_duplicated | class | clone lines (jscpd) | 676 | 1.232 [0.870, 1.745] | 0.473 | reaches above |

**Read the class rows with care.** Later arrivals fall in 51 distinct classes here, and the busiest holds 0.610 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): s1_long ({'officefloor': 3, 'spring': 50}), m_demeter ({'officefloor': 0, 'spring': 0}), c_tcc ({'officefloor': 5, 'spring': 249}), c_god_class ({'officefloor': 0, 'spring': 2}), c_data_class ({'officefloor': 4, 'spring': 17}), c_demeter ({'officefloor': 0, 'spring': 0}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 6.668 (5.270, 7.885, 6.853) | 6.168 (4.595, 7.165, 6.745) | 1.095 [0.973, 1.232] | 0.752 [0.610, 0.926] |
| Organisation in bodies (positions) | 0.417 (0.475, 0.330, 0.447) | 0.487 (0.495, 0.435, 0.530) | 0.855 [0.730, 1.002] | 0.695 [0.386, 1.253] |
| Declarations (lines outside bodies) | 5.750 (5.480, 5.860, 5.914) | 6.693 (5.585, 6.920, 7.575) | 0.873 [0.765, 0.995] | 0.710 [0.572, 0.880] |
| Wiring (lines) | 1.563 (2.170, 1.600, 0.909) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 7.730 (8.125, 7.790, 7.269) | 7.180 (6.080, 7.355, 8.105) | 1.058 [0.934, 1.197] | 0.549 [0.440, 0.684] |
| Imports (lines) | 3.993 (4.600, 4.265, 3.102) | 3.413 (2.975, 3.580, 3.685) | 1.161 [0.928, 1.451] | 0.352 [0.251, 0.494] |
| Where logic landed: methods that existed | 1.600 (0.805, 1.670, 2.335) | 1.217 (0.895, 1.135, 1.620) | 1.241 [1.108, 1.390] | 1.971 [1.245, 3.122] |
| Where logic landed: new called methods | 3.194 (1.750, 4.345, 3.492) | 4.952 (3.700, 6.030, 5.125) | 0.553 [0.455, 0.671] | 1.465 [0.965, 2.225] |
| Where logic landed: new wired functions | 1.874 (2.715, 1.870, 1.025) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.787 (0.315, 0.700, 1.355) | 0.747 (0.535, 0.625, 1.080) | 1.054 [0.922, 1.206] | 2.521 [1.480, 4.293] |
| New wired functions | 0.466 (0.685, 0.470, 0.239) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 1.211 (0.975, 1.385, 1.274) | 1.845 (1.650, 2.060, 1.825) | 0.666 [0.579, 0.766] | 1.298 [0.930, 1.812] |
| Handed along: parameters of new called methods | 1.178 (0.965, 1.330, 1.239) | 2.277 (2.155, 2.590, 2.085) | 0.563 [0.435, 0.730] | 1.330 [0.896, 1.973] |
| Declared: injected parameters of new wired functions | 0.910 (1.280, 0.800, 0.645) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.278 (2.440, 2.295, 2.096) | 2.545 (2.420, 2.835, 2.380) | 0.944 [0.748, 1.193] | 0.641 [0.468, 0.877] |
| Handed along: values callers pass new methods | 0.017 (0.005, 0.035, 0.010) | 0.057 (0.040, 0.080, 0.050) | 0.283 [0.146, 0.550] | 2.084 [0.121, 35.987] |
| Introduced: parameters and locals | 4.605 (4.390, 5.005, 4.416) | 4.130 (3.350, 4.550, 4.490) | 1.131 [0.998, 1.283] | 0.639 [0.516, 0.792] |
| Introduced: fields left in existing classes | 0.260 (0.220, 0.230, 0.330) | 0.303 (0.230, 0.275, 0.405) | 0.852 [0.712, 1.020] | 0.831 [0.398, 1.732] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 0.032
- officefloor: organisation's share of logic and organisation together 0.537 (597 checkpoints)
- spring: organisation's share of logic and organisation together 0.538 (600 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 120 (10) | 0.990, 0.985 (of 38039 and 33357) | 0.989, 0.983 (of 33882 and 29200) | 1.000, 1.000 (of 127 and 127) | 1.000 of 86, 1.000 of 11, 1.000 of 39 |
| spring | 120 (10) | 0.988, 0.979 (of 44658 and 40813) | 0.986, 0.976 (of 38201 and 34358) | 1.000, 1.000 (of 124 and 124) | 1.000 of 143, 1.000 of 34, 1.000 of 53 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.990, calls leaving the class 0.989; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 3680; its calls to a method with no body in the tree (an interface's) 4488; checkpoints read with the project's libraries on the classpath 120 of 120
- spring: methods matched between the two 0.994, hosts 0.986; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.988, calls leaving the class 0.986; the instrument's calls the compiler left unresolved (unverified) 24; the compiler's calls to an application method's name it could not resolve 2994; its calls to a method with no body in the tree (an interface's) 4689; checkpoints read with the project's libraries on the classpath 120 of 120

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method yes, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint no, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | blind-202609010045 | 0 | `f0902d4bfd1b` |
| officefloor | blind-202609010045 | 1 | `da7fca9f1b27` |
| officefloor | blind-202609010045 | 2 | `347f0cdcb1d0` |
| officefloor | blind-202609010045 | 3 | `2b7108332ed9` |
| officefloor | blind-202609010045 | 4 | `f68337ec9b88` |
| officefloor | blind-202609010045 | 5 | `09101908af38` |
| officefloor | blind-202609010045 | 6 | `a28416e7dab4` |
| officefloor | blind-202609010045 | 7 | `508900cd7aa3` |
| officefloor | blind-202609010045 | 8 | `def446327dc2` |
| officefloor | blind-202609010045 | 9 | `0e05c29624c4` |
| spring | blind-202609010045 | 0 | `3566ea6d4f97` |
| spring | blind-202609010045 | 1 | `a5259cff88ab` |
| spring | blind-202609010045 | 2 | `76612f3ba0d5` |
| spring | blind-202609010045 | 3 | `2f647aa6e710` |
| spring | blind-202609010045 | 4 | `b269dcf79de3` |
| spring | blind-202609010045 | 5 | `ab451750e436` |
| spring | blind-202609010045 | 6 | `68ae68cc0568` |
| spring | blind-202609010045 | 7 | `d43bf177345c` |
| spring | blind-202609010045 | 8 | `563537e28cb1` |
| spring | blind-202609010045 | 9 | `919ddd9c5a08` |
