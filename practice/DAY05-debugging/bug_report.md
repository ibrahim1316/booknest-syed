# Bug Report: BookNest Debugging Drill

**Name:** Syed Ibrahim Khaliulla
**Date:** 09-12-2026
**Total time taken:** 2.3 Hours

| # | File : Line | Failing test / symptom | Root cause (in my own words) | What I changed | How I found it (where was my breakpoint? what did I watch?) | Time taken |
|---|---|---|---|---|---|---|
| 1 | library.py : 50  |(is_valid_isbn10()) isbn is showing invalid even though it is valid | the checksum should be divisible by 11 not by 10 | i changed 10 to 11  | Breakpoint was initially at the first executable statement of the function. | 5 min  |
| 2 | library.py : 59  | (late_fine()) actual output is 29 but it was giving 64  | changed the after week calculation  |i changed the after week calculation   |Breakpoint was initially placed at the start of function then i stepped into it and changed the calculation.  | 10 min |
| 3 | 	library.py : 60 (late_fine()) | fine is exceeding the maximum limit of 200 | instead of max we should use min | instead of max i used min | Breakpoint was initially placed at the start of function then i stepped into it and watched the fine value. | 10 min |
| 4 | library.py :  30,33  |(Member.__init__()) common list for both objects  | same array assigned to both objects.  | i removed the default assignment of array and assigned '[]' inside the constructor | initially my break point was in the first executable line of the test function. | 38 min. |
| 5 | library.py : 86 | (Library.borrow()) Not raising BookNotAvailableError | condition is strictly < 0  | i changed to <= 0| initially my break point was in the first executable line of the test function,from there i watched the values. | 14 min |
| 6 | library.py : 84 | (Library.borrow()) Not raising BookNotAvailableError  | condition is strictly > 3  | i changed to >= 3  | initially my break point was in the first executable line of the test function,from there i watched the values. | 9 min |
| 7 | library.py : 101 | (Library.return_book()) Output is != 0  | days_late calculation is reversed  | i changed the order i.e, "today-loan["due"] " | initially my break point was in the first executable line of the test function,from there i watched the values.   | 20 min |
| 8 | library.py :108  | (Library.search()) the book title was not matching  | book title is case sensitive  | i changed the title into case insensitive  | initially my break point was in the first executable line of the test function,from there i watched the values. | 20 min  |
| 9 | library.py : 128 | (Library.load()) copies are 5 should be 4  | at line 128 in library.py we should assign available_copies.  | i just changes the attribute from total_copies to available_copies  | initially my break point was in the first executable line of the test function.  | 10 min  |

## What I learned today
- Learned how to use breakpoints and step into to debug the code.
- Understood how to identify bugs by watching variable values during execution. 
- Learned the importance of checking conditions, calculations and object attributes carefully.
