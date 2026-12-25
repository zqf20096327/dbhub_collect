# CI | Tidbits | Basic Debugging

Harness University tidbit: run a build that fails, read its logs, and fix it.

**This build is broken on purpose.** There are two mistakes in it, one in the code and one in the pipeline. You'll find both from the logs.

## At a glance

```
Run 1  fails at Run Tests      ->  read the log  ->  fix the code
Run 2  fails at Print Receipt  ->  read the log  ->  fix the pipeline
Run 3  passes
```

Ask the same three questions every time a build fails:

1. **Which step is red?** Everything before it worked. Everything after it never ran.
2. **What does the log say went wrong?** The banner only gives you an exit status. The reason is in the log.
3. **Is it the code or the pipeline?** That tells you where to make the fix.

## What's in this repo

```
.
├── .harness/basic-debugging.yaml   The pipeline, with one mistake in it
├── pricing.py                      The code, with one mistake in it
├── test_pricing.py                 Three small tests
├── receipt.py                      Prints a receipt
└── requirements.txt                Installs pytest, the test tool
```

## Before you start

Fork this repo first, so you have your own version to fix. Then you need:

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
| `https://github.com` | `YOUR_NAME/ci-tidbits-basic-debugging` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-basic-debugging` |
| The repo's own URL | Leave the line out |

## Step 1: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Basic Debugging` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything in the editor with `.harness/basic-debugging.yaml`.
4. Set `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

## Step 2: Run it and find the first mistake

Run the pipeline on the `main` branch. It fails at **Run Tests**.

Turn on **Console View**, open **Run Tests**, and look for the lines that start with `E`:

```
>       assert after_discount(200, 10) == 180
E       assert 190 == 180
E        +  where 190 = after_discount(200, 10)

test_pricing.py:13: AssertionError
```

The left side is what the code gave. The right side is what the test expected. The **Tests** tab shows the same failure without the rest of the log.

<details>
<summary>The fix</summary>

Ten percent off 200 should be 180, but the code took off 10. In `pricing.py`, change the last line to:

```python
    return price - price * percent / 100
```

On GitHub, open the file, select the pencil, make the change, and commit it to a new branch called `fix-discount`. This repo has that branch too, if you want to compare.

</details>

## Step 3: Run the fix and find the second mistake

Run the pipeline again, this time on the `fix-discount` branch. **Run Tests** passes, and now **Print Receipt** fails:

```
python3: can't open file '/harness/reciept.py': [Errno 2] No such file or directory
```

This isn't a new problem. It was there all along, but the first run stopped before it got this far. `/harness` is the folder where Harness puts your repo.

<details>
<summary>The fix</summary>

The file is called `receipt.py`, and the pipeline asks for `reciept.py`. The code is fine, so fix the pipeline. Open it in Harness, select the **Print Receipt** step, and change the command to:

```
python3 receipt.py
```

Apply the change and save.

</details>

## Step 4: Run it once more

Run it on `fix-discount` again. Both steps pass, and **Print Receipt** shows the right price:

```
Cart total:   200
Discount:     10%
You pay:      180.0
```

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

3. Steps run in containers here, so give both steps an image that has Python, under the step's `spec`:

```yaml
connectorRef: YOUR_DOCKER_CONNECTOR
image: python:3.12
```

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on the stage's **Infrastructure** tab. The steps use the machine's own Python 3. If it doesn't have one, add the same image as above.

## Good to know

- **Exit status:** 0 means the command worked. Anything else means it failed, and Harness stops there. The number comes from the command, not from Harness.
- **Search the log:** in Console View, select the step, then the search icon in **Console Logs**, and type `error` or `failed`.
- **AI help:** if Harness AI is on in your account, select **Analyze** on the failed step for an explanation. Check what it says against the log.

## Clean up

Delete the pipeline when you're done. Nothing else is left behind on Harness Cloud.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in the table above |
| The same test still fails after the fix | Check that you picked the `fix-discount` branch when you ran it |
| `No module named pytest` | Keep the `pip install` line in the **Run Tests** step |

## Learn more

- [View builds and their logs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/viewing-builds)
- [View test results](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/run-tests/viewing-tests)
- [Troubleshoot builds with Harness AI](https://developer.harness.io/continuous-integration/troubleshooting-and-resources/troubleshoot-harness-ci/ai)
