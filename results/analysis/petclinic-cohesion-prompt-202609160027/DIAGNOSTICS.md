# Diagnostics: petclinic-cohesion-prompt-202609160027

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 1.39
  - java_files_at_end: 2196
  - largest_java_file_kb: 21.6
  - existing_files_gone_back_into: 253
  - busiest:
    - path: src/main/resources/officefloor/rest/api/owners.POST.yml
    - checkpoints: 296
  - share_gone_back_into_at_four_or_fewer: 0.719
  - three_busiest_share_of_returns: 0.411
- spring:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.768
  - java_files_at_end: 1284
  - largest_java_file_kb: 23.2
  - existing_files_gone_back_into: 177
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/model/Owner.java
    - checkpoints: 297
  - share_gone_back_into_at_four_or_fewer: 0.814
  - three_busiest_share_of_returns: 0.412
- gone_back_into_by_both:
  - file: Owner.java
  - officefloor: 208
  - spring: 297
  - file: OwnerMapper.java
  - officefloor: 223
  - spring: 142
  - file: OwnerRepository.java
  - officefloor: 16
  - spring: 65
  - file: JdbcOwnerRepositoryImpl.java
  - officefloor: 10
  - spring: 65
  - file: JpaOwnerRepositoryImpl.java
  - officefloor: 10
  - spring: 64

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 393
  - injected_parameters_each: 1.89
  - called_with_logic: 1175
  - their_parameters: 1,181
  - values_callers_pass: 20
  - classes: 160
  - most:
    - class: OwnerMapper
    - methods: 154
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 1357
  - their_parameters: 1,344
  - values_callers_pass: 88
  - classes: 202
  - most:
    - class: Owner
    - methods: 119

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 18.5
  - thirds: [6.59, 21.4, 27.5]
- spring:
  - all: 22.6
  - thirds: [8.99, 24.3, 34.5]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 640
  - with_an_injected_binding: 0
  - bound: 368
  - bound_without_injected: 368
  - bound_at_the_class: 142
  - bound_at_the_class_without_injected: 142
- spring:
  - runs_into_existing_methods: 792
  - with_an_injected_binding: 176
  - bound: 721
  - bound_without_injected: 712
  - bound_at_the_class: 341
  - bound_at_the_class_without_injected: 175

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 135
  - by_a_field_only: 63
  - by_a_call_only: 61
  - by_both: 11
  - bound_rows_new: 135
  - their_later_arrivals_at_the_method: 10
  - bound_rows_existing: 360
  - existing_later_arrivals_at_the_method: 155
  - values_new_ones_introduced: 271
  - later_arrivals_bound_to_those: 5
  - rows_with_an_arrival_bound_to_what_stood_by: 9
  - those_arrivals: 9
  - their_methods:
    - service: 6
    - householdId: 1
    - of: 1
- spring:
  - new_methods_bound_at_the_class: 403
  - by_a_field_only: 275
  - by_a_call_only: 59
  - by_both: 69
  - bound_rows_new: 403
  - their_later_arrivals_at_the_method: 38
  - bound_rows_existing: 672
  - existing_later_arrivals_at_the_method: 2,128
  - values_new_ones_introduced: 854
  - later_arrivals_bound_to_those: 17
  - rows_with_an_arrival_bound_to_what_stood_by: 107
  - those_arrivals: 279
  - their_methods:
    - addOwner: 81
    - createOwner: 14
    - generate: 5

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 326
  - domain_rows: 177
  - domain_thirds: [3.13, 3.05, 3.68]
  - other_thirds: [4.65, 7.93, 13.3]
  - flow_methods_thirds: [22, 25, 43.8]
- spring:
  - rows: 617
  - domain_rows: 408
  - domain_thirds: [6.12, 10.3, 13]
  - other_thirds: [1.25, 16.5, 17.1]
  - flow_methods_thirds: [30, 57.1, 77.9]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 2410
  - most_problems_in_one_method: 44
  - arrivals_at_the_method: 308
  - in_methods_holding_several: 308
  - new_methods:
    - bindings: 0.0917
    - arrivals_per_later_checkpoint: 0.0023
  - existing_methods:
    - bindings: 1.3
    - arrivals_per_later_checkpoint: 0.0143
  - arrivals:
    - class: 2,677
    - method: 308
    - lines: 473
  - arrivals_a_row:
    - class: 1.11
    - method: 0.128
    - lines: 0.196
  - bound_rows: 495
  - arrivals_a_bound_row:
    - class: 1.42
    - method: 0.333
- spring:
  - rows: 2513
  - most_problems_in_one_method: 137
  - arrivals_at_the_method: 2,360
  - in_methods_holding_several: 2,360
  - new_methods:
    - bindings: 0.317
    - arrivals_per_later_checkpoint: 0.00355
  - existing_methods:
    - bindings: 1.57
    - arrivals_per_later_checkpoint: 0.095
  - arrivals:
    - class: 10,996
    - method: 2,360
    - lines: 489
  - arrivals_a_row:
    - class: 4.38
    - method: 0.939
    - lines: 0.195
  - bound_rows: 1075
  - arrivals_a_bound_row:
    - class: 5.3
    - method: 2.01

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 640
  - bystanders: 1.2
  - without_constants: 0.984
  - thirds: [0.673, 1.34, 1.3]
  - thirds_without_constants: [0.527, 1.07, 1.09]
  - class_thirds: [0.291, 0.768, 0.598]
  - method_thirds: [0.382, 0.57, 0.7]
  - busiest_class:
    - place: OwnerMapper
    - runs: 216
    - first: 0
    - last: 0
  - busiest_method:
    - place: AuditOwnerCreated service
    - runs: 49
    - first: 0
    - last: 1
- spring:
  - runs: 792
  - bystanders: 8.07
  - without_constants: 7.31
  - thirds: [6.31, 8.53, 8.83]
  - thirds_without_constants: [5.99, 7.47, 8.04]
  - class_thirds: [4.77, 7, 7.68]
  - method_thirds: [1.54, 1.53, 1.16]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 327
    - first: 4
    - last: 15
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 245
    - first: 0
    - last: 4

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: OwnerMapper locality
  - rows: 22
  - size: 2.91
  - cognitive: 0.625
  - arrivals_per_100_later_checkpoints: 2.99
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 175
  - size: 21.7
  - cognitive: 4.46
  - arrivals_per_100_later_checkpoints: 26.1

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 3117
- classes: 199
- busiest: Owner
- busiest_rows: 945
- busiest_share_of_arrivals: 0.413
- busiest_gini_first: 0.37
- busiest_gini_last: 0.316
- gini_against_arrivals:
  - NormalizeOwnerTelephone: -0.0974
  - Owner: 0.398
  - OwnerMapper: 0.356
  - InvalidTelephoneException: -0.306
  - TelephoneNormalizer: -0.405
  - EnsureUniqueHousehold: 0.408
  - Households: 0.369
  - AssignCustomerCode: 0.0704
  - DuplicateIdentityException: 0
  - AssignPossibleDuplicate: -0.791
  - MembershipLevel: 0.159
  - CustomerCode: -0.423
  - OwnerTelephones: -0.358
  - AssignOwnerCustomerCode: 0.185
  - Locality: -0.104
  - OwnerHouseholds: 0.264
  - AssignOwnerPossibleDuplicate: 0.258
  - OwnerEmails: -0.669
  - OwnerCustomerCodes: 0.0945
  - HouseholdNormalizer: 0.477
  - FlagPossibleDuplicate: 0.745
  - CityRegion: 0.0481
  - Household: 0.63
  - E164Telephone: -0.98
  - OwnerTelephone: -0.949
  - JdbcOwnerRepositoryImpl: 0.104
  - JpaOwnerRepositoryImpl: 0.346
  - HouseholdKey: 0.423
  - MembershipLevels: -0.507
  - Postcodes: 0.889
  - Telephones: -0.408
  - ExceptionControllerAdvice: -0.358
  - OwnerRestControllerV1: -0.305
  - ClinicServiceImpl: 0.278
  - HouseholdDuplicateValidator: 0.0152
  - OwnerAuditLogger: -0.121
  - MembershipLevelCalculator: -0.707
  - LocalityResolver: -0.14
  - CustomerCodeGenerator: -0.259
  - HouseholdIdGenerator: 0.654
  - OwnerFieldsValidator: -0.172
  - OwnerAuditor: -0.552
  - Regions: -0.25
  - HouseholdMatcher: 0.821
  - CustomerCodeAssigner: -0.163
  - MembershipLevelEvaluator: 0.374

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.648
  - without: 0.111
  - rank_correlation: 0.61
- spring:
  - with_an_unbound_landing: 1.29
  - without: 0.431
  - rank_correlation: 0.604

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.288]
  - junction_share_injection_aware: [0.298, 0.381]
- spring:
  - junction_share: [0.329, 0.382]
  - junction_share_injection_aware: [0.329, 0.382]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 314
    - size_alone: 2.89 [2.37, 3.52]
    - size: 3.2 [2.55, 4]
    - bystanders: 0.961 [0.922, 1]
  - spring:
    - n: 625
    - size_alone: 2.4 [2.23, 2.59]
    - size: 2.16 [1.97, 2.36]
    - bystanders: 1.03 [1.01, 1.04]
- method:
  - officefloor:
    - n: 445
    - size_alone: 0.584 [0.365, 0.935]
    - size: 0.542 [0.311, 0.944]
    - bystanders: 1.1 [0.766, 1.57]
  - spring:
    - n: 1026
    - size_alone: 2.18 [1.91, 2.49]
    - size: 2.46 [2.03, 2.97]
    - bystanders: 0.923 [0.844, 1.01]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 6,881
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
