# Native disk-counting experiments (revision 1.7)

Requires Linux, GCC with signed 128-bit integer support, C++17, Boost headers and pthreads. The recorded environment was an AMD EPYC 9V74 virtual CPU with five logical CPUs visible. The code is restricted to exact centered disk geometry.

Compile with `g++ -O3 -std=c++17 -pthread native_parallel.cpp -o native_parallel`. Run `./native_parallel` to validate radii 0–1000. In a fresh directory, run the following to produce a new timing CSV (do not overwrite the archived records):

```sh
{ echo radius,trial,method,seconds,count; for r in 1000000 10000000 100000000 1000000000; do ./native_parallel "$r" 10 || exit 1; done; } > repeat_parallel.csv
```

Method IDs: 0 hull one thread; 1 certificate one thread; 2 certificate four threads; 3 hull four threads. Each configuration includes one warm-up and ten measured runs. The PRNG seed is 20261201 and order is shuffled within each round. Timing includes setup of per-call workers, joins, and final summation, not compilation, process startup, CSV writing or checking returned counts. All methods must agree before a run is recorded. The serial and four-thread hull implementations are adaptations of Har-Peled's approach, not original-author code.

The preliminary three-method harness is `native.cpp`, with `native_results.csv` archived. It uses method IDs 0 hull serial, 1 certificate serial, 2 certificate four threads. The initial four-way large-radius run at 10^10 did not complete within the execution limit and produced no verified measurement. The empty file is preserved. The reduced-scale certificate (`native_precision.cpp`) and a separate wide hull (`wide_hull_check.cpp`) were compiled with the same flags. Run `./native_precision` for its 1001 checks and `./native_precision 10000000000` for the exploratory count; `./wide_hull_check` independently computes the hull count for that radius. These are single timed observations, not matched performance comparisons. Their raw CSV records are headerless, with radius, variant/thread count, seconds, exact count. Use decimal strings or arbitrary-precision integers to parse large counts.

Record processor, operating system, compiler, clock/power conditions, thread affinity and raw rows. Independent replication means another investigator compiles and runs these sources and reviews the proof. This has not yet occurred. The historical laptop archive is not included here; see the manuscript. No public repository was changed.
