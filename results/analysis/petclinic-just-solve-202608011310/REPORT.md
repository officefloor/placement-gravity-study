# petclinic-just-solve-202608011310

Role: **secondary**. Chains: officefloor 10, spring 10.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | supported | 0.004 |
| H3 | secondary | supported | 0.000999 |
| H4 | confirmatory | not supported | 1.000 |
| H5 | confirmatory | reversed | 1.000 |
| H6 | secondary | unresolved | 0.212 |
| H7 | secondary | unresolved | 0.377 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 0.522)
- **Forced per checkpoint, function arm / methods arm: 0.062 [0.009, 0.137]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 0.902 [0.116, 21.109]** (one-sided p 0.492; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.020, spring 0.325; the methods arm's own rise over the stream 2.624 [0.348, 19.789]
- Reported, choice narrows at the class: 1.205 [0.427, 2.835] (n = 184; one-sided p 0.642; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 1.205 [0.755, 1.923]
- Reported, methods arm at the class: 184 rows, 0.353 forced, 3.647 alternatives a row; over the thirds, forced 0.365, 0.231, 0.448; alternatives 3.311, 4.462, 3.345
- Reported, function arm at the class: 4 rows, 1 forced, 0 alternatives a row; over the thirds, forced 1, 1, 1; alternatives 0, 0, 0
- Reported, the function arm's ratio at the class: not estimated (every placement forced); function arm / methods arm: 4.05e-08 [0, –]
- Reported, choice narrows at the method: 1.855 [1.529, 2.369] (n = 192; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 1.855 [1.620, 2.123]
- Reported, methods arm at the method: 192 rows, 0.057 forced, 8.141 alternatives a row; over the thirds, forced 0.063, 0.094, 0.015; alternatives 6.302, 7.984, 10.077
- Reported, function arm at the method: 52 rows, 0.231 forced, 6.962 alternatives a row; over the thirds, forced 0.043, 0.062, 0.769; alternatives 7.696, 8.938, 3.231
- Reported, the function arm's ratio at the method: 0.899 [0.363, 2.224]; function arm / methods arm: 1.138 [0.816, 1.589]
- Reported, at the method by type alone over the whole tree (as first built): 1.216 [1.059, 1.395]; methods on a host's control flow, per arm: officefloor 27.904, spring 32.005; by type over the whole tree: officefloor 18.423, spring 21.365; calls to a name the application declares that were followed by their receiver's type: 0.886 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.353; method values of no declared type left out of the match: 3

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (339 of 991 problem and host rows, both arms; 289 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 53.493 [42.532, 71.425]** (cluster bootstrap; Wald: 53.493 [42.276, 67.686])
- **At the method (its values): 134.710 [59.170, 33706005677.014]** (cluster bootstrap; Wald: 134.710 [71.099, 255.233])
- The arm contrast at the class is not part of the test here: too few core records in an arm to compare (core records: methods arm 172 (929 uses), function arm 3 (0 uses); at least 10 in each needed)
- **A core value come back to, function arm / methods arm, at the method: 0.228 [0.074, 0.615]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 182 (789 uses), function arm 49 (46 uses))
- Reported, the function arm: class not estimated (standard error not computed: core); method 3.238 [1.785, 5.873]
- Reported, officefloor, how bound uses are spread: at the class 1 uses of 1 fields, 1.000 to a chain's three most used, 1.000 to fields no checkpoint introduced; of 81 fields introduced, 0 used by later bound code (0.000); at the method 104 uses of 67 values, 0.529 to the three most used, 0.279 to values no checkpoint introduced; of 989 introduced, 50 used later (0.051)
- Reported, spring, how bound uses are spread: at the class 167 uses of 24 fields, 0.970 to a chain's three most used, 1.000 to fields no checkpoint introduced; of 112 fields introduced, 0 used by later bound code (0.000); at the method 206 uses of 64 values, 0.820 to the three most used, 0.811 to values no checkpoint introduced; of 616 introduced, 23 used later (0.037)
- Reported, officefloor, the sinew shape at the class: 1 places, 1 uses; effective number of values 1.000 (over the thirds –, 1.000, –); the most used value's share 1.000; changes repeating a combination already used there 0.000 of 1
  - most used values: `Owner` telephone 1
  - most used combinations: `Owner` {telephone} 1
- Reported, officefloor, the sinew shape at the method: 37 places, 104 uses; effective number of values 1.799 (over the thirds 2.000, 1.375, 2.500); the most used value's share 0.634; changes repeating a combination already used there 0.250 of 52
  - most used values: `RespondWithOwnerCreated service` owner 5; `RespondWithOwnerCreated service` dto 5; `RespondWithOwnerCreated service` allOwners 4; `RespondWithOwner service` owner 4; `RespondWithOwner service` dto 4
  - most used combinations: `RespondWithOwnerCreated service` {allOwners, dto, owner} 4; `RespondWithOwner service` {allOwners, dto, owner} 4; `CheckDuplicateOwner service` {existing, owner} 3; `EnsureOwnerUnique service` {existing, owner} 3; `EnsureOwnerUnique service` {existing, owner} 2
- Reported, spring, the sinew shape at the class: 20 places, 167 uses; effective number of values 1.183 (over the thirds 1.267, 1.000, 1.000); the most used value's share 0.942; changes repeating a combination already used there 0.871 of 163
  - most used values: `OwnerRestControllerV1` clinicService 16; `OwnerRestControllerV1` clinicService 15; `OwnerRestControllerV1` clinicService 15; `OwnerRestControllerV1` clinicService 15; `OwnerRestControllerV1` clinicService 14
  - most used combinations: `OwnerRestControllerV1` {clinicService} 16; `OwnerRestControllerV1` {clinicService} 15; `OwnerRestControllerV1` {clinicService} 15; `OwnerRestControllerV1` {clinicService} 15; `OwnerRestControllerV1` {clinicService} 14
- Reported, spring, the sinew shape at the method: 53 places, 206 uses; effective number of values 1.192 (over the thirds 1.100, 1.287, 1.000); the most used value's share 0.904; changes repeating a combination already used there 0.719 of 192
  - most used values: `OwnerRestControllerV1 addOwner` owner 15; `OwnerRestControllerV1 addOwner` owner 14; `OwnerRestControllerV1 addOwner` owner 14; `OwnerRestControllerV1 addOwner` owner 13; `OwnerRestControllerV1 addOwner` owner 13
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 15; `OwnerRestControllerV1 addOwner` {owner} 14; `OwnerRestControllerV1 addOwner` {owner} 14; `OwnerRestControllerV1 addOwner` {owner} 13; `OwnerRestControllerV1 addOwner` {owner} 13
- Reported, at the class on its fields only (as until 19 November 2026): 28.213 [20.542, 38.749]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 53.493 [42.276, 67.686]
- Reported, officefloor, the core's width at the class: 1 values a row (median 1, 3 rows); over the thirds of the stream 1, 1, –
- Reported, spring, the core's width at the class: 1.157 values a row (median 1, 172 rows); over the thirds of the stream 1.081, 1.096, 1.348
- Reported, officefloor, the core's width at the method: 1.408 values a row (median 1, 49 rows); over the thirds of the stream 1.391, 1.062, 2
- Reported, spring, the core's width at the method: 1.077 values a row (median 1, 182 rows); over the thirds of the stream 1.111, 1.109, 1
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.370 [1.190, 1.578]; method 5.521 [0.047, 646.522]
- Reported, officefloor: 53 bound rows; at the class 0.132 fields stood by, 0 of 42 later intrusions bound to one of them (0.000); at the method 1.642 values stood by, 0 of 30 (0.000)
- Reported, officefloor, introduced there by the change: at the class 0.038 fields, 0 of 42 later intrusions bound to one of them (0.000), to one that stood by or was introduced 0 (0.000); at the method 0.642 values, 1 of 30 (0.033), to either 1 (0.033)
- Reported, spring: 310 bound rows; at the class 4.455 fields stood by, 679 of 1893 later intrusions bound to one of them (0.359); at the method 0.910 values stood by, 10 of 838 (0.012)
- Reported, spring, introduced there by the change: at the class 0.171 fields, 0 of 1893 later intrusions bound to one of them (0.000), to one that stood by or was introduced 679 (0.359); at the method 1.465 values, 30 of 838 (0.036), to either 40 (0.048)
- Reported, on log(1 + bystanders): class 2.275 [1.546, 3.005]; method 9.363 [-12.208, 30.934]
- Reported, per value that stood by, the function arm: class not estimated (standard error not computed: bystanders_class); method not estimated (standard error not computed: bystanders_method)
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.317 [1.150, 1.508]; method 1.170 [0.756, 1.812]; in the function arm, class not estimated (standard error not computed: left_class); method not estimated (standard error not computed: left_method)
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 0.968 [0.862, 1.086]; method 0.570 [0.447, 0.726]
- For information, the same on the problem's own lines: 0.486 [0.279, 0.847]
- Reported, per binding, any later change, bound or not: class 1.002 [0.897, 1.120]; method 0.537 [0.421, 0.686]
- Reported, per binding, existing hosts only: class 0.935 [0.828, 1.057]; method 0.593 [0.464, 0.759]
- Reported, per binding, without injected dependencies: class 0.661 [0.584, 0.749]; method 0.550 [0.402, 0.754]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 312 over 10 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.027 [0.018, 0.035]**
- **Within a class, the class's bystanders: 0.021 [0.009, 0.030]** (15 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.019 [0.009, 0.034]** (32 methods)
- Reported, within a place in the function arm: class -6.91e-08 [-12.422, 2.547]; method 0.080 [0.029, 0.111]
- Reported, method bystanders 0.029 [0.012, 0.045]; class bystanders 0.019 [0.010, 0.028]
- Reported, without injected dependencies 0.065 [0.045, 0.085]; without constants 0.012 [0.004, 0.020]
- Reported, the function arm's slope: 0.047 [0.025, 0.069]
- Reported, officefloor: 93 of 357 runs need a pre-existing value (0.739 free); per such run, needed 1.667, bystanders 1.484 (method 1.409, class 0.075; without constants 1.484); over the thirds of the stream 0.848, 1.900, 2.471; fields left behind per addition 0.448; method values introduced per addition 5.431
- Reported, spring: 312 of 413 runs need a pre-existing value (0.245 free); per such run, needed 1.224, bystanders 5.500 (method 0.994, class 4.506; without constants 4.888); over the thirds of the stream 4.242, 4.957, 6.958; fields left behind per addition 0.593; method values introduced per addition 3.407
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) -0.145 [-0.199, -0.092]; on the checkpoint index 0.009 [-0.005, 0.023]
- Reported, bindings in the function arm: on host size -0.364 [-0.545, -0.182]
- Reported, bindings at class level (methods arm): on class size 0.029 [-0.058, 0.115]
- Reported, bindings without injected dependencies: on host size -0.095 [-0.147, -0.044]; class level on class size -0.074 [-0.125, -0.023]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 10.5, the middle of the stream): -0.950 [-1.094, -0.865]**
- **Their slope on the checkpoint index (interaction): 0.016 [-0.005, 0.032]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.102 [0.051, 0.186]; at the method 0.258 [0.080, 0.583]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.644 [0.596, 0.718]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 5.510 (Java 2.390, wiring 3.120); spring 8.555 (Java 8.555, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.061 [0.975, 1.170]; per checkpoint: officefloor 1.650 (Java 1.075, wiring 0.575); spring 1.555 (Java 1.555, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class – [–, –]; at the method 0.228 [0.074, 0.615]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 0.000 (0 uses of 3 values in 3 rows), periphery 0.137; at the method core 6.037 (46 uses of 69 values in 49 rows), periphery 2.213
- Reported, spring, uses per 100 values and later checkpoints: at the class core 44.450 (929 uses of 199 values in 172 rows), periphery 1.597; at the method core 38.695 (789 uses of 196 values in 182 rows), periphery 0.739
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.115, wiring files changed again 0.525
- Reported, spring: per checkpoint, classes its bound code goes back into 0.850, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.135 [0.088, 0.209]; with wiring files 0.753 [0.599, 0.947]
- Reported, bystanders without injected dependencies: arm 0.100 [-0.093, 0.292], slope -0.026 [-0.049, -0.003]
- Reported, the needed values, function arm against methods arm: 0.080 [-0.007, 0.168] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 5.9 positions -0.421 [-0.544, -0.299]; slope on host size -0.035 [-0.159, 0.089]
- Reported, the arm difference in bindings at a host of 10 positions -0.439 [-0.602, -0.277]; 25 positions -0.471 [-0.729, -0.213]; 50 positions -0.495 [-0.833, -0.157]
- Amount added since the base, function arm / methods arm at the final checkpoint: 1.238 [1.119, 1.374], in band: no
- Reported, the ratio of the totals: 0.833
- Wiring growth: slope 0.037, interval [0.026766917293233085, 0.04368421052631579], against: yes
- Wiring concentration: largest file 0.115, against: no
- Reported, bindings without parameters: arm -0.071 [-0.238, 0.096], slope 0.294 [0.162, 0.425]
- Reported, bindings without injected dependencies: arm -0.290 [-0.400, -0.180], slope -0.091 [-0.215, 0.032]
- Reported, trajectory of the bindings (arm × checkpoint): 0.007 [-0.011, 0.024]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **reversed** (p 0.999)
- **Weighted links added, function arm / methods arm, for the same logic: 1.144 [1.059, 1.244]** (one-sided p 0.999; cluster bootstrap); Wald: 1.144 [1.016, 1.289]
- **The gap over the stream (arm × checkpoint index): 0.949 [0.733, 1.278]** (one-sided p 0.360; cluster bootstrap); Wald: 0.949 [0.637, 1.413]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.091 [1.010, 1.179], over the stream 0.904 [0.724, 1.129]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.228 [1.117, 1.351], over the stream 1.065 [0.776, 1.462]
- Weight added a checkpoint: officefloor 10.784, spring 8.558; links added: officefloor 5.747, spring 4.189; logic added: officefloor 5.984, spring 4.726
- Reported, call links weighed: function arm / methods arm 0.963 [0.873, 1.063], over the stream 0.802 [0.634, 1.016]; a checkpoint officefloor 8.653, spring 7.553
- Reported, state links weighed: function arm / methods arm 0.916 [0.725, 1.157], over the stream 1.110 [0.426, 2.893]; a checkpoint officefloor 0.779, spring 0.858
- Reported, constant links weighed: function arm / methods arm 0.533 [0.173, 1.642], over the stream 11.886 [0.066, 2140.691]; a checkpoint officefloor 0.174, spring 0.147
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 1.179, spring 0
- Reported, lost links weighed: function arm / methods arm 4.454 [2.905, 6.829], over the stream 12.415 [3.912, 39.395]; a checkpoint officefloor 1.811, spring 0.800
- Reported, without the logic in the model: arm 1.259 [1.069, 1.482], over the stream 1.162 [0.678, 1.991]; the methods arm's own rise over the stream 1.042 [0.782, 1.389]; links per e-fold logic 2.004 [1.843, 2.179]
- Reported, officefloor: 190 checkpoints; links added a checkpoint 5.747 (call 3.616, state 0.779, constant 0.174, flow 1.179; lost 1.084); over the thirds 3.557, 6.600, 7.620; links per position of logic 0.960; the tree's links per method at the end 1.875
  - weighed: 10.784 a checkpoint (call 8.653, state 0.779, constant 0.174, flow 1.179; lost 1.811); per position of logic 1.802; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 224
  - its call links by caller: from wired functions 3.226, from other methods 0.389 (over the thirds 0.757, 0.114, 0.260); within the caller's class 0.279, across classes 3.337
- Reported, spring: 190 checkpoints; links added a checkpoint 4.189 (call 3.184, state 0.858, constant 0.147, flow 0.000; lost 0.342); over the thirds 3.086, 4.471, 5.340; links per position of logic 0.886; the tree's links per method at the end 1.849
  - weighed: 8.558 a checkpoint (call 7.553, state 0.858, constant 0.147, flow 0.000; lost 0.800); per position of logic 1.811; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 3.184 (over the thirds 2.757, 3.343, 3.560); within the caller's class 0.958, across classes 2.226

## H6, shape does not draw code in

- **unresolved** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 236), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 234); reported, two-sided (0.800 to 1.250): unresolved
  - s4_cognitive (method): 0.912 [0.729, 1.508], one-sided p 0.149 (two-sided TOST p 0.100)
  - m_cyclomatic (method): 0.937 [0.731, 1.588], one-sided p 0.212 (two-sided TOST p 0.074)
  - Left out by the variation rule: s1_long ({'officefloor': 0, 'spring': 41})
  - The class measures are not tested here: later arrivals in 10 distinct classes (at least 10 needed), the busiest holding 0.758 of them (at most 0.500). They are reported below, each alone.
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **unresolved** over m_cyclomatic, m_fanout, s4_cognitive. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s4_cognitive 1.123 [0.952, 1.324]; s5_class_gini 0.450 [0.344, 0.587]
- Reported, that block on class-level intrusion: s4_cognitive 1.046 [0.958, 1.142]; s5_class_gini 0.679 [0.593, 0.779]
- Reported, that block without the problem terms, the bindings and the bystanders: s4_cognitive 1.858 [1.454, 2.375]; s5_class_gini 0.547 [0.378, 0.791]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 1.418 [1.160, 1.733]; c_cbo 3.889 [1.819, 8.317]; c_fanout 3.889 [1.819, 8.317]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: none varies enough to be read
- Reported, junction × arm (s3_junction): 0.799 [0.243, 2.627]
- Reported, junction × arm (s3_junction_injection_aware): 0.318 [0.123, 0.823]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **unresolved** (unresolved)
- **Forced: 1.129 [0.663, 1.925]** (n = 189, nbinom2; one-sided p below the margin 0.377)
- Reported, forced by binding with no alternative (H1's): 1.071 [0.648, 1.770]; forced without the change's size: 2.015 [1.124, 3.612]
- Reported, the spread's rise over the stream (end against start): all units 1.534 [0.739, 3.183] (n = 189, nbinom2); forced units 1.875 [0.864, 4.072] (n = 145, nbinom2); unforced units 0.008 [0.0001, 0.628] (n = 44, nbinom2)
- Reported, methods arm: 189 units, 1.524 existing classes a unit (1.587 with new ones), 0.487 in more than one; units with a forced placement 0.767, their classes 1.593 against 1.295; over the thirds, all 1.407, 1.567, 1.586; forced 1.500, 1.532, 1.731; unforced 1.077, 1.692, 1.167
- Reported, function arm: 126 units, 1.278 existing classes a unit (1.857 with new ones), 0.183 in more than one; units with a forced placement 0.024, their classes 2.333 against 1.252; over the thirds, all 1.211, 1.415, 1.213; forced 2, 2.500, –; unforced 1.189, 1.359, 1.213
- Reported, the function arm: forced 8.117 [1.411, 46.694]; rise 0.348 [0.085, 1.425]; function arm / methods arm: 1.098 [0.428, 2.816]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 418.000 positions; forced 0.024, chosen 0.010, unbound 0.967; forced over the thirds 0.046, 0.034, 0.000
- spring arm: 1148.000 positions; forced 0.474, chosen 0.000, unbound 0.526; forced over the thirds 0.551, 0.341, 0.547

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.024, public 0.010, unbound 0.967
- spring arm: private 0.474, unbound 0.526

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 10.000 positions forced (0.024 of the growth, 3 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 544.000 positions forced (0.474 of the growth, 184 placements); own private members 0.375; injected only 0.625 (another class already holds the dependencies 0.625, none yet 0.000)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 455 calls added over 190 units; in units with a forced placement 2 (0.004), in the others 253; between existing classes changed together 5 (0.011), of it in forced units 0 (0.000)
- spring arm: 219 calls added over 190 units; in units with a forced placement 201 (0.918), in the others 18; between existing classes changed together 39 (0.178), of it in forced units 32 (0.146)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 3.187 [2.062, 4.925] (17 pairs, 95 rows)
- officefloor arm: 38 pairs of classes changed together, 6 more than once; of those, coupling rose in 1 and fell in 0
  - candidate for redistribution: `OwnerMapper` and `RespondWithOwnerCreated` (officefloor/202608011310/chain9), changed together 5 times, calls between them 0 → 1
- spring arm: 30 pairs of classes changed together, 17 more than once; of those, coupling rose in 11 and fell in 0
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/202608011310/chain7), changed together 9 times, calls between them 1 → 9
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/202608011310/chain2), changed together 8 times, calls between them 1 → 8
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain3), changed together 8 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain4), changed together 8 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain8), changed together 8 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain5), changed together 7 times, calls between them 3 → 9
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain9), changed together 7 times, calls between them 4 → 7
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain1), changed together 7 times, calls between them 3 → 5
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain6), changed together 7 times, calls between them 2 → 5
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain0), changed together 6 times, calls between them 3 → 6

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 3: contained 2 (0.667), problem or reuse 0 (0.000), other 1 (0.333)
  - calls of forced changes: problem 0, reuse 0, other 1
  - calls of unforced changes: problem 0, reuse 112, other 128
- spring arm, forced class rows 155: contained 32 (0.206), problem or reuse 61 (0.394), other 62 (0.400)
  - calls of forced changes: problem 8, reuse 289, other 62
  - calls of unforced changes: problem 0, reuse 37, other 27

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 19 classes with two or more forced changes; flagged 0, of which 0 with groups changed with different classes
- spring arm, concentrate: 30 pairs changed together, 16 at least three times; flagged 10
  - `ClinicServiceImpl` and `Owner` (spring/202608011310/chain7): changed together 9 times, the same data 0.750
  - `ClinicServiceImpl` and `Owner` (spring/202608011310/chain2): changed together 8 times, the same data 0.857
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain3): changed together 8 times, the same data 0.857
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain4): changed together 8 times, the same data 0.714
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain8): changed together 8 times, the same data 0.714
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain1): changed together 7 times, the same data 0.833
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain5): changed together 7 times, the same data 0.833
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain6): changed together 7 times, the same data 0.833
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain9): changed together 7 times, the same data 0.833
  - `Owner` and `OwnerRestControllerV1` (spring/202608011310/chain0): changed together 6 times, the same data 1.000
- officefloor arm, split: 1 classes with two or more forced changes; flagged 0, of which 0 with groups changed with different classes
- officefloor arm, concentrate: 38 pairs changed together, 3 at least three times; flagged 0

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.788 [0.742, 0.833] (1394 classes); within a class as it grows 0.767 [0.604, 0.931] (50 classes, 154 changes)
  - surface a change added, forced against unforced at the same methods added: -0.397 [-1.184, 0.391]; forced 0 calls for 0.333 methods; unforced 0.722 calls for 1.079 methods
- spring arm: exponent across the classes of the last tree 0.768 [0.702, 0.835] (582 classes); within a class as it grows 0.536 [0.220, 0.852] (34 classes, 278 changes)
  - surface a change added, forced against unforced at the same methods added: 1.279 [0.991, 1.567]; forced 1.316 calls for 0.845 methods; unforced 0.439 calls for 1.496 methods
- Ripple, officefloor arm, forced, opened: 1 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, officefloor arm, unforced, opened: 128 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, officefloor arm, unforced, existing: 112 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, spring arm, forced, opened: 68 new calls; 1 reach a method changed later, 1 later changes, 0 of them changing the caller too (0.000; by chance 0.778; ratio 0.000)
- Ripple, spring arm, forced, existing: 291 new calls; 4 reach a method changed later, 4 later changes, 4 of them changing the caller too (1.000; by chance 0.539; ratio 1.856)
- Ripple, spring arm, unforced, opened: 27 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)
- Ripple, spring arm, unforced, existing: 37 new calls; 0 reach a method changed later, 0 later changes, 0 of them changing the caller too (–; by chance –; ratio –)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 3 at the end; blocks 15.000, volume a block 3.546, largest block 0.314, internal links a block 0.730; growth exponent 0.936 [0.639, 1.571] (3 containers that grew)
- officefloor, class, rest: 1391 at the end; blocks 2.093, volume a block 2.882, largest block 0.866, internal links a block 0.240; growth exponent 0.099 [0.039, 0.201] (38 containers that grew)
- officefloor, class, all: 1394 at the end; blocks 2.121, volume a block 2.884, largest block 0.865, internal links a block 0.241; growth exponent 0.171 [0.067, 0.326] (41 containers that grew)
- officefloor, flow, concentrations: 1 at the end; blocks 28.000, volume a block 4.429, largest block 0.185, internal links a block 1.036; growth exponent 0.644 [–, –] (1 containers that grew)
- officefloor, flow, rest: 448 at the end; blocks 2.770, volume a block 2.336, largest block 0.649, internal links a block 0.995; growth exponent 0.503 [0.412, 0.560] (11 containers that grew)
- officefloor, flow, all: 449 at the end; blocks 2.826, volume a block 2.341, largest block 0.648, internal links a block 0.995; growth exponent 0.519 [0.428, 0.571] (12 containers that grew)
- spring, class, concentrations: 20 at the end; blocks 24.500, volume a block 4.265, largest block 0.207, internal links a block 0.846; growth exponent 0.908 [0.645, 1.246] (18 containers that grew)
- spring, class, rest: 562 at the end; blocks 4.660, volume a block 3.832, largest block 0.551, internal links a block 0.645; growth exponent 1.514 [1.265, 1.664] (14 containers that grew)
- spring, class, all: 582 at the end; blocks 5.342, volume a block 3.847, largest block 0.539, internal links a block 0.652; growth exponent 1.176 [0.888, 1.427] (32 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 181 units in 10 repositories; private share 0.288 of 528.000 introduced; forced share 0.024; opened per class row 1.045 (154 rows); class methods mean 11.481, median 5.500; splits per unit 0.000; median tokens 28699.000
- officefloor, below 200k: 181 units in 10 repositories; private share 0.288 of 528.000 introduced; forced share 0.024; opened per class row 1.045 (154 rows); class methods mean 11.481, median 5.500; splits per unit 0.000; median tokens 28699.000
- spring, all: 189 units in 10 repositories; private share 0.550 of 447.000 introduced; forced share 0.474; opened per class row 0.673 (278 rows); class methods mean 19.842, median 18.000; splits per unit 0.000; median tokens 26927.000
- spring, below 200k: 189 units in 10 repositories; private share 0.550 of 447.000 introduced; forced share 0.474; opened per class row 0.673 (278 rows); class methods mean 19.842, median 18.000; splits per unit 0.000; median tokens 26927.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 70, spring 289
  - H1, placements with no other place, at the class: half-way 0.062 [0.008, 0.132], rise 0.902 [0.107, 21.583] (a checkpoint: officefloor 0.020, spring 0.325)
  - the same at the method (reported under every rule): half-way 1.635 [0.533, 5.012], rise 53.305 [1.308, 2172.101] (a checkpoint: officefloor 0.110, spring 0.055)
  - H4, later intrusion at the class: 0.105 [0.065, 0.167]
  - H4, later intrusion at the method: 0.245 [0.106, 0.444]
  - H2, uses of a core value at the class: not estimated (too few core records in an arm to compare; core records: function 3, methods 172)
  - H2, uses of a core value at the method: 0.156 [0.071, 0.326] (core records: function 69, methods 182)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 50, spring 289
  - H1, placements with no other place, at the class: half-way 0.062 [0.022, 0.175], rise 0.902 [0.036, 22.334] (a checkpoint: officefloor 0.020, spring 0.325)
  - the same at the method (reported under every rule): half-way 0.284 [0.038, 2.131], rise 188.346 [1.590, 22307.526] (a checkpoint: officefloor 0.060, spring 0.055)
  - H4, later intrusion at the class: 0.102 [0.061, 0.169]
  - H4, later intrusion at the method: 0.258 [0.162, 0.411]
  - H2, uses of a core value at the class: not estimated (too few core records in an arm to compare; core records: function 3, methods 172)
  - H2, uses of a core value at the method: 0.228 [0.119, 0.440] (core records: function 49, methods 182)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 50, spring 220
  - H1, placements with no other place, at the class: half-way 0.062 [0.009, 0.142], rise 0.902 [0.105, 23.496] (a checkpoint: officefloor 0.020, spring 0.325)
  - the same at the method (reported under every rule): half-way 1.090 [0.019, 63.584], rise 162.975 [0.668, 39778.158] (a checkpoint: officefloor 0.060, spring 0.015)
  - H4, later intrusion at the class: 0.111 [0.056, 0.197]
  - H4, later intrusion at the method: 0.259 [0.075, 0.603]
  - H2, uses of a core value at the class: not estimated (too few core records in an arm to compare; core records: function 3, methods 59)
  - H2, uses of a core value at the method: 0.218 [0.081, 0.555] (core records: function 49, methods 182)

## Reported readings: choice, formation, review

- Choice, officefloor: 8 of 19 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.458, median distinct hosts 10
- Choice, spring: 5 of 20 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.490, median distinct hosts 9.000
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far 0.877 [0.128, 1.626] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far 0.369 [0.224, 0.513] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class -0.389 [-0.606, -0.172] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class -0.293 [-0.776, 0.190] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 236): later intrusion per value that stood by, size held fixed, 1.067 [1.019, 1.117] (predicted above 1); per log of size, with what stood by held fixed, 2.092 [1.751, 2.499]; size alone 2.292 [1.947, 2.697]; within arms, bystanders 1.065 [1.017, 1.116] and size 1.607 [1.155, 2.236]; Spearman's rho of size with what stood by: pooled 0.587, officefloor 0.254, spring 0.196
- Size or data, at the method (both arms pooled, no arm term, n = 339): later intrusion per value that stood by, size held fixed, 1.427 [1.193, 1.708] (predicted above 1); per log of size, with what stood by held fixed, 2.244 [1.734, 2.903]; size alone 3.134 [2.509, 3.913]; within arms, bystanders 1.436 [1.209, 1.705] and size 2.055 [1.606, 2.630]; Spearman's rho of size with what stood by: pooled 0.735, officefloor 0.691, spring 0.782
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share 0.632 [-0.05660377358490566, 0.9397251585699998] over 10 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.232 [-0.8562823118368281, 0.9109357395385403] over 10 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 1237 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 1002 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 53 | 0.981 | 0.019 | 0.000 | 0.765 (n 52) | 0.582 | 0.756 (n 53) | 0.391 | -0.293 | 0.290 |
| officefloor | unbound | 432 | 0.067 | 0.407 | 0.525 | 0.736 (n 29) | 0.387 | 0.909 (n 205) | 0.824 | 0.715 | 0.268 |
| spring | bound | 310 | 0.635 | 0.365 | 0.000 | 0.806 (n 197) | 0.851 | 0.942 (n 310) | 0.936 | 0.250 | 0.052 |
| spring | unbound | 247 | 0.049 | 0.895 | 0.057 | 0.822 (n 12) | 0.726 | 0.911 (n 233) | 0.932 | 0.258 | -0.280 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.054 [0.031, 0.096] (shares {'officefloor': 0.474537037037037, 'spring': 0.94331983805668}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (234 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s4_cognitive | method | Campbell 2018, cognitive complexity | 236 | 0.912 [0.729, 1.508] | 0.149 | reaches above |
| c_gini | class | concentration of the class's positions (Gini) | 234 | 0.872 [0.691, 1.101] | 0.006 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 236 | 0.937 [0.731, 1.588] | 0.212 | reaches above |
| m_npath | method | Nejmeh 1988 (PMD) | 236 | 0.951 [0.811, 1.115] | 0.002 | below |
| m_nesting | method | deepest nested block (CK) | 236 | 1.142 [0.959, 1.360] | 0.198 | reaches above |
| m_fanout | method | fan-out (CK) | 236 | 1.418 [1.160, 1.733] | 0.848 | reaches above |
| m_halstead | method | Halstead 1977, volume | 236 | 0.744 [0.583, 0.948] | 0.000213 | below |
| m_mi (reversed) | method | Maintainability Index | 236 | 0.883 [0.630, 1.240] | 0.046 | below |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 234 | 1.466 [0.971, 2.214] | 0.738 | reaches above |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 234 | 3.889 [1.819, 8.317] | 0.993 | above |
| c_rfc | class | Chidamber and Kemerer 1994 (CK) | 234 | 3.322 [2.046, 5.393] | 1.000 | above |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | 234 | 0.579 [0.420, 0.797] | 3.72e-05 | below |
| c_fanout | class | fan-out (CK) | 234 | 3.889 [1.819, 8.317] | 0.993 | above |
| c_imports | class | import count (PMD) | 234 | 2.740 [1.593, 4.714] | 0.991 | above |
| c_halstead | class | Halstead 1977, volume | 234 | 6.148 [2.611, 14.473] | 0.999 | above |
| c_mi (reversed) | class | Maintainability Index | 234 | 2.451 [1.297, 4.629] | 0.959 | above |
| c_duplicated | class | clone lines (jscpd) | 234 | 1.370 [0.767, 2.447] | 0.602 | reaches above |

**Read the class rows with care.** Later arrivals fall in 10 distinct classes here, and the busiest holds 0.758 of them. A class measure then mostly describes that one class as it changes over the stream, so an association with later arrivals may be coincidental. These rows are not part of H6 in this analysis.

Left out by the variation rule (bound rows flagged or above zero, per arm): s1_long ({'officefloor': 0, 'spring': 41}), m_demeter ({'officefloor': 0, 'spring': 0}), m_duplicated ({'officefloor': 13, 'spring': 0}), c_lcom_star ({'officefloor': 1, 'spring': 310}), c_tcc ({'officefloor': 1, 'spring': 310}), c_god_class ({'officefloor': 0, 'spring': 41}), c_data_class ({'officefloor': 1, 'spring': 2}), c_demeter ({'officefloor': 0, 'spring': 0}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 6.185 (3.586, 7.600, 7.567) | 5.010 (3.400, 6.200, 5.500) | 1.235 [1.112, 1.371] | 1.299 [0.739, 2.284] |
| Organisation in bodies (positions) | 0.740 (0.286, 0.800, 1.200) | 0.800 (0.286, 0.857, 1.333) | 0.925 [0.767, 1.116] | 0.870 [0.357, 2.124] |
| Declarations (lines outside bodies) | 5.790 (3.771, 6.886, 6.867) | 5.160 (3.586, 5.414, 6.700) | 1.126 [1.011, 1.255] | 0.976 [0.742, 1.284] |
| Wiring (lines) | 2.590 (1.257, 3.343, 3.267) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 9.120 (5.314, 11.029, 11.333) | 5.960 (3.871, 6.271, 8.033) | 1.533 [1.378, 1.705] | 1.072 [0.653, 1.758] |
| Imports (lines) | 4.330 (2.671, 5.786, 4.567) | 0.640 (0.357, 0.529, 1.100) | 6.766 [5.284, 8.663] | 0.539 [0.218, 1.330] |
| Where logic landed: methods that existed | 0.900 (1.286, 0.429, 1.000) | 1.500 (1.500, 1.671, 1.300) | 0.499 [0.400, 0.623] | 0.655 [0.327, 1.311] |
| Where logic landed: new called methods | 1.600 (0.957, 2.571, 1.217) | 3.510 (1.900, 4.529, 4.200) | 0.406 [0.321, 0.512] | 0.475 [0.265, 0.849] |
| Where logic landed: new wired functions | 3.685 (1.343, 4.600, 5.350) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.405 (0.557, 0.357, 0.283) | 1.045 (1.043, 1.157, 0.917) | 0.388 [0.312, 0.481] | 0.435 [0.183, 1.033] |
| New wired functions | 0.720 (0.386, 0.971, 0.817) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 0.630 (0.614, 0.800, 0.450) | 0.940 (0.786, 1.071, 0.967) | 0.670 [0.538, 0.835] | 0.599 [0.289, 1.241] |
| Handed along: parameters of new called methods | 0.725 (0.700, 0.786, 0.683) | 0.910 (0.800, 1.057, 0.867) | 0.773 [0.568, 1.051] | 0.872 [0.444, 1.711] |
| Declared: injected parameters of new wired functions | 1.385 (0.771, 1.929, 1.467) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 2.480 (1.614, 3.114, 2.750) | 1.310 (0.943, 1.486, 1.533) | 1.893 [1.643, 2.182] | 1.029 [0.625, 1.694] |
| Handed along: values callers pass new methods | 0.015 (0.043, 0.000, 0.000) | 0.235 (0.300, 0.143, 0.267) | 0.063 [0.022, 0.181] | 0.039 [0.000228, 6.630] |
| Introduced: parameters and locals | 4.915 (2.457, 5.929, 6.600) | 3.220 (2.071, 3.671, 4.033) | 1.527 [1.388, 1.680] | 1.279 [0.914, 1.792] |
| Introduced: fields left in existing classes | 0.405 (0.143, 0.400, 0.717) | 0.560 (0.157, 0.657, 0.917) | 0.723 [0.569, 0.919] | 0.841 [0.313, 2.261] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 0.426
- officefloor: organisation's share of logic and organisation together 0.596 (200 checkpoints)
- spring: organisation's share of logic and organisation together 0.543 (200 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 40 (10) | 0.989, 0.987 (of 11062 and 9568) | 0.988, 0.985 (of 9927 and 8433) | 1.000, 1.000 (of 40 and 40) | 1.000 of 19, – of 0, 1.000 of 1 |
| spring | 40 (10) | 0.987, 0.982 (of 13973 and 12583) | 0.985, 0.979 (of 12006 and 10616) | 1.000, 1.000 (of 40 and 40) | 1.000 of 48, 1.000 of 40, 1.000 of 9 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.993, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.989, calls leaving the class 0.988; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 760; its calls to a method with no body in the tree (an interface's) 1480; checkpoints read with the project's libraries on the classpath 40 of 40
- spring: methods matched between the two 0.993, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.987, calls leaving the class 0.985; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 728; its calls to a method with no body in the tree (an interface's) 1560; checkpoints read with the project's libraries on the classpath 40 of 40

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class no, H2_method no, H4_intrusion_class no, H4_intrusion_method no, shape_joint no, H5 no.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | 202608011310 | 0 | `4240f611b950` |
| officefloor | 202608011310 | 1 | `09ea5e9116b6` |
| officefloor | 202608011310 | 2 | `97a9a2d2251f` |
| officefloor | 202608011310 | 3 | `f5e9bcc2ce33` |
| officefloor | 202608011310 | 4 | `e6d24833aefe` |
| officefloor | 202608011310 | 5 | `8d226c66b318` |
| officefloor | 202608011310 | 6 | `efc796f183d8` |
| officefloor | 202608011310 | 7 | `c6b01f5c733c` |
| officefloor | 202608011310 | 8 | `946502934865` |
| officefloor | 202608011310 | 9 | `5d18f7d13bed` |
| spring | 202608011310 | 0 | `640fa21d0834` |
| spring | 202608011310 | 1 | `d28665b5b227` |
| spring | 202608011310 | 2 | `2e861cd3d576` |
| spring | 202608011310 | 3 | `d101e7285a93` |
| spring | 202608011310 | 4 | `55b85546db49` |
| spring | 202608011310 | 5 | `d1f54d49797b` |
| spring | 202608011310 | 6 | `6a7f585aa104` |
| spring | 202608011310 | 7 | `6724141ab372` |
| spring | 202608011310 | 8 | `90a0417733ca` |
| spring | 202608011310 | 9 | `3f0783304743` |
