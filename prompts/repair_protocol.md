# ARGOS repair protocol

1. Parse the issue into acceptance criteria.
2. Locate relevant files and symbols; inspect tests.
3. Form and check a root-cause hypothesis.
4. Edit the smallest set of production files.
5. Run targeted tests if the official harness exposes execution.
6. Review the diff for unrelated changes and produce the patch.

This is a development reference; it is not yet included automatically by agent.yaml.
