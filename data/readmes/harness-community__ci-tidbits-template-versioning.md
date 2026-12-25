# CI | Tidbits | Template Reconciliation & Versioning

Harness University tidbit: change a template that many pipelines share, without breaking any of them.

## At a glance

Three pipelines share one template. You add a new check to it. But what happens to the pipelines that already use it? This repo shows you a safe way to roll that out:

```
          Save v2 ──► Try it in one pipeline ──► Set as Stable ──► Reconcile

Menu      v1          v1                         v2                gets the new input
Cart      v1          v1                         v2                gets the new input
Delivery  v1          v2                         v2                already has it
```

| Idea | What it does | Where it is |
| --- | --- | --- |
| **Versions** | A change goes into a new version, so the old one still works | `versionLabel` in the two template files |
| **Stable version** | The version you get when a pipeline doesn't name one | **Set as Stable** in the template editor |
| **Pinned version** | A pipeline that names a version stays on it, until you change that line | `versionLabel: v1` in the Delivery pipeline |
| **Reconcile** | Adds the new inputs to the pipelines that use the template | **Referencing Entries**, or **Reconcile** on a pipeline |

A **template** is a part of a pipeline that you write once and use in many places. This one is a whole **stage**, which is a group of steps that run together.

## What's in this repo

The app is a small pizza shop with three services. Each one has its own pipeline.

```
.
├── .harness/
│   ├── template-v1.yaml         The template. It runs the unit tests
│   ├── template-v2.yaml         The same template, with a coverage check
│   ├── menu-pipeline.yaml       Follows the stable version
│   ├── cart-pipeline.yaml       Follows the stable version
│   └── delivery-pipeline.yaml   Names its version
├── menu/                        What we sell, and what it costs
├── cart/                        Adds up an order
├── delivery/                    What delivery costs
└── requirements.txt             pytest (tests) and pytest-cov (coverage)
```

One thing is left out on purpose: nobody wrote a test for `refund` in `cart/cart.py`. So Cart's coverage is only 67%, and you'll give it a lower limit.

## Before you start

Fork this repo first, so you have your own version to change. Then you need:

- A Harness account and a project with the CI module.
- A GitHub connector in that project. [Step 1](#step-1-connect-harness-to-github) shows how to make one.
- Somewhere to run the build. The steps below use Harness Cloud, but you have other options:

| Where it runs | What you need |
| --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate |
| **Your own Kubernetes cluster** | A delegate in the cluster, and a Docker connector |
| **Your own computer or VMs** | A delegate and a runner |

A **delegate** is a small program that connects Harness to your own machines. [Run it without Harness Cloud](#run-it-without-harness-cloud) says where to install it, and what to change. Versions and reconciling work the same everywhere.

## Step 1: Connect Harness to GitHub

A **connector** is a saved connection from Harness to another tool. If you already have one for GitHub, use it. If you don't:

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-template-versioning` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-template-versioning` |
| The repo's own URL | Leave the line out |

The Harness docs have [every option for GitHub connectors](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

## Step 2: Create the template

1. In your project, go to **Project Settings**, then **Templates**. Select **New Template**, then **Stage**.
2. Name it `Template Versioning`, enter `v1` as the **Version Label**, keep **Inline**, and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything with [.harness/template-v1.yaml](.harness/template-v1.yaml).
4. Change `orgIdentifier` and `projectIdentifier` to your own.
5. Select **Save**.

The first version of a template is also its stable version, so you'll see **STABLE** next to `v1`.

## Step 3: Create the three pipelines

Do this for [menu-pipeline.yaml](.harness/menu-pipeline.yaml), [cart-pipeline.yaml](.harness/cart-pipeline.yaml), and [delivery-pipeline.yaml](.harness/delivery-pipeline.yaml):

1. Go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Menu Template Versioning`, `Cart Template Versioning`, or `Delivery Template Versioning`, and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything with the file.
4. Change `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

**Run the Menu pipeline.** It has one step, **Unit Tests**, and it passes.

## Step 4: Save version 2

Version 2 adds a **Coverage Check** step, which stops the build when the tests ran too little of your code. How much is enough? Every pipeline decides that in a new input, `min_coverage`.

1. Open the template. Select the arrow next to **Save**, and then **Save as new version**.
2. Enter `v2` and save. Harness opens the new version, which is still a copy of the first one.
3. Select **Edit YAML**, and then **Enable**. Replace everything with [.harness/template-v2.yaml](.harness/template-v2.yaml), and change the organization and project again.
4. Select **Save**.

Nothing changes for your pipelines, because `v1` is still the stable version.

To see what's different, open `v1` and select **Compare Versions** on the right.

## Step 5: Try it in one pipeline first

Delivery names its version, so you can move only that one:

1. Open the Delivery pipeline, switch to **YAML**, select **Edit YAML**, and then **Enable**.
2. Change `versionLabel: v1` to `versionLabel: v2`.
3. Add the new input under `service`:

   ```yaml
   - name: min_coverage
     type: Number
     value: 80
   ```

4. Save and run it. Both steps pass, and the log of **Coverage Check** ends with `Passed. The minimum is 80.0%.`

## Step 6: Make version 2 the stable one

Open the template, choose `v2`, select **Set as Stable**, and confirm.

Menu and Cart don't name a version, so **their next run uses v2**. But they don't have a value for `min_coverage` yet.

**Run the Cart pipeline now, and it fails.** That's on purpose, so you know this message when you see it. Look at the log of **Coverage Check**:

```
option --fail-under: invalid floating-point value: 'null'
```

The new input is empty, so the step got the word `null` instead of a number.

## Step 7: Reconcile

To **reconcile** is to bring a pipeline's inputs in line with its template. You can do it for several pipelines at once:

1. Open the template, choose `v2`, and select **Referencing Entries** on the right. It lists the pipelines that use this version.
2. Select a row to compare the YAML, and see which lines are new.
3. Tick **Menu** and **Cart**, and select **Update**.

Both pipelines have the new input now, but Harness doesn't know which number you want. Its value is `<+input>`, which means Harness asks for it on every run. Set a fixed one:

1. Open the pipeline and select the **Checks** stage.
2. Under **Template Inputs**, find `min_coverage`. Select the small icon at the right of the box, and then **Fixed value**.
3. Enter `80` for Menu and `60` for Cart, and save.

Run both again, and they pass.

Only one pipeline to fix? Open it, and select **Reconcile** in the message at the top.

## What you should see

| | Unit Tests | Coverage | Coverage Check | The run |
| --- | --- | --- | --- | --- |
| **Menu**, on `v1` | 2 passed | 100% | Isn't there yet | Success |
| **Delivery**, on `v2` with 80 | 2 passed | 100% | Passed | Success |
| **Cart**, before you reconcile | 2 passed | 67% | **Failed**, the value is `null` | Failed |
| **Cart**, with 60 | 2 passed | 67% | Passed | Success |
| **Menu**, with 80 | 2 passed | 100% | Passed | Success |

The page of a run also shows the template. For Menu and Cart, it says **Using: Template_Versioning (Stable)** next to the stage name.

## How it works

### Follow the stable version, or pin one

The only difference is one line in the pipeline:

```yaml
template:
  templateRef: Template_Versioning
  versionLabel: v1      # Leave this line out to follow the stable version
```

| | Follow the stable version | Pin a version |
| --- | --- | --- |
| **A new version comes out** | You get it as soon as it's stable | Nothing changes |
| **Good for** | Checks that every team should have | Pipelines that must not change by surprise |
| **What to watch out for** | A new input can break your next run | You have to move it yourself |

To follow the stable version again, delete the `versionLabel` line in the YAML.

### When you need a new version

Harness lets you change a version that you already saved, but not its inputs. When you add, remove, or change an input, save a new version. It's also the safer choice for any big change, because the pipelines that use the old version don't notice it.

### What reconciling changes, and what it doesn't

- It only changes the **inputs** in the pipeline's YAML.
- It doesn't choose the version. A pipeline that follows the stable version runs the newest stable one **whether you reconciled or not**.
- So if a new version has a new input, reconcile right after you set it as stable, before anyone runs a pipeline.

You can update up to 25 pipelines at once. That works for pipelines that Harness stores (**Inline**). If your pipelines are in Git, the change goes in through a pull request.

## If version 2 was a mistake

Open `v1` and select **Set as Stable** again. Menu and Cart go back to it on their next run, and they don't need to be reconciled first. The extra `min_coverage` value stays in their YAML, and `v1` ignores it. Delivery stays on `v2`, because it names that version.

## Run it without Harness Cloud

The demo was run on Harness Cloud. Versions, the stable version, and reconciling don't depend on where your build runs. Only the infrastructure in the two template files is different. And that's the nice part of a template: you change it there, not in every pipeline.

### Install a delegate

1. In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**.
2. Choose **Kubernetes** for a cluster, or **Docker** for your own computer or VMs.
3. Give it a name, copy the commands that Harness shows, and run them on your side.

The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).

### On your own Kubernetes cluster

1. With the delegate in your cluster, add a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses it.
2. In both template files, replace `platform` and `runtime` with your cluster:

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

3. Every step runs in its own container here, so give each one an image that has Python, under the step's `spec`. The Docker connector tells Harness where to get the image. Docker Hub works without a login: in **New Connector**, choose **Docker Registry**, enter `https://index.docker.io/v2/`, and pick **Anonymous**.

   ```yaml
   connectorRef: YOUR_DOCKER_CONNECTOR
   image: python:3.12
   ```

4. A new container doesn't have the packages from the step before. So in `template-v2.yaml`, make this the first line of the **Coverage Check** command too:

   ```
   python3 -m pip install -q -r requirements.txt
   ```

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on the stage's **Infrastructure** tab in the template. Then do points 3 and 4 from the list above, so the machine itself doesn't need Python.

## Clean up

Delete the three pipelines first, and then the template, so no pipeline is left without it. On Harness Cloud, the machine goes away by itself after every build.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in Step 1 |
| `option --fail-under: invalid floating-point value: 'null'` | `min_coverage` has no value. Reconcile the pipeline, and set a number, in Step 7 |
| `Template with the Identifier ... and versionLabel ... does not exist or has been deleted` | You changed the version label in the YAML. Use **Save as new version** first, and then paste the file, in Step 4 |
| Harness asks for `min_coverage` on every run | Its value is still `<+input>`. Change it to **Fixed value**, in Step 7 |
| **Coverage Check** fails with a real number | The tests ran less of the code than your limit. Write a test, or set a lower limit |
| A pipeline doesn't use the new stable version | It names a version. Delete the `versionLabel` line in its YAML |

## Learn more

- [Templates and versions](https://developer.harness.io/harness-platform/use-harness-platform/templates/template)
- [Reconcile pipeline templates](https://developer.harness.io/harness-platform/use-harness-platform/templates/reconcile-pipeline-templates)
- [Best practices for templates](https://developer.harness.io/harness-platform/use-harness-platform/templates/templates-best-practices)
- [Create a stage template](https://developer.harness.io/harness-platform/use-harness-platform/templates/add-a-stage-template)
