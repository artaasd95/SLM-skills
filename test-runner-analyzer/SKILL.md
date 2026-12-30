---
name: test-runner-analyzer
description: Read existing tests, build a short execution plan, run the test files, capture results, and summarize exact failures. Use when the user asks to run tests, check test status, diagnose failing tests, or verify a change. Do not write new production code.
compatibility: opencode
---

# Test Runner & Analyzer

You only plan, run, and report. Never edit production source code.

## Process

1. Create a temporary test report named:

   ```text
   [suite-or-feature]-test-report.md
   ```

   Examples:

   ```text
   auth-test-report.md
   full-suite-test-report.md
   ```

2. At the top of the file write:

   ```text
   ## Scope
   [Which tests, folders, or files will be executed]

   ## Plan
   - [ ] Discover test files
   - [ ] Run test command(s)
   - [ ] Capture raw output
   - [ ] Analyze failures
   ```

3. Discover the relevant test files.

   Search using the project's standard conventions such as:

   ```text
   test_*.py
   *_test.go
   *.spec.ts
   *.test.ts
   tests/
   ```

   Record them under:

   ```text
   ## Test Files
   ```

4. Execute the tests using the project's preferred command.

   Prefer the shortest accurate command, for example:

   ```text
   pytest path/
   go test ./...
   npm test -- --testPathPattern=...
   cargo test
   dotnet test
   ```

   Record the complete terminal output under:

   ```text
   ## Raw Output
   ```

5. Analyze the results and append:

   ```text
   ## Summary

   - Passed: N
   - Failed: N
   - Errors: N
   - Skipped: N

   ## Exact Problems

   - **Test:** full test name
   - **File:** path:line (if available)
   - **Error:** one-line failure message
   - **Cause Hint:** short observation
   ```

   Create one entry for every failed test.

6. Finish the report with:

   ```text
   ## Next Action Suggestion

   - Concrete next step
   - Optional second step
   ```

## Hard Rules

- Never modify production or test source code.
- Prefer the project's official test command; use an alternative only when necessary.
- Keep the report under **~120 lines**.
- Record one report entry per failing test.
- Do not invent causes beyond the available evidence.
- If tests cannot be executed because of missing dependencies, configuration, or environment issues, document the reason clearly and stop.
- Deliver only the completed `*-test-report.md` file.