# Diagnostics: petclinic-just-solve-202608011310

Every figure PLAN.md quotes that REPORT.md does not print, made by the report from the tables of the measuring and the analysis (PLAN.md 9 row 112). They describe and enter no verdict. Each section says where the plan quotes it; figures §6 recorded on an earlier `MEASURE_VERSION` may differ from these.

## files

§2 H4 and §6 (22 November 2026): the files a chain went back into. Per arm: new Java files a checkpoint; Java files at the head and the largest; the existing files gone back into (Java and wiring), the busiest and the checkpoints that changed it, the share gone back into at four checkpoints or fewer, and the share of the returns the three busiest took; the files both arms went back into most, by name.

- officefloor:
  - checkpoints: 200
  - new_java_files_per_checkpoint: 0.935
  - java_files_at_end: 1687
  - largest_java_file_kb: 9.79
  - existing_files_gone_back_into: 23
  - busiest:
    - path: src/main/resources/officefloor/rest/api/owners.POST.yml
    - checkpoints: 115
  - share_gone_back_into_at_four_or_fewer: 0.522
  - three_busiest_share_of_returns: 0.661
- spring:
  - checkpoints: 200
  - new_java_files_per_checkpoint: 0.06
  - java_files_at_end: 882
  - largest_java_file_kb: 25.8
  - existing_files_gone_back_into: 9
  - busiest:
    - path: src/main/java/org/springframework/samples/petclinic/rest/controller/v1/OwnerRestControllerV1.java
    - checkpoints: 137
  - share_gone_back_into_at_four_or_fewer: 0.333
  - three_busiest_share_of_returns: 0.865
- gone_back_into_by_both:
  - file: Owner.java
  - officefloor: 75
  - spring: 87
  - file: OwnerMapper.java
  - officefloor: 28
  - spring: 17
  - file: DuplicateOwnerException.java
  - officefloor: 8
  - spring: 8

## new_methods

§6 (22 November 2026): the new methods a chain wrote. Per arm: wired functions (a method the OfficeFloor wiring declares) and their injected parameters each; new methods that are not wired functions and hold logic (not plain organisation, §4.9): how many, their parameters, the values their callers pass them, the classes they are in and the class holding most.

- officefloor:
  - wired_functions: 144
  - injected_parameters_each: 1.92
  - called_with_logic: 126
  - their_parameters: 145
  - values_callers_pass: 3
  - classes: 46
  - most:
    - class: EnsureOwnerUnique
    - methods: 9
- spring:
  - wired_functions: 0
  - injected_parameters_each: –
  - called_with_logic: 188
  - their_parameters: 182
  - values_callers_pass: 47
  - classes: 12
  - most:
    - class: OwnerRestControllerV1
    - methods: 110

## trodden_thirds

§6 (22 November 2026): H4's well-trodden count a checkpoint over the thirds of the stream.

- officefloor:
  - all: 5.51
  - thirds: [1.64, 4.07, 11.7]
- spring:
  - all: 8.55
  - thirds: [1.9, 8.46, 16.4]

## injected_runs

§6 (16 November 2026): runs of added code into methods that existed, and how many bindings an injected dependency accounts for. Per arm: the runs; those bound to an injected dependency; the runs bound at all and bound at the class, counting injected dependencies and not.

- officefloor:
  - runs_into_existing_methods: 101
  - with_an_injected_binding: 0
  - bound: 56
  - bound_without_injected: 56
  - bound_at_the_class: 3
  - bound_at_the_class_without_injected: 3
- spring:
  - runs_into_existing_methods: 225
  - with_an_injected_binding: 47
  - bound: 213
  - bound_without_injected: 206
  - bound_at_the_class: 71
  - bound_at_the_class_without_injected: 26

## bound_new_methods

§6 (19 November 2026): new methods bound to their class. Per arm: by how (a field only, a call to another of the class's methods only, both); and, in H2's rows, the bound rows of new and of existing methods, their later arrivals at the method, the values the new ones introduced and later arrivals bound to those; the rows with an arrival bound to what stood by at the method, and the methods they are in.

- officefloor:
  - new_methods_bound_at_the_class: 1
  - by_a_field_only: 0
  - by_a_call_only: 1
  - by_both: 0
  - bound_rows_new: 1
  - their_later_arrivals_at_the_method: 0
  - bound_rows_existing: 52
  - existing_later_arrivals_at_the_method: 30
  - values_new_ones_introduced: 3
  - later_arrivals_bound_to_those: 0
  - rows_with_an_arrival_bound_to_what_stood_by: 0
  - those_arrivals: 0
  - their_methods:
- spring:
  - new_methods_bound_at_the_class: 113
  - by_a_field_only: 74
  - by_a_call_only: 14
  - by_both: 25
  - bound_rows_new: 113
  - their_later_arrivals_at_the_method: 30
  - bound_rows_existing: 197
  - existing_later_arrivals_at_the_method: 808
  - values_new_ones_introduced: 385
  - later_arrivals_bound_to_those: 29
  - rows_with_an_arrival_bound_to_what_stood_by: 2
  - those_arrivals: 10
  - their_methods:
    - addOwner: 2

## alternatives_thirds

§6 (19 November 2026): the alternatives at the method over the thirds of the stream, for the rows bound to a value named after a class of the system (a domain type: ``owner`` for ``Owner``) and the rest; and the methods on a host's control flow over the thirds.

- officefloor:
  - rows: 55
  - domain_rows: 10
  - domain_thirds: [–, 10.4, –]
  - other_thirds: [7.7, 4.33, 3.23]
  - flow_methods_thirds: [23.6, 28, 34.5]
- spring:
  - rows: 202
  - domain_rows: 175
  - domain_thirds: [7.71, 9.02, 10.2]
  - other_thirds: [3.25, 2.82, –]
  - flow_methods_thirds: [25.1, 30.6, 42.1]

## change_size

§6 (20 November 2026): a forced unit is a larger change. Per arm (on a history, per author group): the positions and methods of a unit with a placement forced at the class (no other class holding what it was bound to) and of one without; and the existing classes it went into, forced and not, among the units at or below the median number of methods and above it.

- (no data)

## problem_hosts

§4.4, §5 and §6 (16 and 17 November 2026): the problem-and-host rows. Per arm: the rows; the most problems one method received; the later arrivals at the method in all and in methods holding several problems; bindings and later arrivals a later checkpoint in new and in existing methods; later arrivals at the class, the method and on the problem's own lines, in all and a row; the bound rows and their later arrivals a bound row.

- officefloor:
  - rows: 485
  - most_problems_in_one_method: 17
  - arrivals_at_the_method: 80
  - in_methods_holding_several: 80
  - new_methods:
    - bindings: 0.00248
    - arrivals_per_later_checkpoint: 0.00918
  - existing_methods:
    - bindings: 0.926
    - arrivals_per_later_checkpoint: 0.0532
  - arrivals:
    - class: 135
    - method: 80
    - lines: 87
  - arrivals_a_row:
    - class: 0.278
    - method: 0.165
    - lines: 0.179
  - bound_rows: 53
  - arrivals_a_bound_row:
    - class: 0.792
    - method: 0.566
- spring:
  - rows: 557
  - most_problems_in_one_method: 114
  - arrivals_at_the_method: 920
  - in_methods_holding_several: 920
  - new_methods:
    - bindings: 0.397
    - arrivals_per_later_checkpoint: 0.0126
  - existing_methods:
    - bindings: 1.37
    - arrivals_per_later_checkpoint: 0.425
  - arrivals:
    - class: 2,267
    - method: 920
    - lines: 121
  - arrivals_a_row:
    - class: 4.07
    - method: 1.65
    - lines: 0.217
  - bound_rows: 310
  - arrivals_a_bound_row:
    - class: 6.11
    - method: 2.7

## bystanders

§6 (17 November 2026): what stood by runs into methods that existed. Per arm: the bystanders a run, and without constants, overall and over the thirds; at the class and at the method over the thirds; and in the class and the method that received most runs, at their first and last.

- officefloor:
  - runs: 101
  - bystanders: 1.57
  - without_constants: 1.57
  - thirds: [1.11, 1.9, 2.47]
  - thirds_without_constants: [1.11, 1.9, 2.47]
  - class_thirds: [0, 0.233, 0]
  - method_thirds: [1.11, 1.67, 2.47]
  - busiest_class:
    - place: EnsureOwnerUnique
    - runs: 41
    - first: 0
    - last: 0
  - busiest_method:
    - place: EnsureOwnerUnique service
    - runs: 28
    - first: 0
    - last: 4
- spring:
  - runs: 225
  - bystanders: 6.02
  - without_constants: 5.53
  - thirds: [4.38, 5.85, 8.4]
  - thirds_without_constants: [4.38, 5.77, 6.74]
  - class_thirds: [3.66, 4.43, 5.85]
  - method_thirds: [0.72, 1.42, 2.55]
  - busiest_class:
    - place: OwnerRestControllerV1
    - runs: 275
    - first: 4
    - last: 7
  - busiest_method:
    - place: OwnerRestControllerV1 addOwner
    - runs: 126
    - first: 2
    - last: 3

## busiest_method

§6 (18 November 2026): the method that received most bound problems. Per arm: its rows, its mean size, its mean cognitive complexity and its later arrivals at the method a hundred later checkpoints.

- officefloor:
  - method: BuildOwner service
  - rows: 9
  - size: 5
  - cognitive: 0.5
  - arrivals_per_100_later_checkpoints: 0
- spring:
  - method: OwnerRestControllerV1 addOwner
  - rows: 108
  - size: 15.8
  - cognitive: 3.34
  - arrivals_per_100_later_checkpoints: 80.8

## class_rows

§6 (21 November 2026): H6's class rows. The class-and-checkpoint rows with a class shape, the rows of the busiest class, its share of the later arrivals at the class, its Gini at its first and last row, and within each class of five rows or more the rank correlation of its Gini with its later arrivals a later checkpoint.

- rows: 801
- classes: 24
- busiest: Owner
- busiest_rows: 320
- busiest_share_of_arrivals: 0.0149
- busiest_gini_first: 0.37
- busiest_gini_last: 0.268
- gini_against_arrivals:
  - RejectDuplicateOwner: 0.183
  - Owner: 0.271
  - EnsureOwnerUnique: -0.112
  - OwnerMapper: 0.353
  - CheckDuplicateOwner: 0.744
  - OwnerRestControllerV1: 0.33
  - ClinicServiceImpl: -0.156
  - ExceptionControllerAdvice: 0.5

## fields_and_landings

§6 (19 November 2026): fields added to classes that existed, a checkpoint, where the checkpoint put unbound code into an existing class and where it did not; and the rank correlation, over checkpoints, of the fields added with those unbound landings.

- officefloor:
  - with_an_unbound_landing: 0.686
  - without: 0
  - rank_correlation: 0.86
- spring:
  - with_an_unbound_landing: 0.671
  - without: 0.259
  - rank_correlation: 0.665

## junctions

§6 (16 November 2026): the junctions' share of cognitive complexity at the first and the last checkpoint, as conventionally read and injection-aware (PILOT.md).

- officefloor:
  - junction_share: [0.218, 0.189]
  - junction_share_injection_aware: [0.298, 0.325]
- spring:
  - junction_share: [0.329, 0.314]
  - junction_share_injection_aware: [0.329, 0.314]

## size_or_data_by_arm

§6 (17 November 2026): size or data within each arm alone (from the analysis's estimates).

- class:
  - officefloor:
    - n: 49
    - size_alone: 0.808 [0.268, 2.43]
    - size: 1.51 [0.295, 7.72]
    - bystanders: 0.124 [1.97e-136, 77,971,427,556,023,497,734,071,321,890,181,435,268,793,486,290,024,412,787,591,580,377,420,944,875,608,642,214,694,814,443,813,533,524,144,074,980,540,376,215,383,801,581,273,088]
  - spring:
    - n: 187
    - size_alone: 2.39 [1.64, 3.5]
    - size: 2.34 [1.59, 3.44]
    - bystanders: 1.07 [1.02, 1.11]
- method:
  - officefloor:
    - n: 50
    - size_alone: 0.76 [0.21, 2.74]
    - size: 0.6 [0.144, 2.5]
    - bystanders: 1.26 [0.7, 2.27]
  - spring:
    - n: 289
    - size_alone: 2.95 [2.43, 3.57]
    - size: 2.23 [1.72, 2.89]
    - bystanders: 1.32 [1.07, 1.63]

## timing

§5 and §6: how long the analysis took on this analysis, and one model fit by the size of the data on this machine (step 02, ``results/timing.json``).

- step4:
  - seconds: 1,540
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
