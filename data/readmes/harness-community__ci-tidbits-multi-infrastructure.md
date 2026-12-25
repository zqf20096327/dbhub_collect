# CI | Tidbits | Multi-Infrastructure Builds

Harness University tidbit: run the same pipeline on Harness Cloud and on your own Kubernetes cluster, and pick which one each time you click **Run**.

## At a glance

```
                      cloud       ->  Harness Cloud stage   ->  a machine from Harness
Run, and pick one  <
                      kubernetes  ->  Kubernetes stage      ->  a pod in your cluster
```

The pipeline has two stages with the same three steps. Only one block is different: the one that says where the steps run.

**Build infrastructure** is the Harness name for the place where your build runs.

| | Harness Cloud | Your own Kubernetes cluster |
| --- | --- | --- |
| Who looks after the machines | Harness | You |
| What you need | Harness Cloud build credits | A cluster, with a delegate in it |
| When it fits | You don't want to run your own machines | Builds have to stay in your network, or need something that only your cluster can reach |

## What's in this repo

```
.
├── .harness/multi-infrastructure.yaml   The pipeline, with both stages
├── machine.py                           Prints what kind of machine the build runs on
├── split_bill.py                        A tiny app that splits a dinner bill
└── test_split_bill.py                   Its tests
```

The app only uses what comes with Python, so the build doesn't install anything.

## Before you start

Fork this repo first, so you have your own version to change. Then you need:

- A Harness account and a project with the CI module.
- Three connectors. A **connector** is a saved connection from Harness to another tool: [GitHub](#connect-harness-to-github), [Docker Hub](#connect-harness-to-docker-hub), and [your cluster](#connect-harness-to-your-cluster).
- For the Kubernetes run, a cluster with a **delegate** in it. A delegate is a small program that runs in your cluster and connects it to Harness.

No cluster yet? You can still follow along. Pick `cloud` on every run, and Harness skips the Kubernetes stage. No Harness Cloud? Pick `kubernetes` on every run.

You can also build on [your own computer or VMs](#other-places-to-run-it).

### Connect Harness to GitHub

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

The Harness docs have [every option](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

In the pipeline, `connectorRef` is the connector's ID. What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-multi-infrastructure` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-multi-infrastructure` |
| The repo's own URL | Leave the line out |

### Connect Harness to Docker Hub

The steps run in a container, and the image comes from Docker Hub. You don't need a login for this one.

1. Select **New Connector**, then **Docker Registry**.
2. Name it `Docker Hub`, so its ID is `docker_hub`, like in the pipeline. If you change it, change `connectorRef` in all six steps too.
3. Choose **DockerHub**, enter `https://index.docker.io/v2/`, and pick **Anonymous**.
4. Connect through the **Harness Platform**.

### Connect Harness to your cluster

First, install a delegate in the cluster that you want to build in:

1. Go to **Project Settings**, then **Delegates**, and select **New Delegate**.
2. Choose **Kubernetes**, and give it a name.
3. Copy the commands that Harness shows, and run them against your cluster.
4. Wait until Harness shows it as connected.

The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).

Then make a connector that uses it:

1. Select **New Connector**, then **Kubernetes cluster**.
2. Name it `Build Cluster`, so its ID is `build_cluster`, like in the pipeline.
3. Choose **Use the credentials of a specific Harness Delegate**.
4. Choose **Only use Delegates with all of the following tags**, and pick your delegate.
5. Wait for the connection test, and select **Finish**.

The Harness docs list [what your cluster needs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure).

## Step 1: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Multi Infrastructure Builds` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything in the editor with `.harness/multi-infrastructure.yaml`.
4. Set `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. In the Kubernetes stage, change `namespace` if you don't want to build in `default`. The namespace has to exist already.
6. Select **Save**.

### How it works

**The choice.** `run_on` is a pipeline variable with two allowed values. `<+input>` means that Harness asks for it on every run:

```yaml
value: <+input>.default(cloud).selectOneFrom(cloud,kubernetes)
```

**The condition.** Each stage only runs when its name was picked:

```yaml
when:
  pipelineStatus: Success
  condition: <+pipeline.variables.run_on> == "kubernetes"
```

**The place.** This is the only real difference between the two stages:

```yaml
# Harness Cloud                      # Kubernetes
platform:                            infrastructure:
  os: Linux                            type: KubernetesDirect
  arch: Amd64                          spec:
runtime:                                 connectorRef: build_cluster
  type: Cloud                            namespace: default
  spec: {}                               automountServiceAccountToken: true
                                         nodeSelector: {}
                                         os: Linux
```

**The steps.** They're the same in both stages:

1. **Show Machine** prints what the build runs on.
2. **Run Tests** runs the three tests.
3. **Run App** splits a dinner bill.

Every step names an image, `python:3.12-slim`. On Kubernetes, a step always runs in a container, so it needs one. On Harness Cloud it's optional, but with the same image, both places use the same Python.

Harness adds two more steps in front, to get the machine or the pod ready and to copy your code.

## Step 2: Run it on Harness Cloud

Select **Run**, choose the `main` branch, leave `run_on` on `cloud`, and select **Run Pipeline**.

The Harness Cloud stage runs, and the Kubernetes stage is skipped. **Show Machine** prints something like this:

```
Running in Kubernetes: no
Machine name: 6a4b5ead7765
CPU type: x86_64
```

**Run App** prints the result:

```
Each person pays: 33.0
```

## Step 3: Run it on Kubernetes

Run it again, and pick `kubernetes`. This time, the first stage is skipped, and the steps run in a pod in your cluster:

```
Running in Kubernetes: yes
Machine name: harnessci-kubernetes-w2x1f8jb
CPU type: aarch64
```

The machine name is the name of the pod. The CPU type depends on your cluster: this one has ARM machines, and yours may say `x86_64`. The tests and the result are the same:

```
Each person pays: 33.0
```

## Make it your own

- **Pick images that fit both.** An image has to support the CPU type of the machine it runs on. `python:3.12-slim` supports both x86 and ARM.
- **Change what's picked first.** It's the value in `.default(cloud)`.
- **Keep longer steps in one place.** Here, the commands live in the repo, so both stages stay short. If yours grow, put the steps in a [step group template](https://developer.harness.io/harness-platform/use-harness-platform/templates/create-a-stepgroup-template), and use it in both stages.

### Other places to run it

You can also build on your own computer with a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure), or on [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure). Both need a delegate and a Harness runner. Set one up, and pick **Local** or **VMs** on the stage's **Infrastructure** tab. The steps can stay as they are, because they already name an image.

## Clean up

Delete the pipeline when you're done. On Harness Cloud, the machine goes away after every build. On Kubernetes, Harness removes the pod. The delegate stays until you uninstall it.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in the table above |
| `Run step with Kubernetes infra can't have empty connector field`, when you save | Give every step in the Kubernetes stage an image and a Docker connector |
| `namespaces "my-builds" not found` | Create that namespace in your cluster, or change `namespace` in the Kubernetes stage |
| The Kubernetes run can't reach your cluster | Go to **Project Settings**, then **Delegates**, and check that your delegate is connected |

## Learn more

- [Which build infrastructure is right for me](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me)
- [Use Harness Cloud](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure)
- [Set up a Kubernetes cluster for builds](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure)
- [Run a stage only when a condition is true](https://developer.harness.io/harness-platform/use-harness-platform/pipelines/step-skip-condition-settings)
- [Ask for a value on every run](https://developer.harness.io/harness-platform/use-harness-platform/variables-and-expressions/runtime-inputs)
