# Diagnostics: petclinic-reviewed-202609290948

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 1.09
  - java_files_at_end: 2018
  - largest_java_file_kb: 32.5
  - existing_files_gone_back_into: 229
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/model/Owner.java
    - checkpoints: 261
  - share_gone_back_into_at_four_or_fewer: 0.716
  - three_busiest_share_of_returns: 0.4
- spring:
  - checkpoints: 600
  - new_java_files_per_checkpoint: 0.263
  - java_files_at_end: 1012
  - largest_java_file_kb: 60.2
  - existing_files_gone_back_into: 58
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/model/Owner.java
    - checkpoints: 278
  - share_gone_back_into_at_four_or_fewer: 0.759
  - three_busiest_share_of_returns: 0.622
- gone_back_into_by_both:
  - file: Owner.java
  - officefloor: 261
  - spring: 278
  - file: OwnerMapper.java
  - officefloor: 164
  - spring: 242
  - file: OwnerCreatedEvent.java
  - officefloor: 18
  - spring: 8
  - file: DuplicateHouseholdException.java
  - officefloor: 11
  - spring: 6
  - file: DuplicateIdentityException.java
  - officefloor: 9
  - spring: 7

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 355
  - injected_parameters_each: 1.97
  - called_with_logic: 779
  - their_parameters: 746
  - values_callers_pass: 21
  - classes: 139
  - most:
    - class: Owner
    - methods: 88
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 891
  - their_parameters: 970
  - values_callers_pass: 160
  - classes: 76
  - most:
    - class: OwnerMapper
    - methods: 171

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 17.8
  - thirds: [5.33, 20.6, 27.6]
- spring:
  - all: 25.8
  - thirds: [7.47, 26.1, 43.9]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 703
  - with_an_injected_binding: 1
  - bound: 376
  - bound_without_injected: 376
  - bound_at_the_class: 112
  - bound_at_the_class_without_injected: 112
- spring:
  - runs_into_existing_methods: 836
  - with_an_injected_binding: 166
  - bound: 763
  - bound_without_injected: 744
  - bound_at_the_class: 305
  - bound_at_the_class_without_injected: 155

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 120
  - by_a_field_only: 60
  - by_a_call_only: 52
  - by_both: 8
  - bound_rows_new: 120
  - their_later_arrivals_at_the_method: 18
  - bound_rows_existing: 358
  - existing_later_arrivals_at_the_method: 123
  - values_new_ones_introduced: 272
  - later_arrivals_bound_to_those: 6
  - rows_with_an_arrival_bound_to_what_stood_by: 10
  - those_arrivals: 16
  - their_methods:
    - service: 9
    - of: 1
- spring:
  - new_methods_bound_at_the_class: 336
  - by_a_field_only: 180
  - by_a_call_only: 105
  - by_both: 51
  - bound_rows_new: 336
  - their_later_arrivals_at_the_method: 81
  - bound_rows_existing: 693
  - existing_later_arrivals_at_the_method: 2,930
  - values_new_ones_introduced: 1,079
  - later_arrivals_bound_to_those: 62
  - rows_with_an_arrival_bound_to_what_stood_by: 83
  - those_arrivals: 268
  - their_methods:
    - addOwner: 62
    - saveOwner: 6
    - createOwner: 5

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 323
  - domain_rows: 88
  - domain_thirds: [11.6, 1.89, 3.61]
  - other_thirds: [4.65, 11.1, 14.4]
  - flow_methods_thirds: [25.9, 36.2, 46.6]
- spring:
  - rows: 664
  - domain_rows: 422
  - domain_thirds: [7.2, 7.62, 12.7]
  - other_thirds: [3.87, 11.2, 15.1]
  - flow_methods_thirds: [31.5, 44.8, 66.7]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 2116
  - most_problems_in_one_method: 50
  - arrivals_at_the_method: 339
  - in_methods_holding_several: 339
  - new_methods:
    - bindings: 0.101
    - arrivals_per_later_checkpoint: 0.00322
  - existing_methods:
    - bindings: 0.972
    - arrivals_per_later_checkpoint: 0.0143
  - arrivals:
    - class: 3,311
    - method: 339
    - lines: 430
  - arrivals_a_row:
    - class: 1.56
    - method: 0.16
    - lines: 0.203
  - bound_rows: 478
  - arrivals_a_bound_row:
    - class: 1.89
    - method: 0.295
- spring:
  - rows: 1961
  - most_problems_in_one_method: 176
  - arrivals_at_the_method: 3,160
  - in_methods_holding_several: 3,160
  - new_methods:
    - bindings: 0.368
    - arrivals_per_later_checkpoint: 0.00463
  - existing_methods:
    - bindings: 1.83
    - arrivals_per_later_checkpoint: 0.157
  - arrivals:
    - class: 15,847
    - method: 3,160
    - lines: 548
  - arrivals_a_row:
    - class: 8.08
    - method: 1.61
    - lines: 0.279
  - bound_rows: 1029
  - arrivals_a_bound_row:
    - class: 9.52
    - method: 2.93

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 703
  - bystanders: 3.02
  - without_constants: 2.61
  - thirds: [1.43, 2.93, 3.72]
  - thirds_without_constants: [1.34, 2.58, 3.14]
  - class_thirds: [0.17, 1.65, 2.65]
  - method_thirds: [1.26, 1.28, 1.06]
  - busiest_class:
    - place: Owner
    - runs: 172
    - first: 4
    - last: 28
  - busiest_method:
    - place: AuditOwnerCreated service
    - runs: 52
    - first: 0
    - last: 1
- spring:
  - runs: 836
  - bystanders: 9.08
  - without_constants: 6.59
  - thirds: [5.79, 8.44, 11.5]
  - thirds_without_constants: [5.19, 5.86, 7.97]
  - class_thirds: [4.34, 6.75, 9.54]
  - method_thirds: [1.45, 1.69, 1.94]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 470
    - first: 4
    - last: 11
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 227
    - first: 0
    - last: 11

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: BuildOwner service
  - rows: 15
  - size: 6.6
  - cognitive: 0.962
  - arrivals_per_100_later_checkpoints: 4.23
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 170
  - size: 23.5
  - cognitive: 3.95
  - arrivals_per_100_later_checkpoints: 35.6

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 3041
- classes: 157
- busiest: Owner
- busiest_rows: 1109
- busiest_share_of_arrivals: 0.377
- busiest_gini_first: 0.37
- busiest_gini_last: 0.286
- gini_against_arrivals:
  - NormalizeOwnerTelephone: 0.425
  - Owner: 0.526
  - InvalidTelephoneException: -0.447
  - TelephoneNormalizer: -0.437
  - HouseholdKey: -0.316
  - AssignOwnerCustomerCode: -0.571
  - OwnerMapper: 0.0771
  - Localities: -0.459
  - AssignHousehold: 0.131
  - CustomerCode: -0.886
  - AuditOwnerCreated: -0.155
  - OwnerHousehold: 0.191
  - OwnerTelephones: -0.361
  - AssignCustomerCode: -0.0511
  - BuildOwner: 0.429
  - CityRegions: -0.0589
  - AssignOwnerHousehold: 0
  - AssignMembershipLevel: 0.129
  - OwnerIdentity: 0
  - ValidateOwner: 0.465
  - CheckOwnerCityCapacity: -0.395
  - ValidateOwnerFields: -0.256
  - OwnerTelephone: -0.416
  - OwnerRegion: -0.0434
  - OwnerEmail: -0.577
  - AssignOwnerMembershipLevel: -0.111
  - MembershipLevel: -0.577
  - Regions: -0.757
  - ValidateNewOwner: -0.569
  - FlagPossibleDuplicate: -0.0872
  - ValidateUniqueHousehold: 0.387
  - Households: -0.426
  - ExceptionControllerAdvice: 0.465
  - OwnerRestControllerV1: 0.0924
  - ClinicServiceImpl: 0.302
  - E164Telephone: -0.503
  - Region: -0.699
  - JdbcOwnerRepositoryImpl: 0.1
  - LocalityResolver: -0.25

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.765
  - without: 0.151
  - rank_correlation: 0.602
- spring:
  - with_an_unbound_landing: 0.839
  - without: 0.273
  - rank_correlation: 0.574

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.353]
  - junction_share_injection_aware: [0.298, 0.456]
- spring:
  - junction_share: [0.329, 0.344]
  - junction_share_injection_aware: [0.329, 0.344]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 311
    - size_alone: 2.31 [1.94, 2.76]
    - size: 2.48 [1.92, 3.21]
    - bystanders: 0.987 [0.954, 1.02]
  - spring:
    - n: 640
    - size_alone: 2.09 [1.89, 2.32]
    - size: 2.07 [1.83, 2.35]
    - bystanders: 1 [0.986, 1.02]
- method:
  - officefloor:
    - n: 424
    - size_alone: 1.29 [0.968, 1.71]
    - size: 1.06 [0.761, 1.47]
    - bystanders: 1.21 [1.02, 1.44]
  - spring:
    - n: 973
    - size_alone: 2.42 [2.09, 2.8]
    - size: 2.26 [1.87, 2.74]
    - bystanders: 1.04 [0.964, 1.12]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 6,943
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
