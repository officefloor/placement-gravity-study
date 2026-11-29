# petclinic-cohesion-prompt-202609160027

Role: **secondary**. Chains: officefloor 10, spring 10.

| Hypothesis | Tier | Verdict | p (Holm over the confirmatory; own p for secondary) |
|---|---|---|---|
| H1 | confirmatory | not supported | 1.000 |
| H2 | confirmatory | supported | 0.004 |
| H3 | secondary | supported | 0.009 |
| H4 | confirmatory | not supported | 1.000 |
| H5 | confirmatory | reversed | 1.000 |
| H6 | secondary | supported | 0.041 |
| H7 | secondary | not supported | 1 |

## H1, the force: forced less with function injection

Per checkpoint, the placements forced at the class (bound there with no other class holding what the code was bound to), function arm / methods arm half-way through the stream, **and** the gap over the stream (arm × checkpoint index); both one-sided below 1, 95% cluster-bootstrap intervals (chains resampled). Reported beside it: choice narrows (the test until 25 November 2026), per bound addition the other places in the code before its checkpoint that hold what its code was bound to, the ratio of the end of the stream to its start, at the class and at the method.

- **not supported** (p 1)
- **Forced per checkpoint, function arm / methods arm: 0.459 [0.341, 0.583]** (one-sided p 0.000999; cluster bootstrap; nbinom2)
- **Its change over the stream (arm × checkpoint index): 3.172 [1.916, 5.946]** (one-sided p 1; cluster bootstrap; nbinom2)
- Forced at the class a checkpoint: officefloor 0.459, spring 0.909; the methods arm's own rise over the stream 1.046 [0.425, 2.576]
- Reported, choice narrows at the class: 0.834 [0.344, 1.875] (n = 734; one-sided p 0.312; cluster bootstrap)
- Reported, at the class against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 0.834 [0.459, 1.514]
- Reported, methods arm at the class: 734 rows, 0.737 forced, 0.986 alternatives a row; over the thirds, forced 0.680, 0.767, 0.774; alternatives 1.062, 0.833, 1.032
- Reported, function arm at the class: 274 rows, 1 forced, 0 alternatives a row; over the thirds, forced 1, 1, 1; alternatives 0, 0, 0
- Reported, the function arm's ratio at the class: not estimated (every placement forced); function arm / methods arm: 2.46e-09 [0, –]
- Reported, choice narrows at the method: 5.382 [4.554, 6.502] (n = 589; one-sided p 1; cluster bootstrap)
- Reported, at the method against the upper margin 1.250 (as H1 stood until 22 November 2026, 90% Wald interval): 5.382 [4.017, 7.212]
- Reported, methods arm at the method: 589 rows, 0.219 forced, 11.217 alternatives a row; over the thirds, forced 0.316, 0.173, 0.191; alternatives 4.418, 12.886, 14.329
- Reported, function arm at the method: 318 rows, 0.258 forced, 6.714 alternatives a row; over the thirds, forced 0.163, 0.390, 0.206; alternatives 3.837, 5.020, 8.389
- Reported, the function arm's ratio at the method: 3.035 [1.664, 5.537]; function arm / methods arm: 0.783 [0.492, 1.245]
- Reported, at the method by type alone over the whole tree (as first built): 2.773 [2.031, 3.785]; methods on a host's control flow, per arm: officefloor 34.975, spring 57.992; by type over the whole tree: officefloor 47.050, spring 29.772; calls to a name the application declares that were followed by their receiver's type: 0.867 (the rest have a receiver the instrument cannot read)
- Reported, class rows bound to the class's own state, constants or methods: 0.673; method values of no declared type left out of the match: 1

## H2, a core draws code in (methods arm)

Where code was bound to a class or a method (1471 of 4769 problem and host rows, both arms; 1026 in the methods arm): the later intrusions' uses of the values that code was bound to (the core) against their uses of the rest the place held, what stood by and what the change introduced (the periphery), as a rate ratio per value. A later change counts each value once in each method its bound code is in.

- **At the class (the private members the code was bound to): 22.424 [16.687, 30.178]** (cluster bootstrap; Wald: 22.424 [19.737, 25.477])
- **At the method (its values): 12.191 [9.022, 17.225]** (cluster bootstrap; Wald: 12.191 [10.007, 14.852])
- **A core value come back to, function arm / methods arm, at the class: 0.104 [0.016, 0.378]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 622 (2789 uses), function arm 145 (589 uses))
- **A core value come back to, function arm / methods arm, at the method: 0.385 [0.225, 0.658]** (needed below 1; one-sided p 0.000999; cluster bootstrap; core records: methods arm 549 (1634 uses), function arm 275 (69 uses))
- Reported, the function arm: class 6.698 [4.923, 9.113]; method 2.242 [1.334, 3.770]
- Reported, officefloor, how bound uses are spread: at the class 279 uses of 131 fields, 0.333 to a chain's three most used, 0.502 to fields no checkpoint introduced; of 266 fields introduced, 46 used by later bound code (0.173); at the method 564 uses of 443 values, 0.144 to the three most used, 0.255 to values no checkpoint introduced; of 3811 introduced, 315 used later (0.083)
- Reported, spring, how bound uses are spread: at the class 899 uses of 294 fields, 0.337 to a chain's three most used, 0.634 to fields no checkpoint introduced; of 561 fields introduced, 124 used by later bound code (0.221); at the method 767 uses of 411 values, 0.351 to the three most used, 0.459 to values no checkpoint introduced; of 3387 introduced, 256 used later (0.076)
- Reported, officefloor, the sinew shape at the class: 79 places, 279 uses; effective number of values 1.566 (over the thirds 2.350, 1.713, 1.537); the most used value's share 0.873; changes repeating a combination already used there 0.174 of 138
  - most used values: `Owner` telephone 13; `Owner` city 13; `Owner` address 13; `Owner` email 12; `Owner` registrationDate 11
  - most used combinations: `JdbcOwnerRepositoryImpl` {namedParameterJdbcTemplate} 7; `JpaOwnerRepositoryImpl` {em} 6; `Owner` {registrationDate} 4; `JdbcOwnerRepositoryImpl` {namedParameterJdbcTemplate} 2; `JpaOwnerRepositoryImpl` {em} 2
- Reported, officefloor, the sinew shape at the method: 229 places, 564 uses; effective number of values 1.880 (over the thirds 1.786, 1.566, 1.940); the most used value's share 0.675; changes repeating a combination already used there 0.128 of 328
  - most used values: `EnsureUniqueIdentity service` existing 5; `EnsureUniqueIdentity service` existing 4; `OwnerMapper locality` owner 4; `Households membersOf` ownerRepository 3; `Households membersOf` lastName 3
  - most used combinations: `OwnerMapper locality` {owner} 4; `OwnerMapper locality` {owner} 3; `OwnerMapper locality` {owner} 3; `OwnerMapper locality` {owner} 3; `OwnerMapper locality` {owner} 3
- Reported, spring, the sinew shape at the class: 136 places, 899 uses; effective number of values 1.801 (over the thirds 1.764, 1.955, 1.749); the most used value's share 0.820; changes repeating a combination already used there 0.549 of 641
  - most used values: `ClinicServiceImpl` ownerRepository 20; `ClinicServiceImpl` ownerRepository 18; `ClinicServiceImpl` ownerRepository 18; `ClinicServiceImpl` ownerRepository 17; `OwnerRestControllerV1` clinicService 17
  - most used combinations: `ClinicServiceImpl` {ownerRepository} 18; `ClinicServiceImpl` {ownerRepository} 17; `ClinicServiceImpl` {ownerRepository} 17; `ClinicServiceImpl` {ownerRepository} 17; `OwnerRestControllerV1` {clinicService} 16
- Reported, spring, the sinew shape at the method: 259 places, 767 uses; effective number of values 1.499 (over the thirds 1.498, 1.419, 1.460); the most used value's share 0.798; changes repeating a combination already used there 0.441 of 589
  - most used values: `OwnerRestControllerV1 addOwner` owner 20; `OwnerRestControllerV1 addOwner` owner 19; `OwnerRestControllerV1 addOwner` owner 19; `OwnerRestControllerV1 addOwner` owner 18; `ClinicServiceImpl createOwner` owner 17
  - most used combinations: `OwnerRestControllerV1 addOwner` {owner} 17; `OwnerRestControllerV1 addOwner` {owner} 16; `OwnerRestControllerV1 addOwner` {owner} 15; `OwnerRestControllerV1 addOwner` {owner} 14; `OwnerRestControllerV1 addOwner` {owner} 14
- Reported, at the class on its fields only (as until 19 November 2026): 5.718 [4.978, 6.567]
- Reported, at the class with every member the code was bound to as the core, private or not (as until 22 November 2026): 20.228 [17.808, 22.976]
- Reported, officefloor, the core's width at the class: 2.021 values a row (median 1, 145 rows); over the thirds of the stream 2.105, 1.651, 2.477
- Reported, spring, the core's width at the class: 1.484 values a row (median 1, 622 rows); over the thirds of the stream 1.396, 1.416, 1.741
- Reported, officefloor, the core's width at the method: 1.400 values a row (median 1, 275 rows); over the thirds of the stream 1.310, 1.323, 1.500
- Reported, spring, the core's width at the method: 1.273 values a row (median 1, 549 rows); over the thirds of the stream 1.263, 1.228, 1.323
- Reported, H2 as it stood until 19 November 2026 (later intrusions bound to what stood by, per value that stood by): class 1.190 [1.163, 1.219]; method 1.466 [1.254, 1.714]
- Reported, officefloor: 495 bound rows; at the class 1.535 fields stood by, 151 of 701 later intrusions bound to one of them (0.215); at the method 0.444 values stood by, 9 of 165 (0.055)
- Reported, officefloor, introduced there by the change: at the class 0.182 fields, 86 of 701 later intrusions bound to one of them (0.123), to one that stood by or was introduced 237 (0.338); at the method 0.945 values, 18 of 165 (0.109), to either 26 (0.158)
- Reported, spring: 1075 bound rows; at the class 5.895 fields stood by, 1487 of 5694 later intrusions bound to one of them (0.261); at the method 0.743 values stood by, 279 of 2166 (0.129)
- Reported, spring, introduced there by the change: at the class 0.350 fields, 169 of 5694 later intrusions bound to one of them (0.030), to one that stood by or was introduced 1654 (0.290); at the method 1.150 values, 42 of 2166 (0.019), to either 320 (0.148)
- Reported, on log(1 + bystanders): class 1.490 [1.327, 1.652]; method 2.568 [1.940, 3.197]
- Reported, per value that stood by, the function arm: class 1.396 [1.252, 1.557]; method 2.144 [0.740, 6.212]
- Reported, with what the change introduced counted beside what stood by (later intrusions bound to either, per value of both): class 1.146 [1.122, 1.170]; method 1.324 [1.178, 1.488]; in the function arm, class 1.446 [1.305, 1.602]; method 1.550 [1.212, 1.982]
- Reported, H2 as it stood until 17 November 2026 (later intrusion per binding): class 1.072 [1.035, 1.111]; method 1.221 [1.155, 1.290]
- For information, the same on the problem's own lines: 1.243 [1.163, 1.328]
- Reported, per binding, any later change, bound or not: class 1.049 [1.009, 1.091]; method 1.218 [1.158, 1.281]
- Reported, per binding, existing hosts only: class 1.076 [1.036, 1.117]; method 1.225 [1.159, 1.294]
- Reported, per binding, without injected dependencies: class 1.035 [1.000, 1.072]; method 1.213 [1.148, 1.282]

## H3, the encapsulation fills (methods arm)

Runs that need a pre-existing value 1061 over 10 chains; the slope of log(1 + bystanders) on the checkpoint index, cluster-bootstrap 95% interval (1000 refits).

- **Bystanders on the checkpoint index: 0.005 [0.001, 0.007]**
- **Within a class, the class's bystanders: 0.016 [0.010, 0.020]** (124 classes with runs at two or more checkpoints)
- **Within a method, the method's bystanders: 0.006 [0.003, 0.008]** (150 methods)
- Reported, within a place in the function arm: class 0.002 [-0.002, 0.008]; method 0.006 [0.004, 0.009]
- Reported, method bystanders -0.001 [-0.007, 0.004]; class bystanders 0.006 [-0.003, 0.014]
- Reported, without injected dependencies 0.007 [-0.002, 0.016]; without constants 0.002 [-0.007, 0.011]
- Reported, the function arm's slope: 0.002 [-0.007, 0.010]
- Reported, officefloor: 690 of 2066 runs need a pre-existing value (0.666 free); per such run, needed 1.745, bystanders 1.439 (method 0.507, class 0.932; without constants 1.184); over the thirds of the stream 0.862, 1.722, 1.459; fields left behind per addition 0.467; method values introduced per addition 6.380
- Reported, spring: 1061 of 2034 runs need a pre-existing value (0.478 free); per such run, needed 1.609, bystanders 6.702 (method 0.845, class 5.857; without constants 6.031); over the thirds of the stream 4.670, 7.836, 7.747; fields left behind per addition 0.983; method values introduced per addition 5.602
- Reported, H3 as first registered (bindings of runs into existing methods): on log(host positions) -0.100 [-0.127, -0.073]; on the checkpoint index -0.002 [-0.006, 0.002]
- Reported, bindings in the function arm: on host size -0.181 [-0.233, -0.129]
- Reported, bindings at class level (methods arm): on class size 0.008 [-0.018, 0.033]
- Reported, bindings without injected dependencies: on host size -0.117 [-0.142, -0.091]; class level on class size -0.014 [-0.037, 0.010]

## H4, function injection forms no core

- **Function arm's bystanders (arm term, at checkpoint 30.5, the middle of the stream): -0.984 [-1.123, -0.837]**
- **Their slope on the checkpoint index (interaction): -0.000486 [-0.004, 0.004]**
- **Later intrusion where bound code was placed, function arm / methods arm: at the class 0.394 [0.277, 0.588]; at the method 0.434 [0.240, 0.733]**
- **How well-trodden the files a change went back into were (for each existing file it changed, production Java and wiring alike, the earlier checkpoints that had changed it), function arm / methods arm: 0.830 [0.764, 0.907]** (needed below 1; one-sided p 0.000999; cluster bootstrap); per checkpoint: officefloor 18.500 (Java 11.270, wiring 7.230); spring 22.600 (Java 22.600, wiring 0)
- Reported, the plain number of existing files gone back into (as first built: it counts a change spread over small files as more), function arm / methods arm: 1.052 [0.983, 1.125]; per checkpoint: officefloor 2.948 (Java 2.338, wiring 0.610); spring 2.803 (Java 2.803, wiring 0)
- How much a core value is come back to, function arm / methods arm (H2's arm contrast): at the class 0.104 [0.016, 0.378]; at the method 0.385 [0.225, 0.658]
- Reported, officefloor, uses per 100 values and later checkpoints: at the class core 7.418 (589 uses of 293 values in 145 rows), periphery 0.543; at the method core 0.841 (69 uses of 385 values in 275 rows), periphery 0.267
- Reported, spring, uses per 100 values and later checkpoints: at the class core 9.565 (2789 uses of 923 values in 622 rows), periphery 0.444; at the method core 8.469 (1634 uses of 699 values in 549 rows), periphery 0.542
- Reported, officefloor: per checkpoint, classes its bound code goes back into 0.398, wiring files changed again 0.557
- Reported, spring: per checkpoint, classes its bound code goes back into 1.270, wiring files changed again 0.000
- Reported, reopening, function arm / methods arm: classes 0.314 [0.269, 0.365]; with wiring files 0.752 [0.672, 0.841]
- Reported, bystanders without injected dependencies: arm -0.406 [-0.530, -0.283], slope -0.005 [-0.009, -0.000521]
- Reported, the needed values, function arm against methods arm: 0.031 [-0.024, 0.086] (expected about 0: the same stream)
- Reported, H4 as first registered (bindings): arm at a host of 3.9 positions -0.399 [-0.487, -0.310]; slope on host size -0.102 [-0.155, -0.050]
- Reported, the arm difference in bindings at a host of 10 positions -0.494 [-0.600, -0.388]; 25 positions -0.588 [-0.727, -0.448]; 50 positions -0.659 [-0.827, -0.490]
- Amount added since the base, function arm / methods arm at the final checkpoint: 0.982 [0.922, 1.043], in band: yes
- Reported, the ratio of the totals: 0.853
- Wiring growth: slope -0.010, interval [-0.011261461517088081, -0.008805223673242569], against: no
- Wiring concentration: largest file 0.187, against: no
- Reported, bindings without parameters: arm -0.232 [-0.317, -0.147], slope -0.044 [-0.099, 0.010]
- Reported, bindings without injected dependencies: arm -0.311 [-0.405, -0.218], slope -0.079 [-0.131, -0.028]
- Reported, trajectory of the bindings (arm × checkpoint): 0.001 [-0.002, 0.004]

## H5, surface against volume

Per checkpoint, the links it added between blocks of logic (the surface: a method calling a method, a method using a field that holds state, a function wired to the next), each weighed by the data it carries (a call 1, +1 per parameter, +1 if it returns a value; a state link 1; a wiring edge 1, +1 if it carries a value), an injected dependency weighing nothing; against the logic it added (the volume). The function arm's ratio half-way through the stream, for the same logic, below 1, **and** its interaction with the checkpoint index below 1 (the gap widens); one-sided, 95% cluster-bootstrap intervals (chains resampled).

- **reversed** (p 1)
- **Weighted links added, function arm / methods arm, for the same logic: 1.186 [1.109, 1.261]** (one-sided p 1; cluster bootstrap); Wald: 1.186 [1.108, 1.269]
- **The gap over the stream (arm × checkpoint index): 1.135 [0.987, 1.304]** (one-sided p 0.960; cluster bootstrap); Wald: 1.135 [0.965, 1.334]
- Reported, constants not counted as state links (the test until 25 November 2026): arm 1.228 [1.148, 1.314], over the stream 1.095 [0.925, 1.295]
- Reported, the links counted, not weighed (the test until 24 November 2026): arm 1.190 [1.125, 1.258], over the stream 0.922 [0.794, 1.071]
- Weight added a checkpoint: officefloor 17.761, spring 14.768; links added: officefloor 8.445, spring 6.935; logic added: officefloor 9.121, spring 8.672
- Reported, call links weighed: function arm / methods arm 1.171 [1.062, 1.290], over the stream 1.268 [1.041, 1.544]; a checkpoint officefloor 14.646, spring 12.356
- Reported, state links weighed: function arm / methods arm 0.796 [0.613, 1.034], over the stream 0.770 [0.480, 1.236]; a checkpoint officefloor 1.186, spring 1.407
- Reported, constant links weighed: function arm / methods arm 0.731 [0.620, 0.860], over the stream 2.041 [1.210, 3.443]; a checkpoint officefloor 0.777, spring 1.005
- Reported, flow links weighed: function arm / methods arm not estimated (no data), over the stream not estimated (no data); a checkpoint officefloor 1.153, spring 0
- Reported, lost links weighed: function arm / methods arm 2.328 [1.929, 2.809], over the stream 0.619 [0.332, 1.157]; a checkpoint officefloor 6.794, spring 4.848
- Reported, without the logic in the model: arm 1.213 [1.113, 1.321], over the stream 1.205 [1.011, 1.435]; the methods arm's own rise over the stream 1.781 [1.090, 2.910]; links per e-fold logic 1.723 [1.612, 1.841]
- Reported, officefloor: 587 checkpoints; links added a checkpoint 8.445 (call 5.330, state 1.186, constant 0.777, flow 1.152; lost 3.201); over the thirds 7.015, 9.015, 9.364; links per position of logic 0.926; the tree's links per method at the end 1.754
  - weighed: 17.761 a checkpoint (call 14.646, state 1.186, constant 0.777, flow 1.153; lost 6.794); per position of logic 1.947; wiring edges whose weight could not be read from the Java (weighed 1) 2 of 676
  - its call links by caller: from wired functions 3.162, from other methods 2.169 (over the thirds 0.995, 2.480, 3.091); within the caller's class 0.801, across classes 4.530
- Reported, spring: 585 checkpoints; links added a checkpoint 6.935 (call 4.523, state 1.407, constant 1.005, flow 0.000; lost 2.121); over the thirds 6.035, 6.515, 8.362; links per position of logic 0.800; the tree's links per method at the end 1.758
  - weighed: 14.768 a checkpoint (call 12.356, state 1.407, constant 1.005, flow 0.000; lost 4.848); per position of logic 1.703; wiring edges whose weight could not be read from the Java (weighed 1) 0 of 0
  - its call links by caller: from wired functions 0.000, from other methods 4.523 (over the thirds 3.775, 3.890, 6.016); within the caller's class 0.947, across classes 3.576

## H6, shape does not draw code in

- **not above** (one-sided: each rate ratio below 1.250); each measure fitted alone at its level, with the bindings and the bystanders in the model, 90% intervals: method measures on intrusion at the method (n = 939), class measures on intrusion at the class, one row per class and checkpoint with the class's size held fixed (n = 1318); reported, two-sided (0.800 to 1.250): unresolved
  - s4_cognitive (method): 0.673 [0.508, 0.877], one-sided p 0.000999 (two-sided TOST p 0.946)
  - m_cyclomatic (method): 0.704 [0.568, 0.892], one-sided p 0.000999 (two-sided TOST p 0.900)
  - c_gini (class): 1.118 [1.038, 1.192], one-sided p 0.007 (two-sided TOST p 0.000695)
  - c_wmc (class): 0.887 [0.686, 1.148], one-sided p 0.014 (two-sided TOST p 0.253)
  - c_lcom_star (class): 1.033 [0.911, 1.238], one-sided p 0.041 (two-sided TOST p 0.006)
  - Left out by the variation rule: s1_long ({'officefloor': 1, 'spring': 133})
  - Reported, a sensitivity reading: H6's rule with the literature's coupling measures put back (fan-out, CBO, RFC; read apart in this plan as reach): **against** over c_cbo, c_fanout, c_gini, c_lcom_star, c_rfc, c_wmc, m_cyclomatic, m_fanout, s4_cognitive; wholly above the margin: c_cbo, c_fanout, c_rfc, m_fanout. It changes no verdict.
- Reported, the block as first registered, together in one model on method-level intrusion: s4_cognitive 0.659 [0.552, 0.788]; s5_class_gini 1.147 [1.015, 1.295]
- Reported, that block on class-level intrusion: s4_cognitive 0.914 [0.831, 1.006]; s5_class_gini 1.469 [1.369, 1.575]
- Reported, that block without the problem terms, the bindings and the bystanders: s4_cognitive 1.345 [1.197, 1.513]; s5_class_gini 1.230 [1.059, 1.429]
- Reported, reach (how far a place reaches out; with the sinew measures, predicted above 1): m_fanout 4.331 [3.618, 5.186]; c_cbo 1.758 [1.469, 2.105]; c_fanout 1.758 [1.469, 2.105]
- Reported, the sinew measures (data flow, not shape; predicted above 1), later intrusion with the bindings and the bystanders in the model: s3_junction at the method 0.932 [0.683, 1.271], at the class 1.089 [0.936, 1.268]; left out by the variation rule: s2_stuck ({'officefloor': 0, 'spring': 13})
- Reported, junction × arm (s3_junction): 0.472 [0.253, 0.881]
- Reported, junction × arm (s3_junction_injection_aware): 0.563 [0.314, 1.007]

## H7, spread does not see it (methods arm; secondary)

Per unit that placed or edited code in classes that existed before it, those classes beyond the first (a new class is a free choice and is not counted): co-change spread, the change-coupling literature's measure. The ratio of the spread of a unit with a placement forced at the class (by encapsulation) to one without, at the same change size and point in the stream; one-sided, shown below the upper margin 1.250, 90% interval (restated 21 November 2026; until then *forced changes spread*, one-sided above 1).

- **not supported** (against)
- **Forced: 2.274 [1.889, 2.812]** (n = 563, poisson; one-sided p below the margin 1)
- Reported, forced by binding with no alternative (H1's): 2.180 [1.784, 2.666]; forced without the change's size: 3.697 [2.976, 4.592]
- Reported, the spread's rise over the stream (end against start): all units 1.041 [0.810, 1.340] (n = 563, nbinom2); forced units 0.960 [0.729, 1.264] (n = 336, nbinom2); unforced units 1.782 [0.899, 3.531] (n = 227, poisson)
- Reported, methods arm: 563 units, 2.162 existing classes a unit (2.885 with new ones), 0.604 in more than one; units with a forced placement 0.597, their classes 2.643 against 1.449; over the thirds, all 2.194, 2.058, 2.235; forced 2.729, 2.339, 2.936; unforced 1.329, 1.523, 1.494
- Reported, function arm: 478 units, 2.021 existing classes a unit (3.042 with new ones), 0.546 in more than one; units with a forced placement 0.266, their classes 2.709 against 1.772; over the thirds, all 1.389, 1.923, 2.669; forced 1.633, 2.510, 3.583; unforced 1.325, 1.681, 2.297
- Reported, the function arm: forced 1.307 [1.079, 1.584]; rise 4.451 [3.151, 6.288]; function arm / methods arm: 0.373 [0.278, 0.502]

### Where the growth of existing classes came from

Positions added to classes that existed, by the placement that added them: forced at the class, with a choice there, or not bound at the class.

- officefloor arm: 2480.000 positions; forced 0.162, chosen 0.082, unbound 0.756; forced over the thirds 0.133, 0.199, 0.143
- spring arm: 3509.000 positions; forced 0.465, chosen 0.050, unbound 0.485; forced over the thirds 0.572, 0.442, 0.370

By the strictest access of the members the code was bound to at the class: private forces; package and protected are a looser encapsulation (descriptive).

- officefloor arm: private 0.162, package 0.032, protected 0.000806, public 0.041, unbound 0.765
- spring arm: private 0.465, package 0.000855, protected 0.006, public 0.030, unbound 0.498

Within the forced growth, whether the lever of injection was there: bound to the class's own private state, constants or methods (no lever), or only to injected private fields, which another class could declare too (the opportunity to duplicate the core; still forced, because it was not exercised).

- officefloor arm: 402.000 positions forced (0.162 of the growth, 166 placements); own private members 1.000; injected only 0.000 (another class already holds the dependencies 0.000, none yet 0.000)
- spring arm: 1630.000 positions forced (0.465 of the growth, 643 placements); own private members 0.671; injected only 0.329 (another class already holds the dependencies 0.253, none yet 0.076)

### Where coupling between classes came from

Calls between classes each unit added (the tree after it less the tree before), over every class.

- officefloor arm: 1229 calls added over 590 units; in units with a forced placement 184 (0.150), in the others 746; between existing classes changed together 65 (0.053), of it in forced units 21 (0.017)
- spring arm: 956 calls added over 590 units; in units with a forced placement 583 (0.610), in the others 359; between existing classes changed together 131 (0.137), of it in forced units 125 (0.131)

### Pairs of classes changed together

- The coupling of pairs changed together more than once (calls between them before the unit) on the index: 2.064 [1.735, 2.455] (196 pairs, 809 rows)
- officefloor arm: 802 pairs of classes changed together, 90 more than once; of those, coupling rose in 16 and fell in 6
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain1), changed together 5 times, calls between them 3 → 11
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain7), changed together 5 times, calls between them 3 → 7
  - candidate for redistribution: `MembershipLevels` and `OwnerMapper` (officefloor/blind-202609160027/chain7), changed together 5 times, calls between them 1 → 2
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain4), changed together 4 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain2), changed together 4 times, calls between them 3 → 5
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain5), changed together 3 times, calls between them 3 → 8
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain3), changed together 3 times, calls between them 3 → 4
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain9), changed together 3 times, calls between them 3 → 4
  - candidate for redistribution: `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain0), changed together 3 times, calls between them 2 → 3
  - candidate for redistribution: `CityRegion` and `OwnerMapper` (officefloor/blind-202609160027/chain9), changed together 3 times, calls between them 1 → 2
- spring arm: 551 pairs of classes changed together, 197 more than once; of those, coupling rose in 48 and fell in 13
  - candidate for redistribution: `ClinicServiceImpl` and `OwnerRestControllerV1` (spring/blind-202609160027/chain3), changed together 16 times, calls between them 9 → 10
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain2), changed together 15 times, calls between them 0 → 8
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609160027/chain0), changed together 13 times, calls between them 3 → 9
  - candidate for redistribution: `Owner` and `OwnerRestControllerV1` (spring/blind-202609160027/chain4), changed together 13 times, calls between them 2 → 4
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain3), changed together 12 times, calls between them 0 → 6
  - candidate for redistribution: `ClinicServiceImpl` and `JdbcOwnerRepositoryImpl` (spring/blind-202609160027/chain2), changed together 11 times, calls between them 6 → 12
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain7), changed together 11 times, calls between them 0 → 6
  - candidate for redistribution: `ClinicServiceImpl` and `JpaOwnerRepositoryImpl` (spring/blind-202609160027/chain2), changed together 10 times, calls between them 6 → 12
  - candidate for redistribution: `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain8), changed together 10 times, calls between them 1 → 8
  - candidate for redistribution: `ClinicServiceImpl` and `JdbcOwnerRepositoryImpl` (spring/blind-202609160027/chain3), changed together 9 times, calls between them 6 → 14

## Reported: where forced coupling came from

Each class a forced change went into: *contained* (no call added across its boundary); *problem or reuse* (every call it added joins two classes whose private data the change needed, or reaches a member that was already open); *other* (some call reaches a member the change opened, in a class whose data it did not need: a utility, as the author reads it). The calls are counted once each by the same sources.

- officefloor arm, forced class rows 141: contained 17 (0.121), problem or reuse 17 (0.121), other 107 (0.759)
  - calls of forced changes: problem 10, reuse 96, other 128
  - calls of unforced changes: problem 0, reuse 616, other 602
- spring arm, forced class rows 578: contained 98 (0.170), problem or reuse 224 (0.388), other 256 (0.443)
  - calls of forced changes: problem 210, reuse 544, other 353
  - calls of unforced changes: problem 0, reuse 243, other 434

## Reported: split or concentrate (redesign reading)

*Split:* a class whose forced changes fall into groups sharing none of its values. *Concentrate:* a pair changed together at least three times over the same data, its coupling rising.

- spring arm, split: 76 classes with two or more forced changes; flagged 11, of which 6 with groups changed with different classes
  - `OwnerRestControllerV1` (spring/blind-202609160027/chain2, at 10): groups clinicService | telephoneNormalizer; changed with different classes: yes
  - `OwnerRestControllerV1` (spring/blind-202609160027/chain3, at 44): groups clinicService | ownerMapper; changed with different classes: no
  - `ClinicServiceImpl` (spring/blind-202609160027/chain3, at 36): groups DAILY_OWNER_LIMIT, customerCodeGenerator, ownerRepository | findHouseholdMembers(); changed with different classes: no
  - `ClinicServiceImpl` (spring/blind-202609160027/chain8, at 52): groups ownerRepository | flagPossibleDuplicate(); changed with different classes: no
  - `ClinicServiceImpl` (spring/blind-202609160027/chain9, at 32): groups ownerRepository | customerCodeGenerator; changed with different classes: no
  - `Owner` (spring/blind-202609160027/chain1, at 27): groups address, city, telephone | email, namesakeCount; changed with different classes: yes
  - `Owner` (spring/blind-202609160027/chain3, at 39): groups address, city, email, householdId, telephone | registrationDate; changed with different classes: yes
  - `Owner` (spring/blind-202609160027/chain4, at 27): groups address, city, telephone | email, namesakeCount; changed with different classes: yes
  - `Owner` (spring/blind-202609160027/chain6, at 20): groups address, city, telephone | customerCode, registrationDate; changed with different classes: no
  - `Owner` (spring/blind-202609160027/chain7, at 32): groups MAX_MEMBERSHIP_LEVEL, address, city, email, householdId, namesakeCount, postcode, telephone | customerCode; changed with different classes: yes
- spring arm, concentrate: 516 pairs changed together, 108 at least three times; flagged 30
  - `ClinicServiceImpl` and `OwnerRestControllerV1` (spring/blind-202609160027/chain3): changed together 16 times, the same data 1.000
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain2): changed together 15 times, the same data 0.786
  - `Owner` and `OwnerRestControllerV1` (spring/blind-202609160027/chain0): changed together 13 times, the same data 1.000
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain3): changed together 12 times, the same data 0.818
  - `ClinicServiceImpl` and `JdbcOwnerRepositoryImpl` (spring/blind-202609160027/chain2): changed together 11 times, the same data 1.000
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain7): changed together 11 times, the same data 0.800
  - `ClinicServiceImpl` and `JpaOwnerRepositoryImpl` (spring/blind-202609160027/chain2): changed together 10 times, the same data 1.000
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain8): changed together 10 times, the same data 0.556
  - `ClinicServiceImpl` and `JdbcOwnerRepositoryImpl` (spring/blind-202609160027/chain3): changed together 9 times, the same data 1.000
  - `ClinicServiceImpl` and `Owner` (spring/blind-202609160027/chain6): changed together 9 times, the same data 0.500
- officefloor arm, split: 31 classes with two or more forced changes; flagged 2, of which 2 with groups changed with different classes
  - `Owner` (officefloor/blind-202609160027/chain6, at 30): groups email, householdId, namesakeCount, telephone | city, postcode; changed with different classes: yes
  - `Owner` (officefloor/blind-202609160027/chain8, at 30): groups email, hasEmail(), householdId, namesakeCount, telephone | city, postcode; changed with different classes: yes
- officefloor arm, concentrate: 779 pairs changed together, 32 at least three times; flagged 2
  - `Owner` and `OwnerMapper` (officefloor/blind-202609160027/chain9): changed together 3 times, the same data 1.000
  - `CityRegion` and `OwnerMapper` (officefloor/blind-202609160027/chain9): changed together 3 times, the same data 0.500

## Reported: surface against volume, and ripple

A class's surface (calls out and in) against its volume (methods). The exponent below 1: surface grows slower than volume, so concentrating saves communication; above 1: faster. Ripple: of the later changes to a method a unit's new call reached, the share that also changed the calling class.

- officefloor arm: exponent across the classes of the last tree 0.706 [0.667, 0.745] (1896 classes); within a class as it grows 0.891 [0.809, 0.973] (334 classes, 904 changes)
  - surface a change added, forced against unforced at the same methods added: 0.185 [-0.055, 0.424]; forced 0.766 calls for 0.723 methods; unforced 0.532 calls for 0.628 methods
- spring arm: exponent across the classes of the last tree 0.749 [0.700, 0.799] (965 classes); within a class as it grows 0.759 [0.617, 0.900] (214 classes, 1157 changes)
  - surface a change added, forced against unforced at the same methods added: 0.230 [0.095, 0.365]; forced 0.817 calls for 0.683 methods; unforced 0.617 calls for 0.763 methods
- Ripple, officefloor arm, forced, opened: 134 new calls; 7 reach a method changed later, 10 later changes, 3 of them changing the caller too (0.300; by chance 0.146; ratio 2.060)
- Ripple, officefloor arm, forced, existing: 100 new calls; 21 reach a method changed later, 21 later changes, 3 of them changing the caller too (0.143; by chance 0.049; ratio 2.905)
- Ripple, officefloor arm, unforced, opened: 602 new calls; 65 reach a method changed later, 87 later changes, 29 of them changing the caller too (0.333; by chance 0.136; ratio 2.448)
- Ripple, officefloor arm, unforced, existing: 616 new calls; 12 reach a method changed later, 13 later changes, 2 of them changing the caller too (0.154; by chance 0.079; ratio 1.943)
- Ripple, spring arm, forced, opened: 531 new calls; 65 reach a method changed later, 106 later changes, 45 of them changing the caller too (0.425; by chance 0.301; ratio 1.412)
- Ripple, spring arm, forced, existing: 576 new calls; 63 reach a method changed later, 84 later changes, 32 of them changing the caller too (0.381; by chance 0.369; ratio 1.033)
- Ripple, spring arm, unforced, opened: 434 new calls; 81 reach a method changed later, 141 later changes, 41 of them changing the caller too (0.291; by chance 0.370; ratio 0.785)
- Ripple, spring arm, unforced, existing: 243 new calls; 14 reach a method changed later, 19 later changes, 5 of them changing the caller too (0.263; by chance 0.246; ratio 1.069)

## Reported: a filled ball or pebbles

Each class (and, in the function arm, each wiring flow file) as a container of blocks of logic (methods). At each chain's last checkpoint: blocks, volume a block, the largest block's share and internal links a block. The growth exponent: within a container over the stream, log(blocks) on log(volume); near 1 it grows by adding blocks (pebbles), near 0 by swelling the blocks it has (a filled ball); 95% interval over containers resampled.

- officefloor, class, concentrations: 120 at the end; blocks 8.575, volume a block 2.870, largest block 0.524, internal links a block 0.492; growth exponent 0.624 [0.514, 0.778] (111 containers that grew)
- officefloor, class, rest: 1776 at the end; blocks 1.899, volume a block 2.777, largest block 0.871, internal links a block 0.235; growth exponent 0.093 [0.054, 0.142] (191 containers that grew)
- officefloor, class, all: 1896 at the end; blocks 2.322, volume a block 2.783, largest block 0.849, internal links a block 0.251; growth exponent 0.298 [0.232, 0.382] (302 containers that grew)
- officefloor, flow, concentrations: 9 at the end; blocks 31.444, volume a block 3.677, largest block 0.104, internal links a block 1.111; growth exponent 0.841 [0.804, 0.878] (9 containers that grew)
- officefloor, flow, rest: 502 at the end; blocks 2.422, volume a block 2.293, largest block 0.697, internal links a block 0.871; growth exponent 0.336 [0.184, 0.462] (76 containers that grew)
- officefloor, flow, all: 511 at the end; blocks 2.933, volume a block 2.317, largest block 0.687, internal links a block 0.875; growth exponent 0.611 [0.471, 0.695] (85 containers that grew)
- spring, class, concentrations: 130 at the end; blocks 12.054, volume a block 3.371, largest block 0.456, internal links a block 0.592; growth exponent 0.591 [0.508, 0.694] (120 containers that grew)
- spring, class, rest: 835 at the end; blocks 3.463, volume a block 3.543, largest block 0.646, internal links a block 0.484; growth exponent 0.376 [0.263, 0.532] (79 containers that grew)
- spring, class, all: 965 at the end; blocks 4.621, volume a block 3.520, largest block 0.621, internal links a block 0.499; growth exponent 0.522 [0.447, 0.601] (199 containers that grew)

## Reported: encapsulation and the reader

Whether encapsulation answers a reader's limit: per author group (on a history, declared agent commits against people), the private share of the members a unit introduces, the share of growth of existing classes arriving forced, the members opened per class row changed, and the methods of the classes code lands in; by the system's size in tokens against a context window (below 200k, 200k to 1M, above 1M). Predicted (the author's question): agents make fewer private, open more and let classes grow larger where the system fits in a window, the difference narrowing where it does not.

- officefloor, all: 584 units in 10 repositories; private share 0.352 of 3116.000 introduced; forced share 0.162; opened per class row 0.885 (913 rows); class methods mean 9.927, median 3.000; splits per unit 0.009; median tokens 33744.500
- officefloor, below 200k: 584 units in 10 repositories; private share 0.352 of 3116.000 introduced; forced share 0.162; opened per class row 0.885 (913 rows); class methods mean 9.927, median 3.000; splits per unit 0.009; median tokens 33744.500
- spring, all: 585 units in 10 repositories; private share 0.408 of 3266.000 introduced; forced share 0.465; opened per class row 0.989 (1167 rows); class methods mean 18.191, median 11.000; splits per unit 0.038; median tokens 31685.000
- spring, below 200k: 585 units in 10 repositories; private share 0.408 of 3266.000 introduced; forced share 0.465; opened per class row 0.989 (1167 rows); class methods mean 18.191, median 11.000; splits per unit 0.038; median tokens 31685.000

## Reported: the binding levels

Three results rest on how injection is counted. Each is read here three ways, function arm against methods arm, as a rate ratio. Since 27 November 2026 (PLAN.md §9 row 128) H1, H2's arm contrast and H4's later intrusion pass only if they also pass with injection ignored and with injection excluded, the two levels that count both arms alike: those are on the cluster bootstrap and enter each hypothesis's p. The registered rule's tests are above; here it keeps its 95% Wald reading. H1 at the method is reported at every level (Wald).

- **injection ignored (an injected field and an injected parameter both bind) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 657, spring 1026
  - H1, placements with no other place, at the class: half-way 0.459 [0.347, 0.584], rise 3.172 [1.909, 5.695] (a checkpoint: officefloor 0.459, spring 0.909)
  - the same at the method (reported under every rule): half-way 1.326 [0.979, 1.796], rise 3.981 [1.973, 8.030] (a checkpoint: officefloor 0.325, spring 0.217)
  - H4, later intrusion at the class: 0.309 [0.222, 0.409]
  - H4, later intrusion at the method: 0.408 [0.275, 0.600]
  - H2, uses of a core value at the class: 0.104 [0.021, 0.417] (core records: function 145, methods 622)
  - H2, uses of a core value at the method: 0.407 [0.287, 0.568] (core records: function 497, methods 549)
- **the registered rule (an injected field binds, an injected parameter does not) — reported (Wald)**; bound rows followed: officefloor 445, spring 1026
  - H1, placements with no other place, at the class: half-way 0.459 [0.376, 0.561], rise 3.172 [1.941, 5.185] (a checkpoint: officefloor 0.459, spring 0.909)
  - the same at the method (reported under every rule): half-way 0.577 [0.400, 0.831], rise 3.982 [1.617, 9.807] (a checkpoint: officefloor 0.137, spring 0.217)
  - H4, later intrusion at the class: 0.394 [0.287, 0.543]
  - H4, later intrusion at the method: 0.434 [0.280, 0.674]
  - H2, uses of a core value at the class: 0.104 [0.031, 0.353] (core records: function 145, methods 622)
  - H2, uses of a core value at the method: 0.385 [0.254, 0.583] (core records: function 275, methods 549)
- **injection excluded (neither binds) — **decides** (cluster bootstrap)**; bound rows followed: officefloor 445, spring 905
  - H1, placements with no other place, at the class: half-way 0.497 [0.374, 0.639], rise 3.752 [2.099, 7.434] (a checkpoint: officefloor 0.459, spring 0.830)
  - the same at the method (reported under every rule): half-way 1.137 [0.747, 1.730], rise 2.282 [0.801, 6.503] (a checkpoint: officefloor 0.137, spring 0.113)
  - H4, later intrusion at the class: 0.434 [0.302, 0.644]
  - H4, later intrusion at the method: 0.471 [0.260, 0.825]
  - H2, uses of a core value at the class: 0.117 [0.021, 0.444] (core records: function 145, methods 381)
  - H2, uses of a core value at the method: 0.381 [0.219, 0.620] (core records: function 275, methods 512)

## Reported readings: choice, formation, review

- Choice, officefloor: 11 of 60 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 0.980, median distinct hosts 18.500
- Choice, spring: 3 of 60 checkpoints left no choice (every chain with the same bindings, on the same side of new or existing); median spread of bindings over chains 1.328, median distinct hosts 18.500
- Formation, lagged, officefloor: bindings now on the chain's mean bindings so far -0.159 [-0.708, 0.390] (predicted above 0 in the methods arm)
- Formation, lagged, spring: bindings now on the chain's mean bindings so far -0.013 [-0.257, 0.231] (predicted above 0 in the methods arm)
- Capture, officefloor: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.093 [-0.029, 0.215] (predicted above 0 in the methods arm)
- Capture, spring: share of the addition landing in existing hosts on the fields held by the chain's heaviest class 0.127 [0.029, 0.226] (predicted above 0 in the methods arm)
- Size or data, at the class (both arms pooled, no arm term, n = 939): later intrusion per value that stood by, size held fixed, 1.006 [0.994, 1.018] (predicted above 1); per log of size, with what stood by held fixed, 2.503 [2.306, 2.716]; size alone 2.560 [2.395, 2.737]; within arms, bystanders 1.005 [0.993, 1.017] and size 2.471 [2.276, 2.684]; Spearman's rho of size with what stood by: pooled 0.816, officefloor 0.304, spring 0.841
- Size or data, at the method (both arms pooled, no arm term, n = 1471): later intrusion per value that stood by, size held fixed, 0.964 [0.880, 1.056] (predicted above 1); per log of size, with what stood by held fixed, 2.268 [1.889, 2.724]; size alone 2.154 [1.890, 2.456]; within arms, bystanders 0.973 [0.889, 1.065] and size 2.143 [1.784, 2.573]; Spearman's rho of size with what stood by: pooled 0.732, officefloor 0.671, spring 0.759
- Formation, where it ends, officefloor: Spearman's rho of early bindings with the largest method's share -0.079 [-0.7142857142857143, 0.68] over 10 chains (predicted above 0 in the methods arm)
- Formation, where it ends, spring: Spearman's rho of early bindings with the largest method's share 0.663 [-0.05, 1.0] over 10 chains (predicted above 0 in the methods arm)
- Own lines followed, officefloor: 5491 placed, 0 lost track of (0.0%)
- Own lines followed, spring: 5173 placed, 0 lost track of (0.0%)

## Reported: where bound and unbound code lands

A rank is the place's standing among every candidate of its checkpoint (0.5: no regard to that size; near 1: the largest). Method ranks are over landings into existing methods, class ranks over landings into existing classes.

| Arm | Code | Landings | Existing method | New method | New class | Method: complexity | Method: data width | Class: complexity | Class: fields | Agreement (method) | Agreement (class) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| officefloor | bound | 495 | 0.719 | 0.273 | 0.008 | 0.627 (n 360) | 0.512 | 0.806 (n 489) | 0.597 | 0.354 | 0.346 |
| officefloor | unbound | 1915 | 0.116 | 0.319 | 0.566 | 0.510 (n 229) | 0.417 | 0.766 (n 822) | 0.687 | 0.304 | 0.643 |
| spring | bound | 1075 | 0.624 | 0.375 | 0.00093 | 0.671 (n 672) | 0.706 | 0.757 (n 1074) | 0.783 | 0.538 | 0.701 |
| spring | unbound | 1438 | 0.122 | 0.394 | 0.484 | 0.424 (n 176) | 0.913 | 0.849 (n 732) | 0.848 | -0.004 | 0.723 |

Unbound code entering a class that existed, function arm against methods arm, odds ratio: 0.716 [0.596, 0.859] (shares {'officefloor': 0.434464751958225, 'spring': 0.515994436717663}).

Agreement is Spearman's rho, over the places landed in, of the complexity rank with the data-width rank: whether the two kinds of size point to the same places.

## Reported: the literature's shape measures, each alone

Later intrusion per standard deviation of the measure (a flag: present against absent), with the problem, the bindings and what stood by held fixed. Method measures on intrusion at the method, class measures on intrusion at the class, one row per class a checkpoint's bound code went into (1318 rows), with the class's size held fixed and an intercept for the class (†: refitted without it). Read as H6 is: below 1.25 does not draw code in. A measure marked reversed is one where higher is better; its ratio is for the worse shape.

| Measure | Level | Source | n | Rate ratio (90% interval) | One-sided p | Against 1.25 |
|---|---|---|---|---|---|---|
| s4_cognitive | method | Campbell 2018, cognitive complexity | 939 | 0.673 [0.508, 0.877] | 0.000999 | below |
| c_gini † | class | concentration of the class's positions (Gini) | 1318 | 1.118 [1.038, 1.192] | 0.007 | below |
| m_cyclomatic | method | McCabe 1976 (CK) | 931 | 0.704 [0.568, 0.892] | 0.000999 | below |
| m_npath | method | Nejmeh 1988 (PMD) | 939 | 0.782 [0.675, 0.906] | 8.18e-08 | below |
| m_nesting | method | deepest nested block (CK) | 931 | 0.714 [0.621, 0.820] | 1.8e-11 | below |
| m_fanout | method | fan-out (CK) | 931 | 4.331 [3.618, 5.186] | 1 | above |
| m_halstead | method | Halstead 1977, volume | 939 | 3.260 [2.455, 4.329] | 1.000 | above |
| m_mi (reversed) | method | Maintainability Index | 931 | 2.873 [2.141, 3.856] | 1.000 | above |
| c_wmc | class | Chidamber and Kemerer 1994 (CK) | 1310 | 0.887 [0.686, 1.148] | 0.014 | below |
| c_lcom_star | class | lack of cohesion, normalised (CK) | 1310 | 1.033 [0.911, 1.238] | 0.041 | below |
| c_tcc (reversed) | class | Bieman and Kang 1995 (CK) | 1003 | 1.577 [1.360, 1.829] | 0.995 | above |
| c_cbo | class | Chidamber and Kemerer 1994 (CK) | 1310 | 1.758 [1.469, 2.105] | 0.999 | above |
| c_rfc † | class | Chidamber and Kemerer 1994 (CK) | 1310 | 2.084 [1.891, 2.296] | 1 | above |
| c_dit | class | Chidamber and Kemerer 1994 (CK) | 1310 | 1.087 [0.934, 1.265] | 0.065 | reaches above |
| c_fanout | class | fan-out (CK) | 1310 | 1.758 [1.469, 2.105] | 0.999 | above |
| c_imports † | class | import count (PMD) | 1318 | 1.146 [1.043, 1.259] | 0.065 | reaches above |
| c_halstead | class | Halstead 1977, volume | 1318 | 3.340 [2.012, 5.545] | 0.999 | above |
| c_mi (reversed) | class | Maintainability Index | 1310 | 1.338 [0.881, 2.033] | 0.606 | reaches above |
| c_god_class | class | Lanza and Marinescu 2006 (PMD) | 1318 | 0.867 [0.786, 0.956] | 4.4e-10 | below |
| c_data_class | class | Lanza and Marinescu 2006 (PMD) | 1318 | 1.103 [0.963, 1.264] | 0.065 | reaches above |
| c_duplicated | class | clone lines (jscpd) | 1318 | 0.728 [0.623, 0.850] | 5.23e-09 | below |

Left out by the variation rule (bound rows flagged or above zero, per arm): s1_long ({'officefloor': 1, 'spring': 133}), m_demeter ({'officefloor': 0, 'spring': 1}), m_duplicated ({'officefloor': 5, 'spring': 20}), c_demeter ({'officefloor': 0, 'spring': 3}).

## Reported: logic and organisation

What a checkpoint added, per checkpoint: its logic (the statements of method bodies), and the organisation that supplies the logic with its data: accessors and constructor wiring in bodies, declarations outside them (signatures, fields, class headers, annotations), and the wiring; with the state it handed along. Stated before any run was read: the logic is the same in both arms (the ratio inside 0.8 to 1.25), and the state handed along (the parameters of new called methods, the values callers pass new methods) is lower in the function arm (below 1) and flatter over the stream (the trend below 1). Declarations, wiring and the injected parameters of wired functions are reported as they fall.

| Part | officefloor, per checkpoint (thirds) | spring, per checkpoint (thirds) | Function arm / methods arm (90%) | Its trend over the stream (95%) |
|---|---|---|---|---|
| Logic (body positions) | 9.198 (8.055, 10.065, 9.477) | 8.694 (8.205, 9.010, 8.872) | 1.059 [1.001, 1.119] | 1.150 [0.999, 1.324] |
| Organisation in bodies (positions) | 0.876 (1.040, 0.950, 0.635) | 1.097 (1.195, 1.090, 1.005) | 0.795 [0.643, 0.982] | 0.600 [0.397, 0.908] |
| Declarations (lines outside bodies) | 9.652 (9.055, 9.795, 10.112) | 11.188 (11.980, 10.755, 10.821) | 0.866 [0.803, 0.934] | 1.287 [1.090, 1.520] |
| Wiring (lines) | 2.638 (3.550, 2.720, 1.629) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Organisation in all (bodies, declarations, wiring) | 13.166 (13.645, 13.465, 12.376) | 12.286 (13.175, 11.845, 11.826) | 1.063 [0.986, 1.145] | 0.965 [0.816, 1.140] |
| Imports (lines) | 6.032 (7.000, 6.000, 5.081) | 3.412 (3.610, 3.385, 3.236) | 1.772 [1.558, 2.015] | 0.683 [0.554, 0.840] |
| Where logic landed: methods that existed | 1.695 (0.875, 1.620, 2.604) | 2.111 (1.710, 2.195, 2.436) | 0.700 [0.638, 0.769] | 3.018 [2.079, 4.381] |
| Where logic landed: new called methods | 5.067 (3.455, 5.900, 5.858) | 6.583 (6.495, 6.815, 6.436) | 0.727 [0.669, 0.790] | 2.409 [1.858, 3.125] |
| Where logic landed: new wired functions | 2.436 (3.725, 2.545, 1.015) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Existing methods a checkpoint added logic to | 0.987 (0.520, 0.905, 1.543) | 1.425 (1.255, 1.350, 1.677) | 0.688 [0.608, 0.778] | 3.229 [2.038, 5.117] |
| New wired functions | 0.672 (0.980, 0.720, 0.310) | 0.000 (0.000, 0.000, 0.000) | – | – |
| New called methods with logic (not wired functions) | 2.171 (1.745, 2.390, 2.381) | 2.445 (2.455, 2.435, 2.446) | 0.888 [0.822, 0.958] | 1.604 [1.209, 2.128] |
| Handed along: parameters of new called methods | 2.214 (1.795, 2.485, 2.365) | 2.408 (2.530, 2.355, 2.338) | 0.919 [0.820, 1.030] | 1.694 [1.312, 2.186] |
| Declared: injected parameters of new wired functions | 1.268 (1.760, 1.220, 0.817) | 0.000 (0.000, 0.000, 0.000) | – | – |
| Parameters of all new methods (as first built) | 3.767 (3.825, 4.000, 3.472) | 2.854 (2.980, 2.795, 2.785) | 1.321 [1.217, 1.435] | 0.944 [0.695, 1.283] |
| Handed along: values callers pass new methods | 0.034 (0.015, 0.060, 0.025) | 0.148 (0.055, 0.170, 0.221) | 0.239 [0.133, 0.430] | 0.349 [0.043, 2.817] |
| Introduced: parameters and locals | 6.241 (6.230, 6.640, 5.848) | 5.508 (5.800, 5.475, 5.241) | 1.133 [1.053, 1.220] | 1.067 [0.792, 1.437] |
| Introduced: fields left in existing classes | 0.469 (0.315, 0.540, 0.553) | 0.976 (0.920, 1.030, 0.979) | 0.484 [0.414, 0.564] | 1.812 [1.098, 2.990] |

- Logic the same in both arms (two one-sided tests against 0.8 and 1.25): p 4.06e-07
- officefloor: organisation's share of logic and organisation together 0.589 (597 checkpoints)
- spring: organisation's share of logic and organisation together 0.586 (595 checkpoints)

## Reported: the instrument against the compiler

The instrument resolves names without a symbol solver. On a sample of each chain's checkpoints (every fifth and the last) the tree was given to javac, which does resolve them. Precision: of what the instrument read, the share the compiler confirms. Recall: of what the compiler read that could be followed, the share the instrument has. What the compiler itself could not resolve is counted apart and held against neither.

| Arm | Checkpoints (chains) | Calls: precision, recall | Calls leaving the class: precision, recall | Field reads: precision, recall | Bound names confirmed: method values, fields, class methods |
|---|---|---|---|---|---|
| officefloor | 120 (10) | 0.990, 0.986 (of 41000 and 36490) | 0.989, 0.984 (of 36147 and 31606) | 1.000, 0.970 (of 163 and 168) | 1.000 of 100, 1.000 of 74, 1.000 of 49 |
| spring | 120 (10) | 0.988, 0.982 (of 49380 and 44875) | 0.986, 0.979 (of 42377 and 37884) | 1.000, 0.992 (of 247 and 249) | 1.000 of 139, 1.000 of 212, 1.000 of 58 |

- The tripwire is not set off: every share of calls is at least 0.90 in each arm, and none differs between the arms by more than 0.05.
- officefloor: methods matched between the two 0.994, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.990, calls leaving the class 0.989; the instrument's calls the compiler left unresolved (unverified) 7; the compiler's calls to an application method's name it could not resolve 4569; its calls to a method with no body in the tree (an interface's) 4468; checkpoints read with the project's libraries on the classpath 120 of 120
- spring: methods matched between the two 0.995, hosts 1.000; strict precision (a call confirmed only on the compiler's class, its ancestors and descendants, not its siblings): calls 0.988, calls leaving the class 0.986; the instrument's calls the compiler left unresolved (unverified) 0; the compiler's calls to an application method's name it could not resolve 3096; its calls to a method with no body in the tree (an interface's) 4689; checkpoints read with the project's libraries on the classpath 120 of 120

## Provenance

Checkpoint intercept in the model: H3 yes, H4 yes, H2_class yes, H2_method yes, H4_intrusion_class yes, H4_intrusion_method yes, shape_joint yes, H5 yes.

Versions: {"R": "R version 4.5.2 (2025-10-31)", "glmmTMB": "1.1.14", "TMB": "1.9.19"}. Seed 20261116.

Registered files changed since `plan-v1` (amendments, PLAN.md §9): none.

| Arm | Run | Chain | Commit |
|---|---|---|---|
| officefloor | blind-202609160027 | 0 | `772487c8e44b` |
| officefloor | blind-202609160027 | 1 | `e87414b1615e` |
| officefloor | blind-202609160027 | 2 | `c60090aceef4` |
| officefloor | blind-202609160027 | 3 | `9c88810edf21` |
| officefloor | blind-202609160027 | 4 | `ca1af2c852be` |
| officefloor | blind-202609160027 | 5 | `1d3c6a17cf8a` |
| officefloor | blind-202609160027 | 6 | `a031371fdcfc` |
| officefloor | blind-202609160027 | 7 | `0f19a0f39508` |
| officefloor | blind-202609160027 | 8 | `4b509b06e70d` |
| officefloor | blind-202609160027 | 9 | `19d0286552c4` |
| spring | blind-202609160027 | 0 | `4b794ff4121e` |
| spring | blind-202609160027 | 1 | `5bed6327a025` |
| spring | blind-202609160027 | 2 | `bffbd18660a3` |
| spring | blind-202609160027 | 3 | `f1c700eb9565` |
| spring | blind-202609160027 | 4 | `528342ec55f7` |
| spring | blind-202609160027 | 5 | `8ca3652d4888` |
| spring | blind-202609160027 | 6 | `5837f291b565` |
| spring | blind-202609160027 | 7 | `d2051d87e3c9` |
| spring | blind-202609160027 | 8 | `9fa2934b57d4` |
| spring | blind-202609160027 | 9 | `7bfbe6be53f7` |
