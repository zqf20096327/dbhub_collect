# CI | Tidbits | Complex Orchestration

Harness University tidbit: test three services side by side, retry a step that fails now and then, and keep one broken service from stopping the others.

## At a glance

The app is a small online bookshop, made of three services: `catalog`, `orders`, and `payments`. One pipeline tests all three at the same time, then brings the results together:

```
            ┌──► Catalog  ──┐
Run ────────┼──► Orders   ──┼──► Report ──► Release
            └──► Payments ──┘
         fan out          fan in
```

- **Fan out** means that one pipeline splits into several stages that run at the same time.
- **Fan in** means that the next stage waits until all of them are done.

You'll run it twice:

| Run | Branch | What happens |
| --- | --- | --- |
| **1** | `main` | The bank's test server isn't ready on the first call. Harness tries again, and everything passes |
| **2** | `broken-price` | Catalog fails. Orders and Payments still finish, Report shows all three results, and Release is skipped |

## What's in this repo

```
.
├── .harness/complex-orchestration.yaml   The pipeline
├── catalog/                              The price of each book, and a test
├── orders/                               Adds up an order, and two slow tests
└── payments/                             Turns a price into cents, and calls the bank
```

Three things are made up on purpose:

- **The bank.** `payments/call_bank.py` only pretends to call one. The first call on a new machine always fails, and the next one works.
- **The slow tests.** Each test in `orders` waits 15 seconds, so you can see Orders keep going after Catalog has failed.
- **The release.** The Release stage only prints a message. In your own pipeline, this is where you'd deploy.

The app only uses what comes with Python, so the build doesn't install anything.

## Before you start

Fork this repo first, so you have your own version to change. On GitHub's **Create a new fork** page, clear **Copy the `main` branch only**, because run 2 uses a second branch. Then you need:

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
| `https://github.com` | `YOUR_NAME/ci-tidbits-complex-orchestration` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-complex-orchestration` |
| The repo's own URL | Leave the line out |

The Harness docs have [every option for GitHub connectors](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

## Step 2: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Complex Orchestration` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything with [.harness/complex-orchestration.yaml](.harness/complex-orchestration.yaml).
4. Change `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

## Step 3: Run it twice

1. **Everything works, after a retry.** Select **Run**, choose the `main` branch, and run the pipeline.
2. **One service is broken.** Run it again, and choose the `broken-price` branch. If you didn't copy that branch, change the price of `Dune` in `catalog/catalog.py` in your fork instead, and run it on `main`.

## What you should see

Turn on **Console View** to see every stage in one list.

| | Run 1, `main` | Run 2, `broken-price` |
| --- | --- | --- |
| **Catalog** | Passed | Failed, `AssertionError: 1250 != 12.5` |
| **Orders** | Passed | Passed |
| **Payments** | Passed, on the second try of **Call Bank** | Passed, on the second try of **Call Bank** |
| **Report** | Ran | Ran |
| **Release** | Ran | Skipped |
| **The whole run** | Success | Failed |

In our test, the three services took 15, 44, and 24 seconds. Side by side, all three were done after 47 seconds, not 83.

## How it works

### Fan out, and fan in

Stages inside a `parallel` block start at the same time. Each one gets its own machine, so they can't get in each other's way. The stage after the block waits for all of them.

```yaml
stages:
  - parallel:
      - stage:       # Catalog
      - stage:       # Orders
      - stage:       # Payments
  - stage:           # Report
```

### Retries

The **Call Bank** step has a **failure strategy**. That's a rule for what Harness does when something fails:

```yaml
failureStrategies:
  - onFailure:
      errors:
        - AllErrors
      action:
        type: Retry
        spec:
          retryCount: 2
          retryIntervals:
            - 5s
          onRetryFailure:
            action:
              type: MarkAsFailure
```

- `retryCount: 2` means up to two more tries, so three in total.
- `retryIntervals` is the wait before the next try.
- `onRetryFailure` is what to do if the last try fails too. Here, the step fails.

Only **Call Bank** has it, because it depends on something outside your code. A test that finds a real bug fails every time, so trying again only makes you wait longer.

In the visual editor, open the step, go to **Advanced**, and look under **Failure Strategy**.

### One failure doesn't stop the others

- **Stages side by side** don't depend on each other. When Catalog fails, Orders and Payments keep going.
- **Report** has a condition that says it always runs:

  ```yaml
  when:
    pipelineStatus: All
  ```

  Without it, Report would be skipped after a failure, because a stage normally runs only if everything before it passed.
- **Release** has no condition, so it keeps that normal rule. That's how a broken service never gets released.

Report reads each result with an expression, like `<+pipeline.stages.catalog.status>`. Harness replaces it with `SUCCEEDED` or `FAILED` when the pipeline runs.

In the visual editor, open the stage, go to **Advanced**, and look under **Conditional Execution**.

**Watch out for Abort.** A stage can have a failure strategy too. If Catalog's is set to **Abort**, the whole pipeline is aborted when Catalog fails, and Report doesn't run, even though it's set to always run. Use **Mark As Failure** instead.

### Several services that build the same way?

Here, each service has its own stage, because the steps are different. If yours all use the same steps, a matrix saves you from writing the stage again and again. See the [Looping Strategy tidbit](https://github.com/harness-community/ci-tidbits-looping-strategy).

## Run only what failed

Sometimes a stage fails even though your code is fine. Then you don't have to run everything again. You can retry a failed run, and for stages side by side, you can pick only the one that failed. The Harness docs show [how to retry a failed run](https://developer.harness.io/harness-platform/use-harness-platform/pipelines/failure-handling/resume-pipeline-deployments).

## Run it without Harness Cloud

The demo was run on Harness Cloud. The parallel stages, the retry, and the conditions stay the same. Only the place where the steps run is different.

To use your own Kubernetes cluster:

1. **Install a delegate.** In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**. Choose **Kubernetes**, give it a name, copy the commands that Harness shows, and run them on your cluster. The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).
2. **Add your cluster.** Make a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses the delegate. In all five stages, replace `platform` and `runtime` with your cluster:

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

3. **Give each step an image.** Steps run in containers here, so add a Docker connector and an image that has Python to the `spec` of every step:

   ```yaml
   connectorRef: YOUR_DOCKER_CONNECTOR
   image: python:3.12-slim
   ```

Three stages at once means three pods at once, so check that your cluster has room for them.

For your own computer or VMs, the Harness docs list [every place you can run a build](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me).

## Clean up

Delete the pipeline when you're done. On Harness Cloud, the machines go away by themselves after every run.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in Step 1 |
| Report is skipped, or never starts | Check that it has `pipelineStatus: All`, and that no stage before it has **Abort** as its failure strategy |
| `Run step with Kubernetes infra can't have empty connector field`, when you save | Give every step an image and a Docker connector |

## Learn more

- [Run stages in parallel](https://developer.harness.io/harness-platform/use-harness-platform/pipelines/looping-strategies/run-stages-in-parallel)
- [Failure strategies for stages and steps](https://developer.harness.io/harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps)
- [Conditions for stages and steps](https://developer.harness.io/harness-platform/use-harness-platform/pipelines/step-skip-condition-settings)
