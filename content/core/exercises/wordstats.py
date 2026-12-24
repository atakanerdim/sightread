"""A command-line word statistics tool.

Specification
-------------
1. compute_stats(text: str, top: int = 3) -> dict
   Words are found by splitting text on whitespace; each word is lowercased
   and punctuation (string.punctuation) is stripped from both ends; words
   that become empty are dropped. Return a dict with exactly these keys:
     "lines":  number of lines (use str.splitlines; "" has 0 lines)
     "words":  number of words
     "unique": number of distinct words
     "top":    list of (word, count) tuples for the `top` most frequent
               words, highest count first, ties broken alphabetically.
               If there are fewer distinct words than `top`, return them all.

   compute_stats("The cat. The hat!
A cat") == {
       "lines": 2, "words": 6, "unique": 4,
       "top": [("cat", 2), ("the", 2), ("a", 1)],
   }

2. main(argv: list[str]) -> int
   argv is the list of command-line arguments WITHOUT the program name,
   i.e. sys.argv[1:]. Accepted forms:   PATH     or     PATH N
   (N = how many top words; default 3). Read the file as UTF-8 and print:
       lines: 2
       words: 6
       unique: 4
       top: cat=2, the=2, a=1
   If there are no words, the last line is:   top: (none)
   Return 0 on success. On errors print ONE line to stderr and return:
     - wrong number of arguments  -> "usage: wordstats PATH [N]", return 2
     - N is not a positive integer -> "error: N must be a positive integer", return 2
     - the file does not exist     -> "error: file not found: PATH", return 1
"""
