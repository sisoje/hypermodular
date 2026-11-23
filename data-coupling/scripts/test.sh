#!/bin/sh
# Regression test for habits.py: the clean fixture reports nothing, and
# the broken fixture reports exactly the one error and nine warnings
# planted in it.
set -e
cd "$(dirname "$0")"
echo "clean:" && python3 habits.py fixtures/clean | tail -1 | grep -q " 0 errors, 0 warnings" || { echo "FAIL: the clean fixture reports something"; exit 1; }
echo "broken:" && { python3 habits.py fixtures/broken || true; } | grep -E '^(ERROR|WARNING) ' | sed -E 's/^(ERROR|WARNING) +//' | sort > /tmp/habits-got.txt
sort > /tmp/habits-want.txt <<'WANT'
BookList.swift: @AppStorage below the root, '@AppStorage("sortDescending") private var localC' (F32: the root owns the keys, a feature receives a binding)
SaveButton.swift: a Task nobody holds, 'Task {' (F37: assign it to a slot the node holds)
Furniture.swift: a Task nobody holds, 'func each(_ items: [Int], limit: Int = 3) { item' (F37: assign it to a slot the node holds)
Furniture.swift: a lifecycle modifier in a view, '.onAppear { }' (F77 to F81: the action that causes the work does it; a value the app does not control is heard in one modifier at the root)
Furniture.swift: a lifecycle modifier in a view, '.task(id: 1) { }' (F77 to F81: the action that causes the work does it; a value the app does not control is heard in one modifier at the root)
BookList.swift: a query written in a view, 'let sorted = LazyQuery.query { (descending: Bool' (F110: a read of the store is a query asked from the query service)
BookListScenario.swift: a query written in a view, 'let byTitle = LazyQuery.query { Query(sort: \Boo' (F110: a read of the store is a query asked from the query service)
AddBookField.swift: a call no scenario sets, 'bookStore.insert' (F114: an unset contract runs its no-op default, so the call is in no log)
BookList.swift: a call no scenario of BookList sets, 'bookStore.delete' (F114: an unset contract runs its no-op default, so the call is in no log)
Dependencies.swift: a flow the root does not collect, 'deeplink' (F119: every flow has its collectFlow in the App's body, after every inject modifier)
WANT
diff /tmp/habits-want.txt /tmp/habits-got.txt && echo "all planted findings caught, nothing extra" || { echo "FAIL: findings differ"; exit 1; }
python3 habits.py fixtures/broken > /dev/null && { echo "FAIL: an error should exit 1"; exit 1; } || echo "an error exits 1"
