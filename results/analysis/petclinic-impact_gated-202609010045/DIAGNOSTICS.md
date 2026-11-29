# Diagnostics: petclinic-impact_gated-202609010045

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.935
  - java_files_at_end: 2054
  - largest_java_file_kb: 9.79
  - existing_files_gone_back_into: 127
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/mapper/OwnerMapper.java
    - checkpoints: 206
  - share_gone_back_into_at_four_or_fewer: 0.795
  - three_busiest_share_of_returns: 0.481
- spring:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.547
  - java_files_at_end: 1185
  - largest_java_file_kb: 14.3
  - existing_files_gone_back_into: 137
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/mapper/OwnerMapper.java
    - checkpoints: 248
  - share_gone_back_into_at_four_or_fewer: 0.883
  - three_busiest_share_of_returns: 0.627
- gone_back_into_by_both:
  - file: OwnerMapper.java
  - officefloor: 206
  - spring: 248
  - file: Owner.java
  - officefloor: 118
  - spring: 158
  - file: IdentityKey.java
  - officefloor: 16
  - spring: 9
  - file: MembershipLevel.java
  - officefloor: 13
  - spring: 7
  - file: Person.java
  - officefloor: 4
  - spring: 10

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 277
  - injected_parameters_each: 1.95
  - called_with_logic: 698
  - their_parameters: 677
  - values_callers_pass: 10
  - classes: 133
  - most:
    - class: FiscalYear
    - methods: 33
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 1069
  - their_parameters: 1,342
  - values_callers_pass: 34
  - classes: 230
  - most:
    - class: Owner
    - methods: 43

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 9.5
  - thirds: [3.43, 10.6, 14.5]
- spring:
  - all: 10.8
  - thirds: [3.4, 12.1, 17]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 531
  - with_an_injected_binding: 2
  - bound: 332
  - bound_without_injected: 332
  - bound_at_the_class: 78
  - bound_at_the_class_without_injected: 77
- spring:
  - runs_into_existing_methods: 485
  - with_an_injected_binding: 79
  - bound: 453
  - bound_without_injected: 446
  - bound_at_the_class: 201
  - bound_at_the_class_without_injected: 123

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 11
  - by_a_field_only: 5
  - by_a_call_only: 6
  - by_both: 0
  - bound_rows_new: 11
  - their_later_arrivals_at_the_method: 2
  - bound_rows_existing: 319
  - existing_later_arrivals_at_the_method: 317
  - values_new_ones_introduced: 18
  - later_arrivals_bound_to_those: 2
  - rows_with_an_arrival_bound_to_what_stood_by: 39
  - those_arrivals: 93
  - their_methods:
    - service: 37
    - applyGold: 2
- spring:
  - new_methods_bound_at_the_class: 59
  - by_a_field_only: 21
  - by_a_call_only: 35
  - by_both: 3
  - bound_rows_new: 59
  - their_later_arrivals_at_the_method: 4
  - bound_rows_existing: 429
  - existing_later_arrivals_at_the_method: 1,030
  - values_new_ones_introduced: 170
  - later_arrivals_bound_to_those: 4
  - rows_with_an_arrival_bound_to_what_stood_by: 67
  - those_arrivals: 200
  - their_methods:
    - addOwner: 60
    - getOwner: 2
    - validate: 2

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 313
  - domain_rows: 129
  - domain_thirds: [6.58, 3.03, 11.2]
  - other_thirds: [1.31, 3.63, 5.3]
  - flow_methods_thirds: [25, 31.2, 48.5]
- spring:
  - rows: 422
  - domain_rows: 321
  - domain_thirds: [3.11, 4.43, 7.63]
  - other_thirds: [1.59, 4.19, 4.37]
  - flow_methods_thirds: [19.9, 28.1, 35.8]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 1518
  - most_problems_in_one_method: 52
  - arrivals_at_the_method: 467
  - in_methods_holding_several: 467
  - new_methods:
    - bindings: 0.0134
    - arrivals_per_later_checkpoint: 0.00265
  - existing_methods:
    - bindings: 1.11
    - arrivals_per_later_checkpoint: 0.0422
  - arrivals:
    - class: 617
    - method: 467
    - lines: 211
  - arrivals_a_row:
    - class: 0.406
    - method: 0.308
    - lines: 0.139
  - bound_rows: 330
  - arrivals_a_bound_row:
    - class: 1.11
    - method: 0.967
- spring:
  - rows: 1580
  - most_problems_in_one_method: 128
  - arrivals_at_the_method: 1,134
  - in_methods_holding_several: 1,134
  - new_methods:
    - bindings: 0.0654
    - arrivals_per_later_checkpoint: 0.00311
  - existing_methods:
    - bindings: 2
    - arrivals_per_later_checkpoint: 0.0995
  - arrivals:
    - class: 2,110
    - method: 1,134
    - lines: 193
  - arrivals_a_row:
    - class: 1.34
    - method: 0.718
    - lines: 0.122
  - bound_rows: 488
  - arrivals_a_bound_row:
    - class: 2.91
    - method: 2.12

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 531
  - bystanders: 1.54
  - without_constants: 1.43
  - thirds: [1.58, 1.7, 1.44]
  - thirds_without_constants: [1.42, 1.62, 1.32]
  - class_thirds: [0.155, 0.133, 0.129]
  - method_thirds: [1.42, 1.56, 1.31]
  - busiest_class:
    - place: RespondWithOwner
    - runs: 67
    - first: 0
    - last: 0
  - busiest_method:
    - place: RespondWithOwner service
    - runs: 64
    - first: 2
    - last: 2
- spring:
  - runs: 485
  - bystanders: 3.35
  - without_constants: 3.2
  - thirds: [4.69, 3.63, 2.51]
  - thirds_without_constants: [4.39, 3.52, 2.41]
  - class_thirds: [3.14, 2.1, 1.54]
  - method_thirds: [1.55, 1.53, 0.965]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 172
    - first: 3
    - last: 4
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 153
    - first: 2
    - last: 4

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: RespondWithOwner service
  - rows: 49
  - size: 8.78
  - cognitive: 0.406
  - arrivals_per_100_later_checkpoints: 19.7
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 126
  - size: 16.4
  - cognitive: 2.41
  - arrivals_per_100_later_checkpoints: 22.1

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 1683
- classes: 176
- busiest: Owner
- busiest_rows: 532
- busiest_share_of_arrivals: 0.183
- busiest_gini_first: 0.37
- busiest_gini_last: 0.324
- gini_against_arrivals:
  - Owner: 0.349
  - BuildOwner: -0.125
  - OwnerMapper: 0.0742
  - AssignOwnerCustomerCode: -0.687
  - RespondWithOwner: 0.145
  - Locality: -0.121
  - AuditOwnerCreated: -0.297
  - IdentityKey: -0.0865
  - PossibleDuplicate: 0
  - AssignCustomerCode: -0.325
  - FlagPossibleDuplicate: 0.165
  - OwnerMembershipLevel: -0.877
  - EnsureUniqueIdentity: 0.22
  - MembershipTier: 0.187
  - MembershipLevel: 0.497
  - RequireUniqueHousehold: 0.495
  - CheckUniqueIdentity: -0.2
  - ExceptionControllerAdvice: 0.248
  - OwnerRestControllerV1: -0.211
  - Households: -0.249
  - Localities: 0.232
  - OwnerAuditListener: 0.302
  - ClinicServiceImpl: 0.425
  - IdentityKeys: -0.417
  - PossibleDuplicates: -0.49
  - OwnerUniqueHouseholdAdvice: 0.591
  - OwnerCustomerCodeAdvice: 0.344
  - OwnerIdentityKey: -1
  - OwnerPossibleDuplicateAdvice: 0.791
  - OwnerFieldsValidationAdvice: -0.424
  - OwnerHouseholdDuplicateAdvice: 0.884
  - OwnerCreatedEvent: 0.0874
  - CustomerCode: -0.669
  - OwnerNamesakeCountAdvice: -0.438
  - OwnerAuditPolicy: -0.443
  - OwnerLocalityPolicy: -0.341
  - OwnerMembershipLevelPolicy: 0.867
  - OwnerFieldsValidator: 0.106
  - CustomerCodes: -0.674
  - HouseholdMatcher: 0.22

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.535
  - without: 0.0682
  - rank_correlation: 0.587
- spring:
  - with_an_unbound_landing: 0.738
  - without: 0.0501
  - rank_correlation: 0.756

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.286]
  - junction_share_injection_aware: [0.298, 0.365]
- spring:
  - junction_share: [0.329, 0.322]
  - junction_share_injection_aware: [0.329, 0.322]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 280
    - size_alone: 1.69 [1.2, 2.37]
    - size: 1.7 [1.22, 2.38]
    - bystanders: 0.541 [0.305, 0.96]
  - spring:
    - n: 384
    - size_alone: 1.65 [1.46, 1.87]
    - size: 1.67 [1.43, 1.95]
    - bystanders: 0.942 [0.893, 0.994]
- method:
  - officefloor:
    - n: 289
    - size_alone: 2.46 [1.68, 3.59]
    - size: 2 [1.24, 3.22]
    - bystanders: 1.14 [0.973, 1.33]
  - spring:
    - n: 442
    - size_alone: 2.63 [2.23, 3.1]
    - size: 2.74 [2.07, 3.63]
    - bystanders: 0.868 [0.731, 1.03]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 3,611
  - refits: 1000
- fits:
  - date: 2026-11-27T22:21:51Z
  - cores: 16
  - glmmTMB: 1.1.14
  - fits:
    - rows: 1800
    - seconds: 3.05
    - rows: 15000
    - seconds: 14.2
    - rows: 30000
    - seconds: 31.9
    - rows: 200000
    - seconds: 225
    - rows: 1000000
    - seconds: 1,760
