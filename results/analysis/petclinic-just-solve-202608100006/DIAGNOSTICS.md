# Diagnostics: petclinic-just-solve-202608100006

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 540
  - new_java_files_per_checkpoint: 1.06
  - java_files_at_end: 1833
  - largest_java_file_kb: 13
  - existing_files_gone_back_into: 196
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/mapper/OwnerMapper.java
    - checkpoints: 216
  - share_gone_back_into_at_four_or_fewer: 0.709
  - three_busiest_share_of_returns: 0.413
- spring:
  - checkpoints: 540
  - new_java_files_per_checkpoint: 0.172
  - java_files_at_end: 866
  - largest_java_file_kb: 57.5
  - existing_files_gone_back_into: 25
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/rest/controller/v1/OwnerRestControllerV1.java
    - checkpoints: 375
  - share_gone_back_into_at_four_or_fewer: 0.72
  - three_busiest_share_of_returns: 0.846
- gone_back_into_by_both:
  - file: OwnerMapper.java
  - officefloor: 216
  - spring: 211
  - file: Owner.java
  - officefloor: 155
  - spring: 180
  - file: OwnerCreatedEvent.java
  - officefloor: 17
  - spring: 4
  - file: InvalidTelephoneException.java
  - officefloor: 9
  - spring: 4
  - file: DuplicateHouseholdException.java
  - officefloor: 7
  - spring: 4

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 293
  - injected_parameters_each: 1.99
  - called_with_logic: 717
  - their_parameters: 744
  - values_callers_pass: 20
  - classes: 154
  - most:
    - class: FiscalYear
    - methods: 34
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 642
  - their_parameters: 752
  - values_callers_pass: 141
  - classes: 46
  - most:
    - class: OwnerRestControllerV1
    - methods: 285

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 13.8
  - thirds: [4.66, 14, 22.7]
- spring:
  - all: 23.4
  - thirds: [7.49, 23.5, 39]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 631
  - with_an_injected_binding: 1
  - bound: 298
  - bound_without_injected: 297
  - bound_at_the_class: 101
  - bound_at_the_class_without_injected: 100
- spring:
  - runs_into_existing_methods: 749
  - with_an_injected_binding: 109
  - bound: 664
  - bound_without_injected: 645
  - bound_at_the_class: 239
  - bound_at_the_class_without_injected: 162

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 54
  - by_a_field_only: 16
  - by_a_call_only: 30
  - by_both: 8
  - bound_rows_new: 54
  - their_later_arrivals_at_the_method: 4
  - bound_rows_existing: 284
  - existing_later_arrivals_at_the_method: 94
  - values_new_ones_introduced: 143
  - later_arrivals_bound_to_those: 3
  - rows_with_an_arrival_bound_to_what_stood_by: 12
  - those_arrivals: 16
  - their_methods:
    - service: 10
    - of: 2
- spring:
  - new_methods_bound_at_the_class: 249
  - by_a_field_only: 104
  - by_a_call_only: 71
  - by_both: 74
  - bound_rows_new: 249
  - their_later_arrivals_at_the_method: 51
  - bound_rows_existing: 571
  - existing_later_arrivals_at_the_method: 3,809
  - values_new_ones_introduced: 910
  - later_arrivals_bound_to_those: 32
  - rows_with_an_arrival_bound_to_what_stood_by: 179
  - those_arrivals: 625
  - their_methods:
    - addOwner: 164
    - handleMethodArgumentNotValidException: 4
    - applyHousehold: 3

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 269
  - domain_rows: 89
  - domain_thirds: [12, 6.82, 7.41]
  - other_thirds: [4.2, 10.6, 13.4]
  - flow_methods_thirds: [31, 40.9, 51.5]
- spring:
  - rows: 552
  - domain_rows: 332
  - domain_thirds: [5.07, 6.44, 9.4]
  - other_thirds: [2.54, 10.2, 12]
  - flow_methods_thirds: [27.5, 45.9, 59.4]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 1834
  - most_problems_in_one_method: 45
  - arrivals_at_the_method: 268
  - in_methods_holding_several: 268
  - new_methods:
    - bindings: 0.053
    - arrivals_per_later_checkpoint: 0.00251
  - existing_methods:
    - bindings: 0.998
    - arrivals_per_later_checkpoint: 0.0162
  - arrivals:
    - class: 799
    - method: 268
    - lines: 332
  - arrivals_a_row:
    - class: 0.436
    - method: 0.146
    - lines: 0.181
  - bound_rows: 338
  - arrivals_a_bound_row:
    - class: 0.571
    - method: 0.29
- spring:
  - rows: 1611
  - most_problems_in_one_method: 279
  - arrivals_at_the_method: 4,048
  - in_methods_holding_several: 4,048
  - new_methods:
    - bindings: 0.352
    - arrivals_per_later_checkpoint: 0.00391
  - existing_methods:
    - bindings: 1.89
    - arrivals_per_later_checkpoint: 0.252
  - arrivals:
    - class: 14,787
    - method: 4,048
    - lines: 325
  - arrivals_a_row:
    - class: 9.18
    - method: 2.51
    - lines: 0.202
  - bound_rows: 820
  - arrivals_a_bound_row:
    - class: 12.5
    - method: 4.71

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 631
  - bystanders: 1.82
  - without_constants: 1.59
  - thirds: [1.62, 1.79, 1.9]
  - thirds_without_constants: [1.55, 1.58, 1.6]
  - class_thirds: [0.139, 0.381, 0.537]
  - method_thirds: [1.48, 1.41, 1.36]
  - busiest_class:
    - place: MembershipLevel
    - runs: 54
    - first: 0
    - last: 6
  - busiest_method:
    - place: AssignCustomerCode service
    - runs: 41
    - first: 0
    - last: 3
- spring:
  - runs: 749
  - bystanders: 11.4
  - without_constants: 6.69
  - thirds: [6.59, 10.9, 14.5]
  - thirds_without_constants: [5.51, 6.63, 7.45]
  - class_thirds: [4.61, 7.75, 11]
  - method_thirds: [1.99, 3.19, 3.49]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 955
    - first: 4
    - last: 15
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 377
    - first: 0
    - last: 12

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: OwnerCreatedEvent toJson
  - rows: 16
  - size: 2.56
  - cognitive: 0
  - arrivals_per_100_later_checkpoints: 0
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 271
  - size: 33.7
  - cognitive: 8.29
  - arrivals_per_100_later_checkpoints: 42.4

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 2408
- classes: 130
- busiest: OwnerRestControllerV1
- busiest_rows: 676
- busiest_share_of_arrivals: 0.75
- busiest_gini_first: 0.204
- busiest_gini_last: 0.48
- gini_against_arrivals:
  - ValidateOwnerFields: -0.0132
  - Owner: 0.462
  - AssignHousehold: -0.188
  - AssignCustomerCode: 0.254
  - AuditOwnerCreated: -0.243
  - Locality: -0.541
  - AssignPossibleDuplicate: -0.0913
  - MembershipLevel: -0.284
  - OwnerMapper: 0.274
  - AssignOwnerHousehold: -0.271
  - TelephoneE164: -0.333
  - FlagPossibleDuplicate: -0.275
  - ValidateOwner: 0.646
  - Localities: -0.737
  - MembershipLevels: 0.108
  - AssignHouseholdId: 0.177
  - RequireOwnerFields: 0.558
  - OwnerIdentity: -0.0936
  - CheckUniqueOwnerHousehold: -0.775
  - OwnerIdentityKey: -0.0382
  - CityRegion: -0.607
  - LocalityResolver: -0.806
  - Household: 0.465
  - OwnerLocality: -0.338
  - ExceptionControllerAdvice: -0.232
  - OwnerRestControllerV1: -0.255
  - LocalityLookup: -0.679
  - LocalityDeriver: 0

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.758
  - without: 0.132
  - rank_correlation: 0.59
- spring:
  - with_an_unbound_landing: 0.846
  - without: 0.315
  - rank_correlation: 0.528

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.359]
  - junction_share_injection_aware: [0.298, 0.381]
- spring:
  - junction_share: [0.329, 0.321]
  - junction_share_injection_aware: [0.329, 0.321]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 241
    - size_alone: 1.23 [0.926, 1.62]
    - size: 1.32 [0.969, 1.81]
    - bystanders: 0.951 [0.862, 1.05]
  - spring:
    - n: 523
    - size_alone: 1.71 [1.53, 1.91]
    - size: 2.27 [1.99, 2.58]
    - bystanders: 0.933 [0.917, 0.95]
- method:
  - officefloor:
    - n: 290
    - size_alone: 1.25 [0.812, 1.92]
    - size: 0.991 [0.59, 1.67]
    - bystanders: 1.18 [0.96, 1.44]
  - spring:
    - n: 763
    - size_alone: 4.38 [3.64, 5.26]
    - size: 5.27 [4.26, 6.52]
    - bystanders: 0.93 [0.894, 0.967]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 4,946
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
