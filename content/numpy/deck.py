"""Deck: NumPy.

Every entry here is checked by tools/verify.py.
"""

TITLE = "NumPy"

PACKAGES = ["numpy"]

PREDICT = [
    {"id": "slice-is-a-view", "topic": "views", "expect": "[9, 1, 2, 3, 4, 5]",
     "code": (
         "import numpy as np\n"
         "a = np.arange(6)\n"
         "b = a[:3]\n"
         "b[0] = 9\n"
         "result = a.tolist()\n"
     ),
     "why": "A basic slice is a view on the same memory, so writing through `b` changes `a`."},
    {"id": "fancy-index-copies", "topic": "views", "expect": "[0, 1, 2, 3, 4, 5]",
     "code": (
         "import numpy as np\n"
         "a = np.arange(6)\n"
         "b = a[[0, 1]]\n"
         "b[0] = 9\n"
         "result = a.tolist()\n"
     ),
     "why": "Indexing with a list is fancy indexing, and that always copies. `a` is untouched."},
    {"id": "fortran-order", "topic": "reshape", "expect": "[[0, 2, 4], [1, 3, 5]]",
     "code": (
         "import numpy as np\n"
         "result = np.arange(6).reshape(2, 3, order=\"F\").tolist()\n"
     ),
     "why": "order=\"F\" fills column by column, the way MATLAB does."},
    {"id": "transpose-1d", "topic": "shapes", "expect": "(3,)",
     "code": (
         "import numpy as np\n"
         "v = np.ones(3)\n"
         "result = v.T.shape\n"
     ),
     "why": "Transposing a 1-D array does nothing: there is only one axis to reverse."},
    {"id": "column-plus-row", "topic": "broadcasting", "expect": "(3, 3)",
     "code": (
         "import numpy as np\n"
         "result = (np.ones((3, 1)) + np.ones(3)).shape\n"
     ),
     "why": "(3, 1) and (3,) broadcast to (3, 3): the 1-D array lines up with the last axis."},
    {"id": "uint8-overflow", "topic": "dtypes", "expect": "[44]",
     "code": (
         "import numpy as np\n"
         "a = np.array([200], dtype=np.uint8)\n"
         "b = np.array([100], dtype=np.uint8)\n"
         "result = (a + b).tolist()\n"
     ),
     "why": "uint8 arithmetic wraps around silently: 300 mod 256 is 44."},
    {"id": "int-array-truncates", "topic": "dtypes", "expect": "[2, 2, 3]",
     "code": (
         "import numpy as np\n"
         "a = np.array([1, 2, 3])\n"
         "a[0] = 2.7\n"
         "result = a.tolist()\n"
     ),
     "why": "Assigning a float into an integer array truncates it; the array keeps its dtype."},
    {"id": "boolean-mask-flattens", "topic": "boolean indexing", "expect": "(2,)",
     "code": (
         "import numpy as np\n"
         "X = np.array([[1, -2], [-3, 4]])\n"
         "result = X[X > 0].shape\n"
     ),
     "why": "A boolean mask picks the matching elements into a 1-D array, here the two positive ones."},
    {"id": "star-is-elementwise", "topic": "operators", "expect": "[[1, 4], [9, 16]]",
     "code": (
         "import numpy as np\n"
         "x = np.array([[1, 2], [3, 4]])\n"
         "result = (x * x).tolist()\n"
     ),
     "why": "`*` multiplies element by element. It is not the matrix product."},
    {"id": "matmul", "topic": "operators", "expect": "[[7, 10], [15, 22]]",
     "code": (
         "import numpy as np\n"
         "x = np.array([[1, 2], [3, 4]])\n"
         "result = (x @ x).tolist()\n"
     ),
     "why": "`@` is the matrix product: rows times columns."},
    {"id": "std-population", "topic": "reductions", "expect": "2.0",
     "code": (
         "import numpy as np\n"
         "result = round(float(np.std([2, 4, 4, 4, 5, 5, 7, 9])), 3)\n"
     ),
     "why": "np.std divides by N by default (ddof=0), the population standard deviation, which is exactly 2.0 here."},
    {"id": "keepdims", "topic": "reductions", "expect": "(1, 3)",
     "code": (
         "import numpy as np\n"
         "z = np.zeros((2, 3))\n"
         "result = z.sum(axis=0, keepdims=True).shape\n"
     ),
     "why": "keepdims=True keeps the reduced axis with length 1, so the result broadcasts back against the input."},
    {"id": "columns-for-every-row", "topic": "fancy indexing", "expect": "(2, 2)",
     "code": (
         "import numpy as np\n"
         "logits = np.array([[2.0, 0.5], [0.1, 3.0]])\n"
         "labels = np.array([0, 1])\n"
         "result = logits[:, labels].shape\n"
     ),
     "why": "`logits[:, labels]` selects columns 0 and 1 for every row: (2, 2). One value per row needs `logits[np.arange(2), labels]`."},
    {"id": "repeated-index-add", "topic": "fancy indexing", "expect": "[1, 0, 1]",
     "code": (
         "import numpy as np\n"
         "counts = np.zeros(3, dtype=int)\n"
         "idx = np.array([0, 0, 2])\n"
         "counts[idx] += 1\n"
         "result = counts.tolist()\n"
     ),
     "why": "With a repeated index, `+=` writes each position once, so index 0 ends at 1, not 2. np.add.at or np.bincount count properly."},
    {"id": "float32-absorbs", "topic": "floating point", "expect": "True",
     "code": (
         "import numpy as np\n"
         "result = bool(np.float32(1e8) + np.float32(1) == np.float32(1e8))\n"
     ),
     "why": "float32 carries about 7 significant digits, so adding 1 to 1e8 changes nothing."},
    {"id": "transpose-is-a-view", "topic": "views", "expect": "[[0, 1], [99, 3]]",
     "code": (
         "import numpy as np\n"
         "a = np.arange(4).reshape(2, 2)\n"
         "b = a.T\n"
         "b[0, 1] = 99\n"
         "result = a.tolist()\n"
     ),
     "why": "`.T` is a view too, and b[0, 1] is a[1, 0]."},
    {"id": "true-division-dtype", "topic": "dtypes", "expect": "'float64'",
     "code": (
         "import numpy as np\n"
         "result = (np.array([1, 2, 3]) / 2).dtype.name\n"
     ),
     "why": "`/` is true division and always gives floats."},
    {"id": "array-truth-value", "topic": "truth value", "expect": "ValueError",
     "code": (
         "import numpy as np\n"
         "result = bool(np.array([1, 2]) == np.array([1, 2]))\n"
     ),
     "why": "The truth value of an array with more than one element is ambiguous, so bool() raises ValueError. Say .all() or .any()."},
    {"id": "nan-times-zero", "topic": "NaN", "expect": "True",
     "code": (
         "import numpy as np\n"
         "x = np.array([np.nan, 1.0])\n"
         "result = bool(np.isnan((x * 0).sum()))\n"
     ),
     "why": "NaN times zero is still NaN, and it poisons the sum. Multiplying by a mask does not remove NaN."},
    {"id": "silent-broadcast", "topic": "broadcasting", "expect": "(4, 4)",
     "code": (
         "import numpy as np\n"
         "values = np.zeros((4, 1))\n"
         "returns = np.zeros(4)\n"
         "result = (returns - values).shape\n"
     ),
     "why": "(4,) minus (4, 1) broadcasts to (4, 4): no error, just a wrong loss. The classic silent bug."},
    {"id": "slice-with-step", "topic": "slicing", "expect": "[[4, 6], [8, 10]]",
     "code": (
         "import numpy as np\n"
         "x = np.arange(12).reshape(3, 4)\n"
         "result = x[1:, ::2].tolist()\n"
     ),
     "why": "Rows from 1 on, every second column."},
    {"id": "seeded-generators", "topic": "random numbers", "expect": "True",
     "code": (
         "import numpy as np\n"
         "rng = np.random.default_rng(0)\n"
         "a = rng.random(3)\n"
         "rng2 = np.random.default_rng(0)\n"
         "b = rng2.random(3)\n"
         "result = bool((a == b).all())\n"
     ),
     "why": "Two generators with the same seed produce the same stream."},
]

EXERCISES = [
    {"id": "array-basics", "file": "array_basics.py", "title": "Array basics",
     "mutants": [
         {"id": "float64-result",
          "edits": [("    return img.astype(np.float32) / np.float32(255.0)       # astype copies; float32 kept", "    return img / 255")],
          "witness": "normalize_image(np.array([[0, 255]], dtype=np.uint8)).dtype.name\n"},
         {"id": "row-major",
          "edits": [("    return np.reshape(x, shape, order=\"F\")", "    return np.reshape(x, shape)")],
          "witness": "matlab_reshape(np.arange(6), (2, 3)).tolist()\n"},
         {"id": "copies",
          "edits": [((
                  "    return img.transpose(2, 0, 1)                            # (H, W, C) -> (C, H, W), a view"
              ), "    return np.ascontiguousarray(img.transpose(2, 0, 1))")],
          "witness": (
              "img = np.zeros((2, 3, 4))\n"
              "bool(np.shares_memory(img, channels_last_to_first(img)))\n"
          )},
     ]},
    {"id": "indexing", "file": "indexing.py", "title": "Indexing",
     "mutants": [
         {"id": "clips-in-place",
          "edits": [("    return np.clip(x, mu - k * sd, mu + k * sd)        # np.clip returns a new array", (
                  "    np.clip(x, mu - k * sd, mu + k * sd, out=x)\n"
                  "    return x"
              ))],
          "witness": (
              "x = np.array([0.0, 0.0, 0.0, 0.0, 100.0])\n"
              "clip_outliers(x, k=1.0)\n"
              "x.tolist()\n"
          )},
         {"id": "repeats-not-counted",
          "edits": [("    return np.bincount(idx, minlength=n)              # or: np.add.at(counts, idx, 1)", (
                  "    counts = np.zeros(n, dtype=int)\n"
                  "    counts[idx] += 1\n"
                  "    return counts"
              ))],
          "witness": "count_occurrences(np.array([0, 0, 2]), 3).tolist()\n"},
         {"id": "unstable-order",
          "edits": [("    order = np.argsort(-scores, kind=\"stable\")        # stable: earlier rows win ties", "    order = np.argsort(scores)[::-1]")],
          "witness": "top_rows(np.array([[1], [2], [3]]), np.array([5.0, 5.0, 1.0]), 1).tolist()\n"},
     ]},
    {"id": "broadcasting", "file": "broadcasting.py", "title": "Broadcasting",
     "mutants": [
         {"id": "row-statistics",
          "edits": [("    return (X - X.mean(axis=0)) / (X.std(axis=0) + eps)            # (N, D) - (D,)", "    return (X - X.mean(axis=1, keepdims=True)) / (X.std(axis=1, keepdims=True) + eps)")],
          "witness": "standardize_columns(np.array([[1.0, 2.0], [3.0, 6.0]])).round(3).tolist()\n"},
         {"id": "wrong-axis",
          "edits": [((
                  "    return images - mean[:, None, None]                              # (B, C, H, W) - (C, 1, 1)"
              ), "    return images - mean")],
          "witness": "subtract_channel_mean(np.ones((1, 2, 1, 2)), np.array([1.0, 0.0])).tolist()\n"},
         {"id": "silent-broadcast",
          "edits": [((
                  "    v = values.reshape(-1)                                           # (B, 1) -> (B,)\n"
                  "    if v.shape != returns.shape:"
              ), (
                  "    v = values\n"
                  "    if v.shape[0] != returns.shape[0]:"
              ))],
          "witness": "value_loss(np.array([[1.0], [2.0]]), np.array([1.0, 2.0]))\n"},
     ]},
    {"id": "reductions", "file": "reductions.py", "title": "Reductions",
     "mutants": [
         {"id": "divides-by-zero",
          "edits": [((
                  "    out = np.full(cm.shape[0], np.nan)\n"
                  "    np.divide(np.diag(cm), support, out=out, where=support > 0)\n"
                  "    return out"
              ), "    return np.diag(cm) / support")],
          "hunt": False, "note": "The values are the same (NaN for an empty class); only a division warning differs, and the browser's Python does not raise floating-point warnings."},
         {"id": "transposed-matrix",
          "edits": [("    flat = labels * num_classes + preds ", "    flat = preds * num_classes + labels ")],
          "witness": "confusion_matrix(np.array([1]), np.array([0]), 2).tolist()\n"},
     ]},
    {"id": "linear-algebra", "file": "linear_algebra.py", "title": "Linear algebra",
     "mutants": [
         {"id": "no-axis",
          "edits": [("    An = A / np.maximum(np.linalg.norm(A, axis=1, keepdims=True), eps)   # (N, D)", "    An = A / max(float(np.linalg.norm(A)), eps)")],
          "witness": (
              "cosine_similarity_matrix(np.array([[1.0, 0.0], [0.0, 2.0]]), np.array([[1.0, 0.0]])).round(3).tolist()\n"
          )},
         {"id": "entrywise-check",
          "edits": [("    return bool(np.linalg.eigvalsh(S).min() >= -tol)", "    return bool(np.all(S >= -tol))")],
          "witness": "is_positive_semidefinite(np.array([[1.0, 2.0], [2.0, 1.0]]))\n"},
     ]},
    {"id": "randomness", "file": "randomness.py", "title": "Random numbers",
     "mutants": [
         {"id": "separate-permutations",
          "edits": [((
                  "    perm = rng.permutation(len(X))\n"
                  "    return X[perm], y[perm]"
              ), "    return X[rng.permutation(len(X))], y[rng.permutation(len(y))]")],
          "witness": (
              "X = np.arange(10)\n"
              "Xs, ys = shuffle_together(X, X.copy(), np.random.default_rng(0))\n"
              "bool((Xs == ys).all())\n"
          )},
         {"id": "without-replacement",
          "edits": [("    return rng.integers(0, n, size=(n_boot, n))", "    return np.stack([rng.permutation(n) for _ in range(n_boot)])")],
          "witness": (
              "idx = bootstrap_indices(50, 1, np.random.default_rng(0))\n"
              "len(set(idx[0].tolist())) == 50\n"
          )},
         {"id": "wrong-scale",
          "edits": [("np.sqrt(2.0 / fan_in)", "np.sqrt(1.0 / fan_in)")],
          "witness": (
              "w = init_weights(200, 200, np.random.default_rng(0))\n"
              "round(float(w.std() * np.sqrt(200)), 1)\n"
          )},
     ]},
    {"id": "vectorization", "file": "vectorization.py", "title": "Vectorization",
     "mutants": [
         {"id": "shifted-window",
          "edits": [("    return (c[w:] - c[:-w]) / w                                  # (n - w + 1,)", "    return (c[w:] - c[:-w])[1:] / w")],
          "witness": "window_means(np.array([1.0, 2.0, 3.0, 4.0]), 2).tolist()\n"},
         {"id": "builds-product",
          "edits": [("    return float(np.einsum(\"ij,ji->\", A, B))                     # sum_ij A[i,j] * B[j,i]", "    return float(np.trace(A @ B))")],
          "hunt": False, "note": "Performance bug: the same value, but it builds the whole product matrix first."},
     ]},
    {"id": "numerical-stability", "file": "numerical_stability.py", "title": "Numerical stability",
     "mutants": [
         {"id": "naive-sigmoid",
          "edits": [((
                  "    e = np.exp(-np.abs(z))                              # never overflows: exponent <= 0\n"
                  "    return np.where(z >= 0, 1.0 / (1.0 + e), e / (1.0 + e))"
              ), "    return 1.0 / (1.0 + np.exp(-z))")],
          "hunt": False, "note": "The value is the same; the naive form overflows on the way, which only a warning would show."},
         {"id": "naive-softplus",
          "edits": [("    return np.maximum(z, 0) + np.log1p(np.exp(-np.abs(z)))", "    return np.log1p(np.exp(z))")],
          "witness": "softplus(np.array([1000.0])).tolist()\n"},
         {"id": "float32-accumulation",
          "edits": [("    return np.cumsum(x, dtype=np.float64)", "    return np.cumsum(x).astype(np.float64)")],
          "witness": "running_total(np.array([16777216.0, 1.0, 1.0], dtype=np.float32)).tolist()\n"},
     ]},
    {"id": "regression", "file": "regression.py", "title": "Linear and logistic regression",
     "mutants": [
         {"id": "no-intercept",
          "edits": [((
                  "            A = np.column_stack([X, np.ones(n)])              # (N, D + 1)\n"
                  "            theta, *_ = np.linalg.lstsq(A, y)\n"
                  "            self.coef_, self.intercept_ = theta[:d], float(theta[d])"
              ), (
                  "            theta, *_ = np.linalg.lstsq(X, y)\n"
                  "            self.coef_, self.intercept_ = theta, 0.0"
              ))],
          "witness": (
              "model = LinearRegression().fit(np.array([[0.0], [1.0], [2.0]]), np.array([1.0, 3.0, 5.0]))\n"
              "round(model.intercept_, 6)\n"
          )},
         {"id": "gradient-sign",
          "edits": [("        err = _sigmoid(z) - y                                 # (N,)", "        err = y - _sigmoid(z)")],
          "witness": (
              "X, y = np.array([[0.0], [1.0]]), np.array([0.0, 1.0])\n"
              "model = LogisticRegression(epochs=20).fit(X, y)\n"
              "model.loss_history_[-1] < model.loss_history_[0]\n"
          )},
         {"id": "no-l2-gradient",
          "edits": [("        grad_w = X.T @ err / n + self.l2 * w                  # (D,)", "        grad_w = X.T @ err / n")],
          "witness": (
              "LogisticRegression(l2=1.0).loss_and_grad(np.array([1.0]), 0.0, np.array([[0.0]]), np.array([0.0]))[1].tolist()\n"
          )},
     ]},
    {"id": "kmeans-pca-knn", "file": "kmeans_pca_knn.py", "title": "k-means, PCA and k-NN",
     "mutants": [
         {"id": "centers-not-updated",
          "edits": [((
                  "        centers[filled] = sums[filled] / counts[filled, None]     # empty clusters keep their center"
              ), "        pass")],
          "witness": (
              "X = np.array([[0.0], [1.0], [10.0], [11.0]])\n"
              "centers, labels = kmeans(X, 2, np.random.default_rng(0))\n"
              "sorted(centers.ravel().tolist())\n"
          )},
         {"id": "not-centered",
          "edits": [((
                  "        _, S, Vt = np.linalg.svd(X - self.mean_, full_matrices=False)    # S sorted descending"
              ), "        _, S, Vt = np.linalg.svd(X, full_matrices=False)")],
          "witness": (
              "pca = PCA(1).fit(np.array([[10.0, 0.0], [10.0, 1.0], [10.0, 2.0]]))\n"
              "np.abs(pca.components_[0]).round(3).tolist()\n"
          )},
         {"id": "divides-by-n",
          "edits": [("        self.explained_variance_ = S[: self.n_components] ** 2 / (n - 1)", "        self.explained_variance_ = S[: self.n_components] ** 2 / n")],
          "witness": "PCA(1).fit(np.array([[0.0], [2.0]])).explained_variance_.round(6).tolist()\n"},
         {"id": "farthest",
          "edits": [("    nearest = np.argpartition(d, kth=k - 1, axis=1)[:, :k]                  # (Q, k)", "    nearest = np.argpartition(-d, kth=k - 1, axis=1)[:, :k]")],
          "witness": (
              "knn_predict(np.array([[0.0], [1.0], [10.0]]), np.array([0, 0, 1]), np.array([[0.2]]), 1).tolist()\n"
          )},
     ]},
    {"id": "shape-review", "file": "shape_review.py", "title": "Three array helpers to review",
     "mutants": [
     ]},
    {"id": "masked-mean", "file": "masked_mean.py", "title": "A masked mean",
     "mutants": [
         {"id": "multiplies-by-mask",
          "edits": [("    total = np.where(mask, x, 0.0).sum(axis=1)       # (B,)  NaN in padding is safe", "    total = (x * mask).sum(axis=1)")],
          "witness": "masked_mean(np.array([[1.0, np.nan]]), np.array([[1, 0]])).tolist()\n"},
         {"id": "empty-row",
          "edits": [((
                  "    np.divide(total, count, out=out, where=count > 0)\n"
                  "    return out"
              ), "    return total / count")],
          "witness": (
              "masked_mean(np.array([[5.0, 6.0]]), np.array([[False, False]]), empty_value=-1.0).tolist()\n"
          )},
     ]},
    {"id": "distances", "file": "distances.py", "title": "Pairwise distances",
     "mutants": [
         {"id": "no-clipping",
          "edits": [("    return np.maximum(d, 0.0)                     # round-off can give tiny negatives", "    return d")],
          "hunt": False, "note": "Round-off bug: a distance can dip a hair below zero, but on which inputs depends on the machine."},
         {"id": "sums-over-batch",
          "edits": [("    xy = np.einsum(\"bnd,bmd->bnm\", X, Y)          # same as X @ Y.swapaxes(1, 2)", (
                  "    xy = np.einsum(\"bnd,bnd->bn\", X, X)[:, :, None] * 0 + np.einsum(\"bnd,bmd->bnm\", X, Y).sum(0, keepdims=True)"
              ))],
          "witness": (
              "batched_pairwise_sq_dists(np.array([[[1.0]], [[2.0]]]), np.array([[[1.0]], [[3.0]]])).tolist()\n"
          )},
         {"id": "broadcast-difference",
          "edits": [((
                  "    x2 = (X ** 2).sum(axis=1)[:, None]            # (N, 1)\n"
                  "    y2 = (Y ** 2).sum(axis=1)[None, :]            # (1, M)\n"
                  "    d = x2 + y2 - 2.0 * X @ Y.T                   # (N, M)\n"
                  "    return np.maximum(d, 0.0)                     # round-off can give tiny negatives"
              ), "    return ((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1)")],
          "hunt": False, "note": "Memory bug: the same distances, through an (N, M, D) intermediate array."},
     ]},
    {"id": "softmax-ce", "file": "softmax_ce.py", "title": "Softmax and cross-entropy",
     "mutants": [
         {"id": "no-shift",
          "edits": [((
                  "    z = x - x.max(axis=axis, keepdims=True)       # shift: exp never overflows\n"
                  "    e = np.exp(z)"
              ), "    e = np.exp(x)")],
          "witness": "softmax(np.array([1000.0, 0.0])).tolist()\n"},
         {"id": "log-of-softmax",
          "edits": [((
                  "    lse = logsumexp(logits, axis=1)                         # (N,)\n"
                  "    correct = logits[np.arange(len(labels)), labels]        # (N,) gather\n"
                  "    return float((lse - correct).mean())"
              ), (
                  "    p = softmax(logits, axis=1)\n"
                  "    return float(-np.log(p[np.arange(len(labels)), labels]).mean())"
              ))],
          "witness": "cross_entropy(np.array([[0.0, 1000.0]]), np.array([0]))\n"},
     ]},
    {"id": "knn", "file": "knn.py", "title": "k nearest neighbours",
     "mutants": [
         {"id": "unsorted",
          "edits": [((
                  "    order = np.argsort(part_d, axis=1)\n"
                  "    return np.take_along_axis(part, order, axis=1)"
              ), "    return part")],
          "hunt": False, "note": "np.argpartition often returns small inputs already sorted, and how often depends on the machine, so an experiment is not reliable."},
         {"id": "full-sort",
          "edits": [((
                  "    part = np.argpartition(d, kth=k - 1, axis=1)[:, :k]     # unordered top-k, O(R)\n"
                  "    part_d = np.take_along_axis(d, part, axis=1)            # (Q, k)\n"
                  "    order = np.argsort(part_d, axis=1)\n"
                  "    return np.take_along_axis(part, order, axis=1)"
              ), "    return np.argsort(d, axis=1)[:, :k]")],
          "hunt": False, "note": "Performance bug: sorting all the distances gives the same indices in O(R log R)."},
     ]},
]

VERIFY = [
    {'id': 'shape-review', 'mode': 'swap', 'file': 'shape_review.py', 'title': 'Three array helpers an assistant wrote', 'instructions': 'An AI assistant wrote these three NumPy helpers. The docstrings are the specification; trust them, not the code. Each function hides one bug. Write assert lines that pass on the correct versions and fail on the buggy ones. NumPy is available as np.', 'model_tests': 'assert np.allclose(normalize_rows(np.array([[1.0, 3.0], [1.0, 1.0]])), [[0.25, 0.75], [0.5, 0.5]])\nassert np.allclose(softmax(np.array([1000.0, 1000.0])), [0.5, 0.5])\nx = np.array([[[2.0, 4.0], [6.0, 8.0]], [[1.0, 1.0], [np.nan, np.nan]]])\nmask = np.array([[1, 1], [1, 0]])\nassert np.allclose(masked_time_mean(x, mask), [[4.0, 6.0], [1.0, 1.0]])\n', 'kills': {'normalize_rows': 'assert np.allclose(normalize_rows(np.array([[1.0, 3.0], [1.0, 1.0]])), [[0.25, 0.75], [0.5, 0.5]])\n', 'softmax': 'assert np.allclose(softmax(np.array([1000.0, 1000.0])), [0.5, 0.5])\n', 'masked_time_mean': 'x = np.array([[[2.0, 4.0], [6.0, 8.0]], [[1.0, 1.0], [np.nan, np.nan]]])\nmask = np.array([[1, 1], [1, 0]])\nassert np.allclose(masked_time_mean(x, mask), [[4.0, 6.0], [1.0, 1.0]])\n'}},
]

EXPLAIN = [
    {"id": "broadcasting-rules", "question": "Explain NumPy's broadcasting rules.",
     "answer": (
         "Shapes are aligned from the right. Two dimensions are compatible if they are equal or one of them is 1; a missing dimension on the left counts as 1. A size-1 dimension is stretched to match the other, without copying memory. So (N, D) minus (D,) subtracts the same vector from every row, and (N, 1) plus (1, M) gives an (N, M) outer sum. The dangerous case is a silent one: (B, 1) minus (B,) gives (B, B) instead of an error.\n"
     )},
    {"id": "views-and-copies", "question": "What is the difference between a view and a copy? Which operations return which?",
     "answer": (
         "A view is a new array object that shares memory with the original, so writing to it changes the original. Basic slicing, `reshape` (when possible), `transpose` and `.T` return views. Fancy indexing with integer arrays and boolean masks return copies. If I need an independent array I call `.copy()` explicitly, and `np.shares_memory` tells me which case I am in.\n"
     )},
    {"id": "why-vectorize", "question": "Why is vectorized NumPy code faster than a Python loop?",
     "answer": (
         "A Python loop runs the interpreter for every element: type checks, object creation, function dispatch. A vectorized NumPy operation runs one compiled C loop over a contiguous typed buffer, often using SIMD instructions and good cache behaviour. The difference is typically 10 to 100 times or more. The cost is that intermediate arrays use memory, so for very large problems I process in chunks.\n"
     )},
    {"id": "pairwise-distances", "question": "How do you compute a pairwise distance matrix efficiently?",
     "answer": (
         "I use the expansion ‖x − y‖² = ‖x‖² + ‖y‖² − 2x·y. The squared norms are two vectors, and the cross term is a single matrix product `X @ Y.T`, so memory is O(NM) and the heavy part runs in optimized BLAS. I clamp the result at zero, because round-off can produce tiny negative values, and the square root of those would be NaN. If the data is far from the origin, I center it first, because the expansion subtracts large, nearly equal numbers and loses precision.\n"
     )},
    {"id": "stable-softmax", "question": "How do you implement a numerically stable softmax and cross-entropy?",
     "answer": (
         "For softmax I subtract the row maximum before `exp`. That does not change the result, because the factor e⁻ᵐ cancels in the numerator and the denominator, but the largest exponent becomes 0, so nothing overflows. For cross-entropy I never take `log(softmax)`. I use `logsumexp(logits) − logits[correct class]`, where logsumexp is computed with the same max shift. This is stable, and it is also what frameworks do inside `CrossEntropyLoss`, which therefore takes raw logits.\n"
         "\n"
         "```python\n"
         ">>> import numpy as np\n"
         ">>> x = np.array([1000.0, 1001.0])\n"
         ">>> z = x - x.max()\n"
         ">>> np.exp(z) / np.exp(z).sum()\n"
         "array([0.26894142, 0.73105858])\n"
         "```\n"
     )},
    {"id": "softmax-gradient", "question": "What is the gradient of softmax cross-entropy with respect to the logits?",
     "answer": (
         "It is softmax(z) minus the one-hot vector of the true class, divided by the batch size when the loss is a mean. This simple form is why softmax and cross-entropy are almost always fused into one function: it is cheap and numerically stable. The same pattern, prediction minus target, appears for the sigmoid with binary cross-entropy and for linear regression with MSE, up to a factor of 2.\n"
     )},
    {"id": "gradient-check", "question": "How do you check that a hand-derived gradient is correct?",
     "answer": (
         "With a finite-difference gradient check. For each parameter I compute the loss at θ + ε and θ − ε and use (L(θ + ε) − L(θ − ε)) / 2ε, the central difference, whose error is O(ε²). I compare it with the analytic gradient by relative error, which should be around 1e-6 or smaller in float64. I use float64 and an ε around 1e-6, because in float32 the difference of two nearly equal losses loses most of its digits.\n"
     )},
    {"id": "matlab-reshape", "question": "Why is MATLAB's `reshape` different from NumPy's?",
     "answer": (
         "NumPy arrays are row-major (C order) by default: the last index changes fastest in memory. MATLAB is column-major (Fortran order): the first index changes fastest. Reshape reads and writes elements in memory order, so the same reshape gives different layouts. `np.reshape(x, shape, order=\"F\")` reproduces MATLAB, and `A.ravel(order=\"F\")` is MATLAB's `A(:)`. This matters when porting code or loading `.mat` files.\n"
     )},
    {"id": "float32-vs-float64", "question": "What is the difference between float32 and float64, and when does it matter?",
     "answer": (
         "float32 has about 7 significant decimal digits, float64 about 16. Deep learning trains in float32, or in bfloat16 or float16 with mixed precision, because it halves memory and is much faster on GPUs, and the noise of SGD dwarfs the rounding error. It matters for long accumulations, like running sums or statistics over millions of values, for subtracting nearly equal numbers, and for gradient checks. In those places I accumulate in float64 or use a stable algorithm such as Welford or pairwise summation.\n"
     )},
    {"id": "pca", "question": "Explain PCA and how you would implement it.",
     "answer": (
         "PCA finds orthogonal directions of maximum variance. I center the data, compute the SVD of the centered matrix, X_c = U S Vᵀ. The rows of Vᵀ are the principal directions, the explained variances are S² / (N − 1), and the projection onto the first k components is X_c V_kᵀ. Using the SVD of the data is more stable than forming the covariance matrix and taking its eigendecomposition. The sign of each component is arbitrary, so comparisons must allow for a sign flip.\n"
     )},
    {"id": "kmeans", "question": "How does k-means work, and what are its weaknesses?",
     "answer": (
         "Alternate two steps until assignments stop changing: assign each point to its nearest center, then move each center to the mean of its points. Each step cannot increase the within-cluster sum of squares, so it converges, but only to a local optimum that depends on the initialization. Mitigations are k-means++ initialization and several restarts keeping the lowest inertia. It assumes roughly spherical clusters of similar size, needs k in advance, is sensitive to feature scaling and outliers, and an empty cluster needs a rule.\n"
     )},
    {"id": "pass-a-generator", "question": "Why should you pass a random generator into functions instead of calling `np.random.seed`?",
     "answer": (
         "`np.random.seed` sets hidden global state shared by the whole program, so any library call that also draws random numbers changes my results, and the order of calls matters. A `Generator` from `np.random.default_rng(seed)` is an explicit object: functions that take it as an argument are reproducible and testable in isolation, and I can create independent streams for data shuffling, initialization and augmentation.\n"
     )},
]

WRITE = [
    {'id': 'shape-review-repair', 'title': 'Repair the three array helpers', 'file': 'shape_review.py', 'against': 'shape-review', 'instructions': 'These are the three NumPy helpers an assistant wrote. Each has one bug. Fix the code until every check passes; the docstrings are the specification.', 'spec': '', 'starter': 'import numpy as np\n\n\ndef normalize_rows(X):\n    """X (N, D) with non-negative entries -> each row divided by its sum,\n    so every row sums to 1. Rows that sum to 0 are left as zeros."""\n    s = X.sum(axis=1)\n    s = np.where(s == 0, 1.0, s)\n    return X / s\n\n\ndef softmax(x):\n    """Softmax over the last axis of x (..., C). Must work for logits of\n    any size, e.g. 1000, without overflow or NaN."""\n    e = np.exp(x)\n    return e / e.sum(axis=-1, keepdims=True)\n\n\ndef masked_time_mean(x, mask):\n    """x (B, T, D), mask (B, T) of 0/1 -> (B, D): the mean over the time steps\n    where mask is 1. Padding positions may contain NaN and must be ignored.\n    Every row has at least one valid step."""\n    total = np.where(mask[..., None] == 1, x, 0.0).sum(axis=1)     # (B, D)\n    count = mask.sum(axis=1)                                         # (B,)\n    return total / count\n', 'prelude': '', 'checks': [('normalize_rows makes every row sum to 1', 'assert np.allclose(normalize_rows(np.array([[1.0, 3.0], [1.0, 1.0]])), [[0.25, 0.75], [0.5, 0.5]])\n'), ('normalize_rows works when N differs from D', 'out = normalize_rows(np.ones((2, 4)))\nassert out.shape == (2, 4) and np.allclose(out, 0.25)\n'), ('normalize_rows leaves all-zero rows as zeros', 'assert np.allclose(normalize_rows(np.array([[0.0, 0.0], [1.0, 1.0]])), [[0.0, 0.0], [0.5, 0.5]])\n'), ('softmax rows sum to 1', 'assert np.allclose(softmax(np.array([[1.0, 2.0, 3.0]])).sum(axis=-1), 1.0)\n'), ('softmax survives logits of 1000', 'assert np.allclose(softmax(np.array([1000.0, 1000.0])), [0.5, 0.5])\n'), ('masked_time_mean averages over the valid steps', 'x = np.array([[[2.0, 4.0], [6.0, 8.0]], [[1.0, 1.0], [5.0, 5.0]]])\nmask = np.array([[1, 1], [1, 0]])\nassert np.allclose(masked_time_mean(x, mask), [[4.0, 6.0], [1.0, 1.0]])\n'), ('masked_time_mean ignores NaN in the padding', 'x = np.array([[[1.0, 1.0], [np.nan, np.nan]]])\nassert np.allclose(masked_time_mean(x, np.array([[1, 0]])), [[1.0, 1.0]])\n')]},
]
