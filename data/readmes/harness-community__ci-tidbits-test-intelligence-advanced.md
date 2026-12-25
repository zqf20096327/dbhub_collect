# CI | Tidbits | Test Intelligence, Advanced

Harness University tidbit: run only the tests that matter, stop at the first failure, and don't let untested code through.

## At a glance

Your tests are slow, and you run all of them for every small change. This pipeline gives you a fast answer first. It only runs everything when that answer is good:

```
Quick Tests ──► Full Tests ──► Coverage Gate ──► New Code Gate ──► Release
only the tests    every test     all the code      only the lines
that matter                      more than 80%     you changed
                                                   more than 80%
```

| Idea | What it does | Where it is |
| --- | --- | --- |
| **Pick the tests that matter** | Test Intelligence finds the tests that your change can break, and skips the rest | `intelligenceMode: true` in **Quick Tests** |
| **Fail fast** | The first test that fails stops the step, and the build stops too | `-x` in **Quick Tests** |
| **Coverage limits** | Code that no test runs can't reach **Release** | **Coverage Gate** and **New Code Gate** |

You'll run it four times:

| Run | Branch | What happens |
| --- | --- | --- |
| **1** | `main` | All 10 tests run, and Harness learns which test uses which file |
| **2** | `student-ticket` | A new student price, with a typo. Harness picks 2 of the 5 test files, and stops at the first failure |
| **3** | `fix-typo` | The tests pass. **New Code Gate** stops the build, because half of the new lines were never tested |
| **4** | `add-test` | One more test, and everything passes |

New to Test Intelligence? Start with the [Test Intelligence intro tidbit](https://github.com/harness-community/ci-tidbits-test-intelligence-intro).

## What's in this repo

The app is a small cinema. It works out what a booking costs.

```
.
├── .harness/test-intelligence-advanced.yaml   The pipeline
├── cinema/                                    prices, seats, snacks, refunds, and total
├── tests/                                     One test file for each of them, with two tests
└── requirements.txt                           pytest (tests) and pytest-cov (coverage)
```

Two things are made up on purpose:

- **The slow tests.** Every test waits 4 seconds, so you can see the time you save. That's in `tests/conftest.py`.
- **The release.** The **Release** step only prints a message. In your own pipeline, this is where you'd build, publish, or deploy.

## Before you start

Fork this repo first, so you have your own version to change. On GitHub's **Create a new fork** page, clear **Copy the `main` branch only** to get all four branches. Then you need:

- A Harness account and a project with the CI module.
- A GitHub connector in that project. [Step 1](#step-1-connect-harness-to-github) shows how to make one.
- Somewhere to run the build. The steps below use Harness Cloud, but you have other options:

| Where it runs | What you need |
| --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate |
| **Your own Kubernetes cluster** | A delegate in the cluster, and a Docker connector |
| **Your own computer or VMs** | A delegate and a runner |

A **delegate** is a small program that connects Harness to your own machines. [Run it without Harness Cloud](#run-it-without-harness-cloud) says where to install it, and what to change.

## Step 1: Connect Harness to GitHub

A **connector** is a saved connection from Harness to another tool. If you already have one for GitHub, use it. If you don't:

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-test-intelligence-advanced` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-test-intelligence-advanced` |
| The repo's own URL | Leave the line out |

The Harness docs have [every option for GitHub connectors](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

## Step 2: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Test Intelligence Advanced` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything with [.harness/test-intelligence-advanced.yaml](.harness/test-intelligence-advanced.yaml).
4. Change `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

## Step 3: Run it four times

Select **Run**, choose the branch, and run the pipeline. Wait for each run to finish before you start the next one, and start with `main`. Harness can only skip a test that it has seen before.

1. `main`
2. `student-ticket`
3. `fix-typo`
4. `add-test`

## What you should see

| | Run 1, `main` | Run 2, `student-ticket` | Run 3, `fix-typo` | Run 4, `add-test` |
| --- | --- | --- | --- | --- |
| **Quick Tests** | 10 tests, 40 s | Stops after 3 tests, 12 s | 5 of 11 tests, 20 s | 6 of 12 tests, 24 s |
| **Full Tests** | Passed | Didn't run | Passed | Passed |
| **Coverage Gate** (all the code) | 93.3% | Didn't run | 84.2%, passed | 94.7% |
| **New Code Gate** (new lines) | Skipped | Didn't run | 50%, **failed** | 100% |
| **Release** | Ran | Didn't run | Didn't run | Ran |

Look in three places:

- **The log of Quick Tests.** It says how many test files Harness skips, and it ends with a small table.
- **The Tests tab.** It lists the tests from **Quick Tests**.
- **The Coverage tab.** **Total Coverage** is all the code. **Patch Coverage** is only the lines you changed.

## How it works

### Pick the tests that matter

On `main`, Harness writes down which source files each test file uses, with a checksum for every file. A checksum is like a fingerprint. If the file changes, the checksum changes too.

On the next run, Harness compares the checksums:

- **Nothing changed** for a test file or the code it uses: Harness skips it.
- **Something changed:** it runs.
- **A new test file:** it runs, because Harness hasn't seen it before.

The student price is in `cinema/prices.py`. Two test files use it: `test_prices.py`, and `test_total.py`, which adds up a whole booking. So Harness runs those two, and skips seats, snacks, and refunds.

If you run the same code again, Harness skips everything. That's normal, because nothing changed.

### Fail fast

`-x` belongs to pytest. It stops at the first test that fails. The step fails, and Harness doesn't start the steps after it, so you don't pay for the full run with your time.

Most test tools have an option like this:

| Tool | Option |
| --- | --- |
| pytest | `-x` |
| Maven (Surefire) | `-Dsurefire.skipAfterFailureCount=1` |
| Gradle | `--fail-fast` |

### Why coverage is in its own step

A test that was skipped doesn't run any code. So if you measure coverage in the step that skips tests, the number drops, and a gate would stop you for no reason. In our test, it showed 58% instead of 84% for the same code.

That's why **Full Tests** is a **Run** step. It never skips tests, so the number is right. And it only starts after **Quick Tests** has passed.

For Java and Python, the Harness docs also have [a way to measure coverage while tests are skipped](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage/test-intelligence-and-coverage). It saves the coverage of each test file, and uses it again when that file is skipped.

### Two coverage limits

```
bin/harness push coverage --file=lcov.info --base=origin/main
bin/harness execute coverage:wait_until --gt=80 --wait-timeout=1m
bin/harness execute coverage:wait_until --patch-gt=80 --wait-timeout=1m
```

- `--base` tells Harness what to compare your branch with, so it knows which lines are new.
- `--gt=80` is the limit for all the code. It has to be **more than** 80%.
- `--patch-gt=80` is the limit for the lines you changed.

You need both. In run 3, the total is 84.2%, so the first limit is fine. But the new code has 8 lines, and the tests only ran 4 of them. In a big project, a few untested lines hardly move the total, and the second limit still sees them.

## Make it your own

- **On a big project,** a full run on every push can take too long. Then run **Quick Tests** on every push, and the rest only for pull requests. Put the last four steps in a [step group](https://developer.harness.io/harness-platform/use-harness-platform/pipelines/use-step-groups), delete the condition on **New Code Gate**, and give the group this one:

  ```yaml
  when:
    stageStatus: Success
    condition: <+codebase.build.type> == "PR"
  ```

- **For pull requests,** add a [webhook trigger](https://developer.harness.io/harness-platform/use-harness-platform/triggers/triggering-pipelines) that also starts on **Close**. That's how Harness learns that your change was merged. Runs that you start on a branch don't need a trigger.
- **Skip files that don't matter,** like docs, with a [`.ticonfig.yaml` file](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview#ignore-tests-or-files).

## Run it without Harness Cloud

The demo was run on Harness Cloud. For anything else, install a delegate first, and then change the parts below.

### Install a delegate

1. In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**.
2. Choose **Kubernetes** for a cluster, or **Docker** for your own computer or VMs.
3. Give it a name, copy the commands that Harness shows, and run them on your side.

The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).

### On your own Kubernetes cluster

1. With the delegate in your cluster, add a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses it.
2. In the pipeline, replace `platform` and `runtime` with your cluster:

   ```yaml
   infrastructure:
     type: KubernetesDirect
     spec:
       connectorRef: YOUR_CLUSTER_CONNECTOR
       namespace: YOUR_NAMESPACE
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
   ```

3. Steps run in containers here, so give all five steps an image that has Python, Git, and `curl`, under the step's `spec`. The Docker connector tells Harness where to get the image. Docker Hub works without a login: in **New Connector**, choose **Docker Registry**, enter `https://index.docker.io/v2/`, and pick **Anonymous**.

   ```yaml
   connectorRef: YOUR_DOCKER_CONNECTOR
   image: python:3.12
   ```

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on the stage's **Infrastructure** tab. Then add the same image to all five steps, so the machine itself doesn't need Python.

## Clean up

Delete the pipeline when you're done. On Harness Cloud, the machine goes away by itself after every build.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in Step 1 |
| Every test runs on a branch | Run `main` first, and wait until it's done. Also check that `cloneCodebase` is `true` |
| **Quick Tests** skips every test | You ran the same code before, so nothing changed. It's normal |
| `quality gate failed: 1 threshold(s) not met` | Open the **Coverage** tab, and compare the total and the patch number with your limits |
| **New Code Gate** fails on your main branch | It has nothing to compare there. If your main branch isn't called `main`, change the name in the step's condition and in `--base` |
| `SQLite error: no such table: coverage_schema`, next to a failed test | You can ignore this line. The failed test is what stopped the step |

## Learn more

- [How Test Intelligence works](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/run-tests/ti-overview)
- [The Test step](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/run-tests/tests-v2)
- [Set up coverage and quality gates](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage/onboarding)
- [All the coverage options](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage/advanced-settings)
