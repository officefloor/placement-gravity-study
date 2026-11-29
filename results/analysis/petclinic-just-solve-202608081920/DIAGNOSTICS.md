# Diagnostics: petclinic-just-solve-202608081920

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 120
  - new_java_files_per_checkpoint: 0.867
  - java_files_at_end: 383
  - largest_java_file_kb: 13.5
  - existing_files_gone_back_into: 74
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/mapper/OwnerMapper.java
    - checkpoints: 56
  - share_gone_back_into_at_four_or_fewer: 0.905
  - three_busiest_share_of_returns: 0.487
- spring:
  - checkpoints: 120
  - new_java_files_per_checkpoint: 0.1
  - java_files_at_end: 186
  - largest_java_file_kb: 55
  - existing_files_gone_back_into: 10
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/rest/controller/v1/OwnerRestControllerV1.java
    - checkpoints: 89
  - share_gone_back_into_at_four_or_fewer: 0.6
  - three_busiest_share_of_returns: 0.909
- gone_back_into_by_both:
  - file: OwnerMapper.java
  - officefloor: 56
  - spring: 53
  - file: Owner.java
  - officefloor: 37
  - spring: 28
  - file: OwnerCreatedEvent.java
  - officefloor: 2
  - spring: 2
  - file: OwnerIdentity.java
  - officefloor: 2
  - spring: 2

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 66
  - injected_parameters_each: 1.94
  - called_with_logic: 137
  - their_parameters: 151
  - values_callers_pass: 3
  - classes: 54
  - most:
    - class: OwnerMapper
    - methods: 33
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 131
  - their_parameters: 160
  - values_callers_pass: 40
  - classes: 15
  - most:
    - class: OwnerRestControllerV1
    - methods: 65

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 16.6
  - thirds: [5.62, 18.4, 25.7]
- spring:
  - all: 23.6
  - thirds: [6.42, 22.4, 41.9]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 131
  - with_an_injected_binding: 0
  - bound: 77
  - bound_without_injected: 77
  - bound_at_the_class: 21
  - bound_at_the_class_without_injected: 21
- spring:
  - runs_into_existing_methods: 191
  - with_an_injected_binding: 31
  - bound: 162
  - bound_without_injected: 158
  - bound_at_the_class: 49
  - bound_at_the_class_without_injected: 31

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 12
  - by_a_field_only: 5
  - by_a_call_only: 4
  - by_both: 3
  - bound_rows_new: 12
  - their_later_arrivals_at_the_method: 0
  - bound_rows_existing: 73
  - existing_later_arrivals_at_the_method: 20
  - values_new_ones_introduced: 35
  - later_arrivals_bound_to_those: 0
  - rows_with_an_arrival_bound_to_what_stood_by: 1
  - those_arrivals: 1
  - their_methods:
    - service: 1
- spring:
  - new_methods_bound_at_the_class: 41
  - by_a_field_only: 15
  - by_a_call_only: 16
  - by_both: 10
  - bound_rows_new: 41
  - their_later_arrivals_at_the_method: 1
  - bound_rows_existing: 128
  - existing_later_arrivals_at_the_method: 1,275
  - values_new_ones_introduced: 147
  - later_arrivals_bound_to_those: 0
  - rows_with_an_arrival_bound_to_what_stood_by: 61
  - those_arrivals: 351
  - their_methods:
    - addOwner: 60
    - handleMethodArgumentNotValidException: 1

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 69
  - domain_rows: 16
  - domain_thirds: [16, 0, 3.12]
  - other_thirds: [3.56, 11.7, 13.7]
  - flow_methods_thirds: [32.9, 44, 61.8]
- spring:
  - rows: 126
  - domain_rows: 81
  - domain_thirds: [4.24, 3, 6.76]
  - other_thirds: [2.9, 9.54, 9.91]
  - flow_methods_thirds: [27.4, 39.5, 55.2]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 364
  - most_problems_in_one_method: 12
  - arrivals_at_the_method: 66
  - in_methods_holding_several: 66
  - new_methods:
    - bindings: 0.069
    - arrivals_per_later_checkpoint: 0.00386
  - existing_methods:
    - bindings: 1.21
    - arrivals_per_later_checkpoint: 0.0158
  - arrivals:
    - class: 358
    - method: 66
    - lines: 58
  - arrivals_a_row:
    - class: 0.984
    - method: 0.181
    - lines: 0.159
  - bound_rows: 85
  - arrivals_a_bound_row:
    - class: 0.929
    - method: 0.235
- spring:
  - rows: 314
  - most_problems_in_one_method: 77
  - arrivals_at_the_method: 1,314
  - in_methods_holding_several: 1,314
  - new_methods:
    - bindings: 0.32
    - arrivals_per_later_checkpoint: 0.00303
  - existing_methods:
    - bindings: 2.29
    - arrivals_per_later_checkpoint: 0.396
  - arrivals:
    - class: 3,075
    - method: 1,314
    - lines: 129
  - arrivals_a_row:
    - class: 9.79
    - method: 4.18
    - lines: 0.411
  - bound_rows: 169
  - arrivals_a_bound_row:
    - class: 12.8
    - method: 7.55

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 131
  - bystanders: 2.05
  - without_constants: 1.63
  - thirds: [2, 1.39, 2.51]
  - thirds_without_constants: [1.86, 1, 1.97]
  - class_thirds: [0.136, 0.386, 1.15]
  - method_thirds: [1.86, 1, 1.35]
  - busiest_class:
    - place: OwnerMapper
    - runs: 54
    - first: 0
    - last: 4
  - busiest_method:
    - place: AuditOwnerCreated service
    - runs: 12
    - first: 0
    - last: 0
- spring:
  - runs: 191
  - bystanders: 13.7
  - without_constants: 9.75
  - thirds: [8.26, 13.1, 17]
  - thirds_without_constants: [7.34, 10.4, 10.7]
  - class_thirds: [4.24, 6.27, 10.3]
  - method_thirds: [4.02, 6.83, 6.73]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 243
    - first: 4
    - last: 15
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 126
    - first: 0
    - last: 10

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: OwnerMapper locality
  - rows: 6
  - size: 9.5
  - cognitive: 2.57
  - arrivals_per_100_later_checkpoints: 3.23
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 74
  - size: 51.9
  - cognitive: 21.9
  - arrivals_per_100_later_checkpoints: 55.7

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 522
- classes: 45
- busiest: OwnerRestControllerV1
- busiest_rows: 164
- busiest_share_of_arrivals: 0.832
- busiest_gini_first: 0.204
- busiest_gini_last: 0.467
- gini_against_arrivals:
  - Owner: 0.0203
  - OwnerMapper: 0.395
  - NormalizeOwnerTelephone: -0.5
  - AssignOwnerCustomerCode: 0.667
  - AuditOwnerCreated: -0.325
  - AssignCustomerCode: -0.2
  - AssignMembershipLevel: -0.913
  - ExceptionControllerAdvice: -0.845
  - OwnerRestControllerV1: -0.521
  - OwnerLocality: -0.883

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.722
  - without: 0.179
  - rank_correlation: 0.61
- spring:
  - with_an_unbound_landing: 0.652
  - without: 0.204
  - rank_correlation: 0.483

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.254]
  - junction_share_injection_aware: [0.298, 0.381]
- spring:
  - junction_share: [0.329, 0.421]
  - junction_share_injection_aware: [0.329, 0.421]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 64
    - size_alone: 2.28 [1.32, 3.95]
    - size: 2.93 [1.98, 4.34]
    - bystanders: 0.484 [0.298, 0.784]
  - spring:
    - n: 119
    - size_alone: 1.46 [1.25, 1.72]
    - size: 1.96 [1.54, 2.48]
    - bystanders: 0.935 [0.897, 0.975]
- method:
  - officefloor:
    - n: 76
    - size_alone: 0.654 [0.243, 1.76]
    - size: 0.505 [0.163, 1.57]
    - bystanders: 1.25 [0.798, 1.96]
  - spring:
    - n: 158
    - size_alone: 3.58 [2.88, 4.45]
    - size: 3.73 [2.83, 4.92]
    - bystanders: 0.992 [0.961, 1.02]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 1,544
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
