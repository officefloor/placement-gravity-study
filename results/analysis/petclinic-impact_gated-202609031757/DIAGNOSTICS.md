# Diagnostics: petclinic-impact_gated-202609031757

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 1.01
  - java_files_at_end: 2030
  - largest_java_file_kb: 14.6
  - existing_files_gone_back_into: 227
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/mapper/OwnerMapper.java
    - checkpoints: 253
  - share_gone_back_into_at_four_or_fewer: 0.784
  - three_busiest_share_of_returns: 0.424
- spring:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.175
  - java_files_at_end: 1003
  - largest_java_file_kb: 69.6
  - existing_files_gone_back_into: 66
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/rest/controller/v1/OwnerRestControllerV1.java
    - checkpoints: 394
  - share_gone_back_into_at_four_or_fewer: 0.803
  - three_busiest_share_of_returns: 0.775
- gone_back_into_by_both:
  - file: OwnerMapper.java
  - officefloor: 253
  - spring: 180
  - file: Owner.java
  - officefloor: 167
  - spring: 223
  - file: OwnerCreatedEvent.java
  - officefloor: 12
  - spring: 8
  - file: TelephoneNormalizer.java
  - officefloor: 4
  - spring: 15
  - file: OwnerIdentity.java
  - officefloor: 15
  - spring: 2

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 303
  - injected_parameters_each: 2.02
  - called_with_logic: 807
  - their_parameters: 826
  - values_callers_pass: 26
  - classes: 155
  - most:
    - class: OwnerMapper
    - methods: 59
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 696
  - their_parameters: 744
  - values_callers_pass: 149
  - classes: 75
  - most:
    - class: OwnerRestControllerV1
    - methods: 268

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 13.8
  - thirds: [4.03, 15, 22.3]
- spring:
  - all: 21.3
  - thirds: [6.67, 21.7, 35.5]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 683
  - with_an_injected_binding: 2
  - bound: 351
  - bound_without_injected: 351
  - bound_at_the_class: 94
  - bound_at_the_class_without_injected: 92
- spring:
  - runs_into_existing_methods: 706
  - with_an_injected_binding: 100
  - bound: 662
  - bound_without_injected: 643
  - bound_at_the_class: 262
  - bound_at_the_class_without_injected: 180

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 66
  - by_a_field_only: 19
  - by_a_call_only: 41
  - by_both: 6
  - bound_rows_new: 66
  - their_later_arrivals_at_the_method: 4
  - bound_rows_existing: 333
  - existing_later_arrivals_at_the_method: 91
  - values_new_ones_introduced: 193
  - later_arrivals_bound_to_those: 3
  - rows_with_an_arrival_bound_to_what_stood_by: 12
  - those_arrivals: 13
  - their_methods:
    - service: 12
- spring:
  - new_methods_bound_at_the_class: 286
  - by_a_field_only: 136
  - by_a_call_only: 85
  - by_both: 65
  - bound_rows_new: 286
  - their_later_arrivals_at_the_method: 34
  - bound_rows_existing: 628
  - existing_later_arrivals_at_the_method: 2,405
  - values_new_ones_introduced: 825
  - later_arrivals_bound_to_those: 15
  - rows_with_an_arrival_bound_to_what_stood_by: 155
  - those_arrivals: 508
  - their_methods:
    - addOwner: 148
    - register: 2
    - updateOwner: 1

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 322
  - domain_rows: 125
  - domain_thirds: [11, 4.03, 6.21]
  - other_thirds: [4.98, 11.8, 11.6]
  - flow_methods_thirds: [30, 37.6, 42.6]
- spring:
  - rows: 596
  - domain_rows: 386
  - domain_thirds: [5.67, 8.07, 11.7]
  - other_thirds: [3.96, 12.3, 14.7]
  - flow_methods_thirds: [30, 53.8, 76.9]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 1895
  - most_problems_in_one_method: 58
  - arrivals_at_the_method: 296
  - in_methods_holding_several: 296
  - new_methods:
    - bindings: 0.0607
    - arrivals_per_later_checkpoint: 0.00315
  - existing_methods:
    - bindings: 1.01
    - arrivals_per_later_checkpoint: 0.0138
  - arrivals:
    - class: 1,046
    - method: 296
    - lines: 318
  - arrivals_a_row:
    - class: 0.552
    - method: 0.156
    - lines: 0.168
  - bound_rows: 399
  - arrivals_a_bound_row:
    - class: 0.82
    - method: 0.238
- spring:
  - rows: 1716
  - most_problems_in_one_method: 225
  - arrivals_at_the_method: 2,535
  - in_methods_holding_several: 2,535
  - new_methods:
    - bindings: 0.371
    - arrivals_per_later_checkpoint: 0.00235
  - existing_methods:
    - bindings: 1.69
    - arrivals_per_later_checkpoint: 0.141
  - arrivals:
    - class: 15,973
    - method: 2,535
    - lines: 125
  - arrivals_a_row:
    - class: 9.31
    - method: 1.48
    - lines: 0.0728
  - bound_rows: 914
  - arrivals_a_bound_row:
    - class: 12.6
    - method: 2.67

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 683
  - bystanders: 1.57
  - without_constants: 1.27
  - thirds: [1.79, 1.55, 1.49]
  - thirds_without_constants: [1.64, 1.26, 1.13]
  - class_thirds: [0.17, 0.322, 0.397]
  - method_thirds: [1.62, 1.23, 1.1]
  - busiest_class:
    - place: OwnerMapper
    - runs: 96
    - first: 0
    - last: 0
  - busiest_method:
    - place: AuditOwnerCreated service
    - runs: 63
    - first: 0
    - last: 1
- spring:
  - runs: 706
  - bystanders: 9.37
  - without_constants: 6.62
  - thirds: [6.57, 9.64, 11.2]
  - thirds_without_constants: [5.86, 7.18, 6.74]
  - class_thirds: [4.71, 7.61, 10]
  - method_thirds: [1.86, 2.03, 1.19]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 838
    - first: 4
    - last: 16
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 268
    - first: 0
    - last: 9

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: AuditOwnerCreated service
  - rows: 14
  - size: 5.93
  - cognitive: 0.196
  - arrivals_per_100_later_checkpoints: 2.99
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 221
  - size: 22.2
  - cognitive: 4.12
  - arrivals_per_100_later_checkpoints: 26.2

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 2636
- classes: 155
- busiest: Owner
- busiest_rows: 766
- busiest_share_of_arrivals: 0.118
- busiest_gini_first: 0.37
- busiest_gini_last: 0.545
- gini_against_arrivals:
  - ValidateOwnerFields: -0.741
  - Owner: 0.438
  - ApplyOwner: -0.0303
  - OwnerMapper: 0.24
  - AssignHouseholdId: -0.884
  - AssignCustomerCode: 0.145
  - AuditOwnerCreated: -0.27
  - OwnerTelephone: -0.392
  - OwnerIdentity: 0.351
  - OwnerRegion: -0.884
  - BuildOwner: 0.336
  - DuplicateIdentityException: -0.408
  - FlagPossibleDuplicate: -0.316
  - AssignHousehold: 0.0433
  - EnsureUniqueHousehold: 0.379
  - AssignPossibleDuplicate: 0.0236
  - AssignMembershipLevel: -0.34
  - HouseholdId: 0.566
  - RequireOwnerFields: -0.734
  - Locality: -0.714
  - JdbcOwnerRepositoryImpl: 0.1
  - Telephones: -0.333
  - TelephoneNormalizer: -0.18
  - CheckOwnerHouseholdUnique: 0.35
  - CheckOwnerTelephoneUnique: 0.139
  - MembershipLevel: 0.0897
  - RequireUniqueTelephone: -0.3
  - RequireUniqueHousehold: 0
  - EnsureUniqueOwnerHousehold: -0.304
  - Localities: -0.421
  - MembershipLevels: -0.0654
  - OwnerRestControllerV1: -0.228
  - ClinicServiceImpl: 0.57
  - ExceptionControllerAdvice: 0.11
  - LocalityResolver: -0.272
  - EmailNormalizer: -0.302
  - CityRegionResolver: -0.818
  - HouseholdResolver: 0.509
  - OwnerRegistrar: 1
  - OwnerDerivations: -0.276
  - IdentityKeyResolver: 0.25

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.78
  - without: 0.148
  - rank_correlation: 0.598
- spring:
  - with_an_unbound_landing: 0.959
  - without: 0.294
  - rank_correlation: 0.558

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.282]
  - junction_share_injection_aware: [0.298, 0.427]
- spring:
  - junction_share: [0.329, 0.376]
  - junction_share_injection_aware: [0.329, 0.376]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 285
    - size_alone: 1.9 [1.51, 2.4]
    - size: 1.71 [1.34, 2.19]
    - bystanders: 1.2 [1.04, 1.38]
  - spring:
    - n: 576
    - size_alone: 1.81 [1.71, 1.91]
    - size: 2.58 [2.37, 2.83]
    - bystanders: 0.987 [0.975, 1]
- method:
  - officefloor:
    - n: 343
    - size_alone: 1.14 [0.761, 1.7]
    - size: 1.09 [0.679, 1.75]
    - bystanders: 1.04 [0.836, 1.29]
  - spring:
    - n: 859
    - size_alone: 3.4 [2.92, 3.95]
    - size: 4.66 [3.8, 5.72]
    - bystanders: 0.863 [0.813, 0.915]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 4,976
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
