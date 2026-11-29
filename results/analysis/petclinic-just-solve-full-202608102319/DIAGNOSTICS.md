# Diagnostics: petclinic-just-solve-full-202608102319

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.987
  - java_files_at_end: 1996
  - largest_java_file_kb: 26.2
  - existing_files_gone_back_into: 176
  - busiest:
    - path: src/main/resources/officefloor/rest/api/owners.POST.yml
    - checkpoints: 246
  - share_gone_back_into_at_four_or_fewer: 0.756
  - three_busiest_share_of_returns: 0.479
- spring:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.138
  - java_files_at_end: 950
  - largest_java_file_kb: 56.8
  - existing_files_gone_back_into: 28
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/rest/controller/v1/OwnerRestControllerV1.java
    - checkpoints: 410
  - share_gone_back_into_at_four_or_fewer: 0.786
  - three_busiest_share_of_returns: 0.862
- gone_back_into_by_both:
  - file: Owner.java
  - officefloor: 201
  - spring: 236
  - file: OwnerMapper.java
  - officefloor: 226
  - spring: 198
  - file: Localities.java
  - officefloor: 9
  - spring: 9
  - file: DuplicateHouseholdException.java
  - officefloor: 9
  - spring: 3
  - file: DuplicateTelephoneException.java
  - officefloor: 8
  - spring: 1

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 329
  - injected_parameters_each: 1.98
  - called_with_logic: 701
  - their_parameters: 697
  - values_callers_pass: 34
  - classes: 135
  - most:
    - class: OwnerMapper
    - methods: 48
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 650
  - their_parameters: 749
  - values_callers_pass: 123
  - classes: 41
  - most:
    - class: OwnerRestControllerV1
    - methods: 276

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 14.8
  - thirds: [4.79, 15.7, 23.9]
- spring:
  - all: 23.2
  - thirds: [7.23, 23.5, 38.9]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 604
  - with_an_injected_binding: 0
  - bound: 314
  - bound_without_injected: 314
  - bound_at_the_class: 103
  - bound_at_the_class_without_injected: 103
- spring:
  - runs_into_existing_methods: 732
  - with_an_injected_binding: 120
  - bound: 670
  - bound_without_injected: 654
  - bound_at_the_class: 264
  - bound_at_the_class_without_injected: 177

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 47
  - by_a_field_only: 22
  - by_a_call_only: 23
  - by_both: 2
  - bound_rows_new: 47
  - their_later_arrivals_at_the_method: 4
  - bound_rows_existing: 294
  - existing_later_arrivals_at_the_method: 96
  - values_new_ones_introduced: 82
  - later_arrivals_bound_to_those: 2
  - rows_with_an_arrival_bound_to_what_stood_by: 9
  - those_arrivals: 10
  - their_methods:
    - service: 9
- spring:
  - new_methods_bound_at_the_class: 280
  - by_a_field_only: 133
  - by_a_call_only: 92
  - by_both: 55
  - bound_rows_new: 280
  - their_later_arrivals_at_the_method: 58
  - bound_rows_existing: 577
  - existing_later_arrivals_at_the_method: 4,422
  - values_new_ones_introduced: 967
  - later_arrivals_bound_to_those: 39
  - rows_with_an_arrival_bound_to_what_stood_by: 198
  - those_arrivals: 938
  - their_methods:
    - addOwner: 185
    - rejectDuplicateIdentity: 5
    - rejectDuplicateHousehold: 3

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 278
  - domain_rows: 74
  - domain_thirds: [10.5, 1.07, 3.78]
  - other_thirds: [4.31, 11.2, 14.1]
  - flow_methods_thirds: [32.2, 44.6, 56]
- spring:
  - rows: 568
  - domain_rows: 352
  - domain_thirds: [4.74, 5.83, 7.72]
  - other_thirds: [3.06, 12.4, 15.3]
  - flow_methods_thirds: [27.5, 49.6, 65.1]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 1879
  - most_problems_in_one_method: 50
  - arrivals_at_the_method: 269
  - in_methods_holding_several: 269
  - new_methods:
    - bindings: 0.0442
    - arrivals_per_later_checkpoint: 0.0027
  - existing_methods:
    - bindings: 1.08
    - arrivals_per_later_checkpoint: 0.0146
  - arrivals:
    - class: 1,229
    - method: 269
    - lines: 331
  - arrivals_a_row:
    - class: 0.654
    - method: 0.143
    - lines: 0.176
  - bound_rows: 341
  - arrivals_a_bound_row:
    - class: 0.997
    - method: 0.293
- spring:
  - rows: 1678
  - most_problems_in_one_method: 316
  - arrivals_at_the_method: 4,643
  - in_methods_holding_several: 4,643
  - new_methods:
    - bindings: 0.355
    - arrivals_per_later_checkpoint: 0.00317
  - existing_methods:
    - bindings: 1.99
    - arrivals_per_later_checkpoint: 0.267
  - arrivals:
    - class: 16,045
    - method: 4,643
    - lines: 339
  - arrivals_a_row:
    - class: 9.56
    - method: 2.77
    - lines: 0.202
  - bound_rows: 857
  - arrivals_a_bound_row:
    - class: 12.8
    - method: 5.23

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 604
  - bystanders: 1.94
  - without_constants: 1.7
  - thirds: [1.73, 2.31, 1.85]
  - thirds_without_constants: [1.56, 2.01, 1.6]
  - class_thirds: [0.208, 1.09, 0.604]
  - method_thirds: [1.52, 1.22, 1.24]
  - busiest_class:
    - place: ValidateOwnerFields
    - runs: 84
    - first: 0
    - last: 4
  - busiest_method:
    - place: AssignCustomerCode service
    - runs: 52
    - first: 0
    - last: 3
- spring:
  - runs: 732
  - bystanders: 13.3
  - without_constants: 8.26
  - thirds: [6.87, 12.8, 18.6]
  - thirds_without_constants: [5.75, 8.28, 10.2]
  - class_thirds: [4.56, 8.52, 13.3]
  - method_thirds: [2.3, 4.31, 5.23]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 974
    - first: 4
    - last: 22
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 439
    - first: 0
    - last: 6

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: ValidateOwnerFields service
  - rows: 17
  - size: 19.8
  - cognitive: 6.56
  - arrivals_per_100_later_checkpoints: 3.22
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 308
  - size: 36.8
  - cognitive: 10.2
  - arrivals_per_100_later_checkpoints: 43.8

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 2561
- classes: 120
- busiest: Owner
- busiest_rows: 808
- busiest_share_of_arrivals: 0.133
- busiest_gini_first: 0.37
- busiest_gini_last: 0.533
- gini_against_arrivals:
  - ValidateOwnerFields: -0.314
  - Owner: 0.632
  - CheckOwnerTelephoneUnique: 0.159
  - AssignHouseholdId: -0.0514
  - OwnerMapper: 0.0884
  - AssignCustomerCode: -0.156
  - AuditOwnerCreated: -0.132
  - AssignPossibleDuplicate: -0.254
  - CheckHouseholdUnique: 0.587
  - RespondWithOwnerCreated: -0.371
  - NormalizeOwnerTelephone: -0.645
  - AssignHousehold: 0.134
  - Locality: -0.49
  - CheckPossibleDuplicate: -0.304
  - Membership: 0.0128
  - EnsureUniqueHousehold: 0.178
  - EnsureUniqueTelephone: 0.407
  - OwnerIdentity: 0.146
  - JdbcOwnerRepositoryImpl: 0.509
  - Localities: -0.599
  - AssignMembershipLevel: -0.5
  - MembershipLevels: -0.719
  - MembershipLevel: -0.649
  - ExceptionControllerAdvice: 0.276
  - OwnerRestControllerV1: -0.567
  - ClinicServiceImpl: -0.37
  - Memberships: 0

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.703
  - without: 0.123
  - rank_correlation: 0.62
- spring:
  - with_an_unbound_landing: 0.977
  - without: 0.347
  - rank_correlation: 0.52

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.424]
  - junction_share_injection_aware: [0.298, 0.532]
- spring:
  - junction_share: [0.329, 0.363]
  - junction_share_injection_aware: [0.329, 0.363]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 257
    - size_alone: 1.5 [1.19, 1.9]
    - size: 1.53 [1.16, 2.01]
    - bystanders: 0.994 [0.948, 1.04]
  - spring:
    - n: 530
    - size_alone: 2.33 [2.08, 2.6]
    - size: 2.4 [2.12, 2.71]
    - bystanders: 0.987 [0.974, 1]
- method:
  - officefloor:
    - n: 296
    - size_alone: 1.45 [0.956, 2.2]
    - size: 0.98 [0.639, 1.5]
    - bystanders: 1.12 [0.939, 1.33]
  - spring:
    - n: 797
    - size_alone: 4.34 [3.65, 5.16]
    - size: 5.13 [4.16, 6.32]
    - bystanders: 0.948 [0.914, 0.984]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 4,740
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
