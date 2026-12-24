"""Run PyYAML's own test suite (tests/lib/test_all.py) for the sealed build.

test_all.py ignores the result of test_appliance.run(), so it always exits 0;
this wrapper exits non-zero when any test fails or errors. It also names the
schema cases test_schema.test_implicit_resolver deliberately skips (listed in
tests/data/yaml11.schema-skip), because the suite itself only prints a count.
Arguments are passed through to test_appliance (test function name, then
optional data file bases), exactly as for tests/lib/test_all.py.
"""
import sys

sys.path.insert(0, 'tests/lib')

import yaml
import test_all

ok = test_all.main()

selected = sys.argv[1:]
if not selected or selected[0] == 'test_implicit_resolver':
    with open('tests/data/yaml11.schema-skip', 'rb') as f:
        skip = yaml.load(f, Loader=yaml.SafeLoader)
    print('Skip report for test_schema.test_implicit_resolver (tests/data/yaml11.schema-skip):')
    print('SKIPPED %d load cases %s: PyYAML resolves single-letter y/Y/n/N as str, not the YAML 1.1 bool the schema expects (known upstream divergence)'
          % (len(skip['load']), ', '.join(repr(k) for k in skip['load'])))
    print('SKIPPED %d dump cases %s: PyYAML dumps single-letter y/Y/n/N strings unquoted since its resolver does not treat them as bool (known upstream divergence)'
          % (len(skip['dump']), ', '.join(repr(k) for k in skip['dump'])))

print('RESULT: %s' % ('all selected tests passed' if ok else 'FAILURES/ERRORS reported above'))
sys.exit(0 if ok else 1)
