"""Deck: Algorithms and complexity.

Every entry here is checked by tools/verify.py.
"""

TITLE = "Algorithms and complexity"

PREDICT = [
    {"id": "nested-loops", "topic": "quadratic loops", "expect": "36",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    for i in range(n):\n"
         "        for j in range(n):\n"
         "            ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(6)\n"
     ),
     "why": "Two nested loops of n steps each: 6 * 6. Double n and the work is four times as much: O(n^2)."},
    {"id": "triangular-loops", "topic": "triangular loops", "expect": "15",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    for i in range(n):\n"
         "        for j in range(i):\n"
         "            ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(6)\n"
     ),
     "why": "The inner loop runs 0, 1, ..., 5 times: 15 in total, about n^2 / 2. Dropping the constant, still O(n^2)."},
    {"id": "halving", "topic": "halving", "expect": "6",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    i = n\n"
         "    while i > 1:\n"
         "        i //= 2\n"
         "        ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(64)\n"
     ),
     "why": "64 is halved six times before it reaches 1. A loop that halves is O(log n)."},
    {"id": "doubling-inside-a-loop", "topic": "n log n", "expect": "24",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    for i in range(n):\n"
         "        j = 1\n"
         "        while j < n:\n"
         "            j *= 2\n"
         "            ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(8)\n"
     ),
     "why": "The inner loop doubles j three times to reach 8, and it runs once for each of the 8 values of i: O(n log n)."},
    {"id": "loops-in-a-row", "topic": "linear", "expect": "20",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    for i in range(n):\n"
         "        ops += 1\n"
         "    for j in range(n):\n"
         "        ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(10)\n"
     ),
     "why": "Loops in a row add up: 10 + 10. O(2n) is O(n)."},
    {"id": "constant-work", "topic": "constant", "expect": "100",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    for i in range(100):\n"
         "        ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(5)\n"
     ),
     "why": "The loop never looks at n. A fixed 100 steps is O(1)."},
    {"id": "branching-recursion", "topic": "exponential recursion", "expect": "15",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    def f(k):\n"
         "        nonlocal ops\n"
         "        ops += 1\n"
         "        if k <= 1:\n"
         "            return 1\n"
         "        return f(k - 1) + f(k - 2)\n"
         "    f(n)\n"
         "    return ops\n"
         "\n"
         "result = work(5)\n"
     ),
     "why": "Every call above the base case makes two more calls, so the number of calls grows exponentially with n."},
    {"id": "doubling-outer-loop", "topic": "doubling", "expect": "15",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    i = 1\n"
         "    while i < n:\n"
         "        for j in range(i):\n"
         "            ops += 1\n"
         "        i *= 2\n"
         "    return ops\n"
         "\n"
         "result = work(16)\n"
     ),
     "why": "The inner loop runs 1 + 2 + 4 + 8 times. A doubling sum is less than twice its last term, so this is O(n), not O(n log n)."},
    {"id": "merge-sort-steps", "topic": "merge sort", "expect": "24",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    def merge_sort_steps(size):\n"
         "        nonlocal ops\n"
         "        if size <= 1:\n"
         "            return\n"
         "        merge_sort_steps(size // 2)\n"
         "        merge_sort_steps(size - size // 2)\n"
         "        ops += size            # merging two halves costs `size`\n"
         "    merge_sort_steps(n)\n"
         "    return ops\n"
         "\n"
         "result = work(8)\n"
     ),
     "why": "Three levels of halving, and every level merges 8 items in total: 3 * 8. This is the O(n log n) of merge sort."},
    {"id": "three-nested-loops", "topic": "cubic loops", "expect": "10",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    for i in range(n):\n"
         "        for j in range(i, n):\n"
         "            for k in range(j, n):\n"
         "                ops += 1\n"
         "    return ops\n"
         "\n"
         "result = work(3)\n"
     ),
     "why": "It counts the triples with i <= j <= k: 10 of them for n = 3, about n^3 / 6 in general. O(n^3)."},
    {"id": "set-per-element", "topic": "set operations", "expect": "7",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    seen = set()\n"
         "    for i in range(n):\n"
         "        ops += 1            # one O(1) set lookup per element\n"
         "        seen.add(i)\n"
         "    return ops\n"
         "\n"
         "result = work(7)\n"
     ),
     "why": "One constant-time set operation per element: O(n)."},
    {"id": "always-right", "topic": "binary search", "expect": "4",
     "code": (
         "def work(n):\n"
         "    ops = 0\n"
         "    lo, hi = 0, n\n"
         "    while lo < hi:\n"
         "        mid = (lo + hi) // 2\n"
         "        ops += 1\n"
         "        lo = mid + 1        # always go right\n"
         "    return ops\n"
         "\n"
         "result = work(16)\n"
     ),
     "why": "Each step halves what is left of the interval, so 16 needs 4 steps. O(log n), whichever side it keeps."},
]

EXERCISES = [
    {"id": "hashing-two-pointers", "file": "hashing_two_pointers.py", "title": "Hash maps and two pointers",
     "mutants": [
         {"id": "keeps-last-index",
          "edits": [((
                  "        if x not in seen:                 # keep the first index of each value\n"
                  "            seen[x] = j"
              ), "        seen[x] = j")],
          "witness": "two_sum([3, 3, 6], 9)\n"},
         {"id": "pairs-with-itself",
          "edits": [((
                  "        if target - x in seen:\n"
                  "            return seen[target - x], j\n"
                  "        if x not in seen:"
              ), (
                  "        if x not in seen:\n"
                  "            seen[x] = j\n"
                  "        if target - x in seen and seen[target - x] != j or (target - x in seen and target == 2 * x):\n"
                  "            return seen[target - x], j\n"
                  "        if x not in seen:"
              ))],
          "witness": "two_sum([5, 1], 10)\n"},
         {"id": "no-empty-prefix",
          "edits": [("    counts = {0: 1}                        # the empty prefix", "    counts = {}")],
          "witness": "count_subarrays_with_sum([1, 2], 3)\n"},
     ]},
    {"id": "sliding-window", "file": "sliding_window.py", "title": "Sliding windows",
     "mutants": [
         {"id": "re-sums-window",
          "edits": [("        window += nums[i] - nums[i - k]     # add the new element, drop the old one", "        window = sum(nums[i - k + 1:i + 1])")],
          "hunt": False, "note": "Performance bug: re-summing every window gives the same answers in O(n * k)."},
         {"id": "stale-repeat",
          "edits": [("        if ch in last and last[ch] >= start:", "        if ch in last:")],
          "witness": "longest_unique_substring(\"abba\")\n"},
         {"id": "strictly-greater",
          "edits": [("        while total >= target:", "        while total > target:")],
          "witness": "shortest_window_at_least([1, 2, 3], 3)\n"},
     ]},
    {"id": "stacks", "file": "stacks.py", "title": "Stacks",
     "mutants": [
         {"id": "floor-division",
          "edits": [((
                  "                q = abs(a) // abs(b)\n"
                  "                stack.append(q if (a >= 0) == (b > 0) else -q)   # truncate toward zero"
              ), "                stack.append(a // b)")],
          "witness": "eval_rpn([\"-7\", \"2\", \"/\"])\n"},
         {"id": "no-leftover-check",
          "edits": [((
                  "    if len(stack) != 1:\n"
                  "        raise ValueError(\"malformed expression\")\n"
              ), "")],
          "witness": "eval_rpn([\"1\", \"2\"])\n"},
         {"id": "pops-on-equal",
          "edits": [("        while stack and temps[stack[-1]] < t:", "        while stack and temps[stack[-1]] <= t:")],
          "witness": "days_until_warmer([70, 70, 75])\n"},
         {"id": "ignores-open-brackets",
          "edits": [("    return not stack", "    return True")],
          "witness": "is_balanced(\"(\")\n"},
     ]},
    {"id": "graphs", "file": "graphs.py", "title": "Graphs: islands and topological order",
     "mutants": [
         {"id": "diagonal-neighbours",
          "edits": [("                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):", "                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)):")],
          "witness": "count_islands([[1, 0], [0, 1]])\n"},
         {"id": "no-cycle-check",
          "edits": [((
                  "    if len(order) != len(nodes):\n"
                  "        raise ValueError(\"dependency cycle\")\n"
              ), "")],
          "witness": "topological_order({\"a\": [\"b\"], \"b\": [\"a\"]})\n"},
         {"id": "empty-graph",
          "edits": [((
                  "    ready = [n for n in nodes if indegree[n] == 0]\n"
                  "    heapq.heapify(ready)"
              ), (
                  "    ready = sorted(n for n in nodes if indegree[n] == 0)[::-1]\n"
                  "    heapq.heapify(ready)\n"
                  "    ready = [ready[0]] + ready[1:]"
              ))],
          "witness": "topological_order({})\n"},
     ]},
    {"id": "heaps", "file": "heaps.py", "title": "Heaps",
     "mutants": [
         {"id": "tie-order",
          "edits": [("entry = (-(x * x + y * y), -i, (x, y))", "entry = (-(x * x + y * y), i, (x, y))")],
          "witness": "k_closest([(1, 0), (0, 1)], 1)\n"},
         {"id": "touching-needs-room",
          "edits": [("        if ends and ends[0] <= start:", "        if ends and ends[0] < start:")],
          "witness": "min_rooms([(1, 2), (2, 3)])\n"},
     ]},
    {"id": "binary-search", "file": "binary_search.py", "title": "Binary search",
     "mutants": [
         {"id": "linear-scan",
          "edits": [("    return _first_true(0, len(nums), lambda i: nums[i] >= target)", (
                  "    for i in range(len(nums)):\n"
                  "        if nums[i] >= target:\n"
                  "            return i\n"
                  "    return len(nums)"
              ))],
          "hunt": False, "note": "Performance bug: a linear scan returns the same index in O(n)."},
         {"id": "float-sqrt",
          "edits": [("    return _first_true(0, n + 2, lambda r: r * r > n) - 1", "    return int(n ** 0.5)")],
          "witness": "int_sqrt(10**16 - 1)\n"},
         {"id": "lower-bound-off",
          "edits": [("    return _first_true(max(weights), sum(weights) + 1, can_ship)", "    return _first_true(max(weights) + 1, sum(weights) + 1, can_ship)")],
          "witness": "min_ship_capacity([5], 1)\n"},
     ]},
    {"id": "dynamic-programming", "file": "dynamic_programming.py", "title": "Dynamic programming",
     "mutants": [
         {"id": "greedy",
          "edits": [((
                  "    INF = float(\"inf\")\n"
                  "    dp = [0] + [INF] * amount"
              ), (
                  "    left, used = amount, 0\n"
                  "    for c in sorted(coins, reverse=True):\n"
                  "        used += left // c\n"
                  "        left %= c\n"
                  "    return used if left == 0 else -1\n"
                  "    INF = float(\"inf\")\n"
                  "    dp = [0] + [INF] * amount"
              ))],
          "witness": "coin_change([1, 3, 4], 6)\n"},
         {"id": "substitution-costs-two",
          "edits": [("            cost = 0 if a[i - 1] == b[j - 1] else 1", "            cost = 0 if a[i - 1] == b[j - 1] else 2")],
          "witness": "edit_distance(\"a\", \"b\")\n"},
         {"id": "non-strict",
          "edits": [("        i = bisect.bisect_left(tails, x)     # bisect_left: strictly increasing", "        i = bisect.bisect_right(tails, x)")],
          "witness": "lis_length([2, 2])\n"},
     ]},
    {"id": "longest-consecutive", "file": "longest_consecutive.py", "title": "Longest consecutive run",
     "mutants": [
         {"id": "counts-in-loop",
          "edits": [((
                  "    values = set(nums)\n"
                  "    best = 0\n"
                  "    for x in values:"
              ), (
                  "    values = set(nums)\n"
                  "    best = 0\n"
                  "    for x in nums:\n"
                  "        if nums.count(x) > 1 and x - 1 not in values and x + 1 in values:\n"
                  "            best = max(best, 1 + sum(1 for _ in range(1)))\n"
                  "    for x in values:"
              ))],
          "hunt": False, "note": "Performance bug: list.count inside the loop gives the same answers in O(n^2)."},
         {"id": "sorted-with-duplicates",
          "edits": [((
                  "    values = set(nums)\n"
                  "    best = 0\n"
                  "    for x in values:\n"
                  "        if x - 1 not in values:              # x starts a run: each run is walked once -> O(n)\n"
                  "            length = 1\n"
                  "            while x + length in values:\n"
                  "                length += 1\n"
                  "            best = max(best, length)\n"
                  "    return best"
              ), (
                  "    s = sorted(nums)\n"
                  "    best = run = 1 if s else 0\n"
                  "    for a, b in zip(s, s[1:]):\n"
                  "        run = run + 1 if b == a + 1 else 1\n"
                  "        best = max(best, run)\n"
                  "    return best"
              ))],
          "witness": "longest_consecutive([1, 2, 2, 3])\n"},
     ]},
    {"id": "grid-path", "file": "grid_path.py", "title": "Shortest path on a grid",
     "mutants": [
         {"id": "marks-on-pop",
          "edits": [((
                  "            if 0 <= nr < rows and 0 <= nc < cols and not grid[nr][nc] and (nr, nc) not in seen:\n"
                  "                seen.add((nr, nc))          # mark when pushing, not when popping\n"
                  "                q.append(((nr, nc), d + 1))"
              ), (
                  "            if 0 <= nr < rows and 0 <= nc < cols and not grid[nr][nc] and (nr, nc) not in seen:\n"
                  "                q.append(((nr, nc), d + 1))"
              )), ("        (r, c), d = q.popleft()\n", (
                  "        (r, c), d = q.popleft()\n"
                  "        seen.add((r, c))\n"
              ))],
          "hunt": False, "note": "Performance bug: marking a cell when it is popped gives the same distance, but cells enter the queue many times."},
         {"id": "blocked-goal",
          "edits": [((
                  "    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:\n"
                  "        return -1\n"
                  "    q = deque"
              ), (
                  "    if grid[start[0]][start[1]]:\n"
                  "        return -1\n"
                  "    if grid[goal[0]][goal[1]]:\n"
                  "        return 0\n"
                  "    q = deque"
              ))],
          "witness": "grid_shortest_path([[0, 1]], (0, 0), (0, 1))\n"},
     ]},
    {"id": "window-max", "file": "window_max.py", "title": "Sliding window maximum",
     "mutants": [
         {"id": "never-expires",
          "edits": [((
                  "        if dq[0] <= i - k:               # front fell out of the window\n"
                  "            dq.popleft()\n"
              ), "")],
          "witness": "sliding_window_max([5, 1, 1], 2)\n"},
         {"id": "naive",
          "edits": [((
                  "    dq: deque[int] = deque()            # indices; nums[dq] is decreasing\n"
                  "    out = []"
              ), (
                  "    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]\n"
                  "    dq: deque[int] = deque()            # indices; nums[dq] is decreasing\n"
                  "    out = []"
              ))],
          "hunt": False, "note": "Performance bug: max over every window gives the same answers in O(n * k)."},
     ]},
    {"id": "episode-summary", "file": "episode_summary.py", "title": "Summarizing episodes",
     "mutants": [
         {"id": "removes-in-place",
          "edits": [("    kept = [ep for ep in episodes if len(ep) >= min_len]\n", (
                  "    for ep in episodes:\n"
                  "        if len(ep) < min_len:\n"
                  "            episodes.remove(ep)\n"
                  "    kept = episodes\n"
              ))],
          "witness": (
              "eps = [[1], [], [], [2, 2]]\n"
              "summarize_episodes(eps)\n"
              "eps\n"
          )},
         {"id": "divides-by-zero",
          "edits": [("    mean = sum(returns) / len(returns) if returns else float(\"nan\")\n", "    mean = sum(returns) / len(returns)\n")],
          "witness": (
              "import math\n"
              "math.isnan(summarize_episodes([[]])[\"mean\"])\n"
          )},
         {"id": "shared-default",
          "edits": [("def summarize_episodes(episodes, min_len=1):", "def summarize_episodes(episodes, min_len=1, stats={}):"), ("    return {\"returns\": returns, \"mean\": mean}\n", (
                  "    stats[\"returns\"] = returns\n"
                  "    stats[\"mean\"] = mean\n"
                  "    return stats\n"
              ))],
          "witness": (
              "a = summarize_episodes([[1]])\n"
              "b = summarize_episodes([[5]])\n"
              "a[\"returns\"]\n"
          )},
     ]},
]

VERIFY = []

EXPLAIN = [
    {"id": "approach-a-problem", "question": "How do you approach a coding problem you have not seen before?",
     "answer": (
         "First I clarify: inputs, outputs, constraints, the size of n, and edge cases like empty input or ties. Then I work through a tiny example by hand and say it out loud. Then I name the pattern I see, for example a sliding window or a BFS, and state the complexity before coding. If I am unsure, I write the simple version first and optimize afterwards. While coding I explain my intent, and at the end I trace my example through the code, test the edge cases, and state the time and memory complexity.\n"
     )},
    {"id": "complexity-of-builtins", "question": "What is the complexity of common operations on Python's list, dict, set and deque?",
     "answer": (
         "List: append and pop at the end are amortized O(1), indexing is O(1), but inserting or popping at the front is O(n), and `x in list` is O(n). Dict and set: lookup, insert and delete are O(1) on average. Deque: append and pop at both ends are O(1), but indexing into the middle is O(n). Sorting is O(n log n). Slicing copies, so it costs O(k) for a slice of length k.\n"
     )},
    {"id": "amortized-append", "question": "Explain amortized O(1) for list.append.",
     "answer": (
         "A Python list is a dynamic array with spare capacity. Most appends just write into the spare slot, which is O(1). When it is full, Python allocates a larger array, proportionally larger, and copies everything, which is O(n). Because the capacity grows geometrically, those expensive copies are rare enough that the total cost of n appends is O(n), so the average per append is O(1).\n"
     )},
    {"id": "bfs-vs-dfs", "question": "When do you use BFS and when DFS?",
     "answer": (
         "BFS explores level by level with a queue, so in an unweighted graph the first time it reaches a node is along a shortest path; I use it for shortest paths and for \"minimum number of steps\". DFS goes deep first with a stack or recursion; I use it for connectivity, counting components, cycle detection and topological sort. Both are O(V + E). For weighted edges BFS is not enough; I use Dijkstra with a heap, or A* with a heuristic in robotics.\n"
     )},
    {"id": "visited-on-push", "question": "In grid BFS, why do you mark a cell as visited when you push it, not when you pop it?",
     "answer": (
         "If I only mark cells when I pop them, the same cell can be pushed many times by different neighbours before it is processed. The answer is still correct, but the queue can grow far beyond the number of cells, which wastes time and memory. Marking on push guarantees that every cell enters the queue at most once, so the search is O(rows × cols).\n"
     )},
    {"id": "monotonic-deque", "question": "What is a monotonic deque, and why is the sliding window maximum O(n)?",
     "answer": (
         "It is a deque of indices whose values are kept in decreasing order. When a new value arrives, I pop smaller values from the back, because they can never be the maximum again while the new one is in the window. I pop the front when its index leaves the window. The front is always the current maximum. Each index is pushed once and popped at most once, so the total work is O(n), even though there is a while loop inside the for loop.\n"
     )},
    {"id": "binary-search-correct", "question": "How do you make binary search correct?",
     "answer": (
         "I use one template: find the first index where a monotone condition becomes true, with a half-open range [lo, hi). If the condition holds at mid, I set `hi = mid`; otherwise `lo = mid + 1`. The loop runs while `lo < hi` and ends with `lo == hi` as the answer. This avoids infinite loops and off-by-one errors. The same template solves \"binary search on the answer\", for example the smallest capacity that satisfies a check, as long as the check is monotone.\n"
     )},
    {"id": "recognize-dp", "question": "How do you recognize a dynamic programming problem, and how do you solve one?",
     "answer": (
         "Signals are \"count the ways\", \"minimum or maximum cost\", and choices that lead to overlapping subproblems. I define the state, the transition, the base case and where the answer is. Then I either memoize a recursive solution with `lru_cache`, or fill a table bottom-up, which avoids recursion limits and often lets me keep only the previous row. Edit distance, for example, uses a state for each pair of prefixes and O(n·m) time.\n"
     )},
    {"id": "test-an-algorithm", "question": "How do you test an algorithm you just wrote in an interview?",
     "answer": (
         "First I trace the given example by hand through the code. Then I write asserts for edge cases: empty input, one element, duplicates and ties, k = 0 or k > n, negative numbers. If there is time, the strongest test is to compare my optimized function with a slow but obviously correct version on many small random inputs; when they disagree, I shrink the input to the smallest failing case.\n"
     )},
    {"id": "find-the-slow-part", "question": "A colleague's code passes all tests but is too slow in production. How do you find the problem?",
     "answer": (
         "I measure before guessing: I profile with `cProfile` or a line profiler on realistic input to find the hot spot. Then I check the usual suspects: a hidden O(n) operation inside a loop, like `in list`, `list.pop(0)` or string concatenation, repeated work that could be cached, or Python loops over data that could be vectorized with NumPy. I fix the hot spot, measure again, and keep a regression test or benchmark so it does not come back.\n"
     )},
]

WRITE = []
