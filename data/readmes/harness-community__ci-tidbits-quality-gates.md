# CI | Tidbits | Quality Gates

Harness University tidbit: stop a build when the code fails a lint check, or when too little of it is tested.

**The code on the `main` branch doesn't pass, on purpose.** Its tests are green, but it has a typo that would crash it, and more than half of it is never tested. Two quality gates catch both.

## At a glance

```
Run 1  main       stops at the Lint Gate      ->  fix the typo
Run 2  fix-lint   stops at the Coverage Gate  ->  add tests
Run 3  add-tests  passes both gates, and reaches Release
```

A **quality gate** is a step with a rule. If the code breaks the rule, the step fails, the build stops, and nothing after it runs.

| Gate | The rule | What it catches |
| --- | --- | --- |
| **Lint Gate** | The linter finds no mistakes | Typos, unused code, and other mistakes that you can see without running the code |
| **Coverage Gate** | Tests run more than 80% of the code | Code that no test has ever run |

## What's in this repo

```
.
├── .harness/quality-gates.yaml   The pipeline, with both gates
├── delivery.py                   A tiny app that works out delivery costs
├── test_delivery.py              Its tests
└── requirements.txt              pytest (tests), pytest-cov (coverage), ruff (linter)
```

| Branch | What's in it |
| --- | --- |
| `main` | The typo, and two tests |
| `fix-lint` | The typo is fixed, still two tests |
| `add-tests` | The typo is fixed, and there are five tests |

## Before you start

Fork this repo first, so you have your own version to change. On GitHub's fork page, clear **Copy the main branch only** to get all three branches. Then you need:

- A Harness account and a project with the CI module.
- A GitHub connector. [Connect Harness to GitHub](#connect-harness-to-github) shows how to make one.
- Somewhere to run the build. The steps below use Harness Cloud, but you have other options:

| Where it runs | What you need |
| --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate |
| **Your own Kubernetes cluster** | A delegate in the cluster |
| **Your own computer or VMs** | A delegate and a Harness runner |

A **delegate** is a small program that connects Harness to your own machines. [Run it without Harness Cloud](#run-it-without-harness-cloud) says where to install it, and what to change.

## Connect Harness to GitHub

A **connector** is a saved login that lets Harness read your repo. If you don't have one yet:

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

The Harness docs have [every option](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

In the pipeline, `connectorRef` is the connector's ID. What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-quality-gates` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-quality-gates` |
| The repo's own URL | Leave the line out |

## Step 1: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Quality Gates` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything in the editor with `.harness/quality-gates.yaml`.
4. Set `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

The pipeline has four steps:

1. **Lint Gate** runs `ruff check .`. Ruff is a linter: it reads the code without running it.
2. **Run Tests** runs the tests, and writes down which lines they ran in `lcov.info`.
3. **Coverage Gate** installs the Harness CLI, sends that file to Harness, and stops the build unless the total is more than 80%.
4. **Release** only prints a line. In your own pipeline, this is where you'd build, publish, or deploy.

Harness adds two more steps in front, to set up the machine and copy your code.

## Step 2: Run it on `main`

It stops at **Lint Gate**:

```
F821 Undefined name `wieght`
  --> delivery.py:14:8
   |
12 |     """Twice the standard fee, plus 3 for a heavy parcel."""
13 |     fee = standard_fee(weight) * 2
14 |     if wieght > 5:
   |        ^^^^^^
```

Both tests would pass on this code, because neither of them uses `express_fee`. The first express parcel would crash it.

<details>
<summary>The fix</summary>

In `delivery.py`, change `wieght` to `weight`. The `fix-lint` branch has this change.

</details>

## Step 3: Run it on `fix-lint`

**Lint Gate** passes, and so does **Run Tests**. Then **Coverage Gate** stops the build:

```
quality gate failed: 1 threshold(s) not met
```

Open the **Coverage** tab to see why. The tests ran 6 of the 13 lines in `delivery.py`, so the total is 46.2%.

<details>
<summary>The fix</summary>

Test the two functions that no test uses. The `add-tests` branch adds three tests to `test_delivery.py`:

```python
def test_light_express():
    assert express_fee(2) == 8


def test_heavy_express():
    assert express_fee(8) == 21


def test_express_arrives_next_day():
    assert delivery_days(True) == 1
```

</details>

## Step 4: Run it on `add-tests`

Both gates pass, **Release** runs, and the **Coverage** tab shows 92.3%, which is 12 of 13 lines.

```
Both gates passed. This is where you'd release.
```

## Make the gates your own

- **Change the minimum.** It's the `80` in this line. The total has to be more than this number:

  ```
  harness execute coverage:wait_until --gt=80 --wait-timeout=1m
  ```

- **Check only the new code.** On a pull request, `--patch-gt=80` looks at the lines that the pull request changed, and not at the whole repo. It helps when you add a gate to an older project with few tests. Branch builds don't have this number.
- **Choose your lint rules.** Ruff starts with a small set. Its docs show [how to pick more](https://docs.astral.sh/ruff/linter/#rule-selection).
- **Use another language.** Put your own linter in **Lint Gate**. Any command that ends with an error stops the build. Harness also reads coverage from Java, Go, and JavaScript, and the [docs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage/onboarding) have a step for each.
- **Block the merge too.** A failed build doesn't stop anyone from merging a pull request by itself. In GitHub, add a branch protection rule that requires the Harness check to pass. The Harness docs explain [status checks](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks).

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

3. Steps run in containers here, so give all four steps an image that has Python and `curl`, under the step's `spec`. The Docker connector tells Harness where to get the image. Docker Hub works without a login: in **New Connector**, choose **Docker Registry**, enter `https://index.docker.io/v2/`, and pick **Anonymous**.

```yaml
connectorRef: YOUR_DOCKER_CONNECTOR
image: python:3.12
```

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on the stage's **Infrastructure** tab. Then add the same image to all four steps as above, so the machine itself doesn't need Python.

## Clean up

Delete the pipeline when you're done. The machine goes away by itself after every build on Harness Cloud.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in the table above |
| Your fork only has the `main` branch | Fork again with **Copy the main branch only** cleared, or make the two changes yourself |
| **Coverage Gate** fails, and the **Coverage** tab is empty | Check that `lcov.info` is in the test command, under `--cov-report` |
| `"coverage" is not supported for "push"`, on Kubernetes | Keep the `export PATH` line in **Coverage Gate**. Harness puts an older copy of its CLI in every container, and that line picks the new one |
| `No module named ruff` or `No module named pytest` | Keep the `pip install` line at the top of both steps |
| `CERTIFICATE_VERIFY_FAILED` during `pip install`, on your own machines | Your network is probably checking secure traffic with its own certificate. Ask your IT team how to add that certificate to the image, or use another network |

## Learn more

- [Code coverage in Harness CI](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage)
- [Set up coverage and quality gates](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage/onboarding)
- [Read the coverage results](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/code-coverage/understanding-results)
- [Status checks on pull requests](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks)
