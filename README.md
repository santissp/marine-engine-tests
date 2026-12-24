# Boat prototype tests

Which boat design would be worth testing again? A faster design isn't
necessarily better if it can't finish the course consistently.

The CSV has 4 simulated runs for each of 3 designs on a 10 m course. This is
practice data, not the original results from an engineering competition.

Run `python3 analyze.py`. Python calculates speed for finished runs, then
SQL compares the average speed, completion rate, and difference between the
fastest and slowest successful runs for each design.

B was the fastest but failed one test. C finished all four trials and was
quicker than A, so I'd test C next. Four runs are too few to know how reliable
any of the designs really are.
